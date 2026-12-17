"""Collect one phase of the tutorial experiment. Never overwrite an existing run."""
import argparse
import json
import os
import subprocess
import time
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from pathlib import Path
from threading import Lock

from .capture import Pacer, capture, stamp
from .report import evaluate, read_cases, save


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("prompt", choices=["v1", "v2"])
    parser.add_argument("--manifest", type=Path, required=True)
    args = parser.parse_args()
    if not os.environ.get("GEMINI_API_KEY"):
        parser.error("set GEMINI_API_KEY for live calls")
    plan = json.loads(Path("results/discovery/m2_budget.json").read_text())
    if args.prompt == "v2":
        plan.update(json.loads(Path("results/discovery/m2_pacing.json").read_text())["settings"])
    cases = read_cases(Path("cases/cases.jsonl"))
    if args.manifest.exists():
        manifest = json.loads(args.manifest.read_text())
    else:
        manifest = dict(models=plan["models"], prompt_order=plan["prompt_order"], runs=[],
                        commit=subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip(),
                        started=stamp())
    if "ended" in manifest:
        parser.error("Matrix already finished. Choose a new manifest.")

    def checkpoint():
        tmp = args.manifest.with_suffix(".tmp")
        tmp.write_text(json.dumps(manifest, indent=2) + "\n")
        tmp.replace(args.manifest)

    lock = Lock()
    pending = {model: plan["prompt_order"].copy() for model in plan["models"]}
    for run in manifest["runs"]:
        s = json.loads((Path("results") / run / "summary.json").read_text())
        if s["valid"]:
            pending[s["model"]].remove(s["prompt"])
    if args.prompt == "v2" and any("v1" in jobs for jobs in pending.values()):
        parser.error("Collect and review valid baselines first.")
    manifest.setdefault("phase_commits", {"v1": manifest["commit"]})
    manifest["phase_commits"].setdefault(args.prompt, subprocess.check_output(
        ["git", "rev-parse", "HEAD"], text=True).strip())
    checkpoint()

    def collect(model):
        time.sleep(plan["models"].index(model) * plan["stagger_s"])
        pacer = Pacer(plan["interval"], plan.get("rpm"))
        jobs = pending[model]
        while args.prompt in jobs:
            folder = capture(model, Path("prompts") / (args.prompt + ".txt"), cases,
                             plan["concurrency"], pacer=pacer)
            summary, verdicts = evaluate(folder)
            with lock:
                save(folder, summary, verdicts)
                manifest["runs"].append(folder.name)
                checkpoint()
            print(folder, "VALID" if summary["valid"] else "INVALID", summary["seconds"], flush=True)
            if not summary["valid"]:
                # Check the remaining budget before repeating this configuration.
                return
            jobs.remove(args.prompt)

    with ThreadPoolExecutor(len(pending)) as pool:
        list(pool.map(collect, pending))
    if any(args.prompt in jobs for jobs in pending.values()):
        raise SystemExit("Invalid capture. Check quota and resume this phase.")
    if not any(pending.values()):
        manifest["ended"] = stamp()
        elapsed = datetime.fromisoformat(manifest["ended"]) - datetime.fromisoformat(manifest["started"])
        manifest["seconds"] = round(elapsed.total_seconds(), 3)
        checkpoint()


if __name__ == "__main__":
    main()
