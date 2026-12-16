"""One independent API call per ticket. Save inputs before making calls."""
import json
import time
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path

from .models import generate, generation_config


def stamp():
    return datetime.now(timezone.utc).isoformat()


def capture(model, prompt, cases, concurrency):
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

    def ask(case):
        start = time.perf_counter()
        try:
            answer = generate(model, instruction + "\n\nTicket:\n" + case["input"])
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
                started=started, ended=stamp(), seconds=round(time.perf_counter() - clock, 3))
    (folder / "run.json").write_text(json.dumps(info, indent=2) + "\n")
    return folder
