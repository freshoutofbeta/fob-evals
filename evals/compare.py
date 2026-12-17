"""Rebuild the comparison from frozen run summaries without API calls."""
import json
from collections import defaultdict
from datetime import datetime
from pathlib import Path
from statistics import mean

from .graders import FIELDS


def read_summary(name):
    return json.loads((Path("results") / name / "summary.json").read_text())


def groups(manifest):
    configs = defaultdict(list)
    if len(set(manifest["runs"])) != len(manifest["runs"]):
        raise ValueError("Duplicate run ID")
    for name in manifest["runs"]:
        s = read_summary(name)
        if s["valid"] and not s["api_errors"]:
            configs[s["model"], s["prompt"]].append(s)
    return dict(sorted(configs.items()))


def spread(rows):
    # Use counts to avoid rounding errors at the stability threshold.
    counts = [r["passed"] for r in rows]
    return 100 * (max(counts) - min(counts)) / rows[0]["total"]


def table(configs):
    yield "| Model | Prompt | Mean pass rate | format_strict | Pass range | Spread | Within 5 pp |"
    yield "|---|---|---:|---:|---:|---:|---|"
    for (model, prompt), rows in configs.items():
        rates = [r["pass_rate"] for r in rows]
        strict = mean(r["format_strict"] for r in rows)
        check = "PASS" if spread(rows) <= 5 else "FAIL"
        if len(rows) < 3:
            check = "incomplete"
        yield (f"| {model} | {prompt} | {mean(rates):.2%} | {strict:.2%} | "
               f"{min(rates):.1%}–{max(rates):.1%} | {spread(rows):.1f} pp | {check} |")


def field_table(configs):
    yield "| Model | Prompt | " + " | ".join(FIELDS) + " |"
    yield "|---|---|" + "---:|" * len(FIELDS)
    for (model, prompt), rows in configs.items():
        scores = [mean(r["field_accuracy"][f] for r in rows) for f in FIELDS]
        yield f"| {model} | {prompt} | " + " | ".join(f"{p:.2%}" for p in scores) + " |"


def run_table(configs):
    yield "| Run ID | Repeat | Passed | Pass rate | format_strict | Timer (s) | UTC span (s) | Tokens | Retries |"
    yield "|---|---:|---:|---:|---:|---:|---:|---:|---:|"
    for rows in configs.values():
        for i, r in enumerate(rows, 1):
            link = f"[{r['run_id']}](results/{r['run_id']}/summary.json)"
            yield (f"| {link} | {i} | {r['passed']}/{r['total']} | "
                   f"{r['pass_rate']:.1%} | {r['format_strict']:.1%} | {r['seconds']:.3f} | "
                   f"{utc_seconds(r):.3f} | {r['tokens']['totalTokenCount']} | {r['retries']} |")


def paired_changes(configs):
    for (model, prompt), rows in configs.items():
        if prompt != "v1":
            continue
        for i, (before, after) in enumerate(zip(rows, configs[model, "v2"], strict=True), 1):
            old, new = set(before["failed_ids"]), set(after["failed_ids"])
            yield dict(model=model, repeat=i, v1=before["run_id"], v2=after["run_id"],
                       fixed=sorted(old - new), regressions=sorted(new - old))


def changes_table(configs):
    yield "| Model | Repeat | Newly passing | Newly failing |"
    yield "|---|---:|---:|---|"
    for pair in paired_changes(configs):
        failures = ", ".join(f"`{name}`" for name in pair["regressions"]) or "None"
        yield f"| {pair['model']} | {pair['repeat']} | {len(pair['fixed'])} | {failures} |"


def utc_seconds(run):
    delta = datetime.fromisoformat(run["ended"]) - datetime.fromisoformat(run["started"])
    return round(delta.total_seconds(), 3)


def comparison(manifest):
    configs = groups(manifest)
    models = manifest["models"]
    metrics = {}
    for model in models:
        for prompt in ("v1", "v2"):
            rows = configs[model, prompt]
            if len(rows) != 3 or any(r["total"] != 40 for r in rows):
                raise ValueError(f"Incomplete configuration {model}/{prompt}")
            metrics[f"{model}/{prompt}"] = dict(
                run_ids=[r["run_id"] for r in rows],
                failures=sum(r["total"] - r["passed"] for r in rows),
                field_misses={f: sum(r["total"] - r["field_correct"][f] for r in rows)
                              for f in FIELDS},
                mean_pass_percent=round(100 * mean(r["pass_rate"] for r in rows), 6),
                mean_format_strict_percent=round(100 * mean(r["format_strict"] for r in rows), 6),
                spread_pp=spread(rows))

    def difference(left, right):
        # The same suite and repeat count give every config the same denominator.
        return round(100 * (sum(r["passed"] for r in left) - sum(r["passed"] for r in right))
                     / sum(r["total"] for r in left), 6)

    gains = {m: difference(configs[m, "v2"], configs[m, "v1"]) for m in models}
    gaps = {p: max(difference(configs[m, p], configs[n, p]) for m in models for n in models)
            for p in ("v1", "v2")}
    valid = [s for rows in configs.values() for s in rows]
    ids = {s["run_id"] for s in valid}
    invalid = [name for name in manifest["runs"] if name not in ids]
    timing = {r["run_id"]: {"timer_seconds": r["seconds"], "utc_seconds": utc_seconds(r)}
              for r in valid}
    fastest = min((utc_seconds(r), r['run_id']) for r in valid)
    return dict(configs=metrics, prompt_gain_pp=gains, model_gap_pp=gaps,
                paired_changes=list(paired_changes(configs)),
                valid_runs=len(valid), invalid_runs=len(invalid), invalid_ids=invalid,
                cases_scored=sum(s["total"] for s in valid),
                retries=sum(s["retries"] for s in valid),
                tokens=sum(s["tokens"]["totalTokenCount"] for s in valid),
                timing=timing, fastest_seconds=fastest[0], fastest_id=fastest[1],
                under_two_minutes=sum(utc_seconds(s) < 120 for s in valid),
                matrix_seconds=manifest["seconds"])


if __name__ == "__main__":
    matrix = json.loads(Path("results/matrix.json").read_text())
    grouped = groups(matrix)
    print(f"Invalid runs excluded: {len(matrix['runs']) - sum(map(len, grouped.values()))}\n")
    for render in (table, field_table, run_table, changes_table):
        print(*render(grouped), sep="\n", end="\n\n")
