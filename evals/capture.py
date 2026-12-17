"""One independent API call per ticket. Save inputs before making calls."""
import json
import time
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path
from threading import Event, Lock

from .models import MAX_ATTEMPTS, RequestFailure, generate, generation_config


def stamp():
    return datetime.now(timezone.utc).isoformat()


class Pacer:
    """Space attempts and optionally cap starts per clock minute across runs."""

    def __init__(self, interval, rpm=None):
        self.interval = interval
        self.rpm = rpm
        self.lock = Lock()
        self.next_start = 0
        self.minute = None
        self.used = 0

    def wait(self):
        with self.lock:
            time.sleep(max(0, self.next_start - time.monotonic()))
            if self.rpm:
                now = time.time()
                if self.minute == int(now // 60) and self.used >= self.rpm:
                    time.sleep(60 - now % 60 + 0.5)
                minute = int(time.time() // 60)
                if self.minute != minute:
                    self.used = 0
                    self.minute = minute
                self.used += 1
            self.next_start = time.monotonic() + self.interval


def capture(model, prompt, cases, concurrency, interval=0, pacer=None):
    started = stamp()
    clock = time.perf_counter()
    run_id = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
    folder = Path("results") / f"{run_id}-{model}-{prompt.stem}"
    folder.mkdir(parents=True)
    instruction = prompt.read_text(encoding="utf-8").strip()
    (folder / "prompt.txt").write_text(instruction + "\n", encoding="utf-8")
    (folder / "cases.jsonl").write_text(
        "".join(json.dumps(c, ensure_ascii=False) + "\n" for c in cases),
        encoding="utf-8",
    )

    # Share a single pace across workers, including retry attempts.
    daily_limit = Event()
    pacer = pacer or Pacer(interval)

    def pace():
        if not daily_limit.is_set():
            pacer.wait()
        if daily_limit.is_set():
            raise RuntimeError("Skipped after daily quota")

    def ask(case):
        start = time.perf_counter()
        try:
            answer = generate(model, instruction + "\n\nTicket:\n" + case["input"], pace)
        except RequestFailure as err:
            if err.daily:
                daily_limit.set()
            answer = {"error": str(err), "text": "", "usage": {}, "retries": err.retries}
        except RuntimeError as err:
            answer = {"error": str(err), "text": "", "usage": {}}
        return {"id": case["id"], **answer, "seconds": round(time.perf_counter() - start, 3)}

    print(f"Calling {model} → {folder}", flush=True)
    with (folder / "raw.jsonl").open("w", encoding="utf-8") as log:
        with ThreadPoolExecutor(concurrency) as pool:
            for answer in pool.map(ask, cases):
                log.write(json.dumps(answer, ensure_ascii=False) + "\n")
                log.flush()
    info = dict(run_id=folder.name, model=model, prompt=prompt.stem,
                settings=generation_config(model), concurrency=concurrency,
                interval=pacer.interval, rpm=pacer.rpm, max_attempts=MAX_ATTEMPTS, daily_limit=daily_limit.is_set(),
                started=started, ended=stamp(), seconds=round(time.perf_counter() - clock, 3))
    (folder / "run.json").write_text(json.dumps(info, indent=2) + "\n")
    return folder
