"""Print the comparison from frozen run summaries. No network or new runs."""
import json
from collections import defaultdict
from pathlib import Path
from statistics import mean

from .graders import FIELDS


def groups(manifest):
    configs = defaultdict(list)
    for name in manifest["runs"]:
        path = Path("results") / name / "summary.json"
        s = json.loads(path.read_text())
        configs[s["model"], s["prompt"]].append(s)
    return dict(sorted(configs.items()))


def table(configs):
    yield "| Model | Prompt | Mean | Min–max | Spread | Within 5 pp |"
    yield "|---|---|---:|---:|---:|---|"
    for (model, prompt), rows in configs.items():
        rates = [r["pass_rate"] for r in rows]
        lo, hi = min(rates), max(rates)
        # Compare integer counts to avoid floating-point noise at the limit.
        counts = [r["passed"] for r in rows]
        spread = 100 * (max(counts) - min(counts)) / rows[0]["total"]
        check = "PASS" if spread <= 5 else "FAIL"
        if len(rows) < 3:
            check = "incomplete"
        yield (f"| {model} | {prompt} | {mean(rates):.2%} | {lo:.1%}–{hi:.1%} | "
               f"{spread:.1f} pp | {check} |")


def field_table(configs):
    yield "| Model | Prompt | " + " | ".join(FIELDS) + " |"
    yield "|---|---|" + "---:|" * len(FIELDS)
    for (model, prompt), rows in configs.items():
        scores = [mean(r["field_accuracy"][f] for r in rows) for f in FIELDS]
        yield f"| {model} | {prompt} | " + " | ".join(f"{p:.2%}" for p in scores) + " |"


def run_table(configs):
    yield "| Model | Prompt | Run | Passed | Rate | Seconds | Tokens | Fenced | Fence only | API errors |"
    yield "|---|---|---:|---:|---:|---:|---:|---:|---:|---:|"
    for (model, prompt), rows in configs.items():
        for i, r in enumerate(rows, 1):
            link = f"[{i}](results/{r['run_id']}/summary.json)"
            yield (f"| {model} | {prompt} | {link} | {r['passed']}/{r['total']} | "
                   f"{r['pass_rate']:.1%} | {r['seconds']:.3f} | "
                   f"{r['tokens']['totalTokenCount']} | {r['fences']} | {r['fence_only']} | {r['api_errors']} |")


if __name__ == "__main__":
    configs = {}
    for filename in ["matrix.json", "extra.json"]:
        manifest = json.loads((Path("results") / filename).read_text())
        configs.update(groups(manifest))
    for render in (table, field_table, run_table):
        print(*render(configs), sep="\n", end="\n\n")
