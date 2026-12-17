"""Recompute every score from saved answers and frozen labels, offline."""
import csv
import json

from .graders import FIELDS, grade, schema_errors


def read_rows(path):
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def read_cases(path):
    cases = read_rows(path)
    if not cases or len({c["id"] for c in cases}) != len(cases):
        raise ValueError("Provide at least one case, with unique IDs.")
    for case in cases:
        errors = schema_errors(case["expected"])
        if errors or not case["input"].strip():
            raise ValueError(f"{case['id']}: {errors or 'empty input'}")
    return cases


def evaluate(folder):
    info = json.loads((folder / "run.json").read_text())
    cases = read_cases(folder / "cases.jsonl")
    raw = read_rows(folder / "raw.jsonl")
    if [r["id"] for r in raw] != [c["id"] for c in cases]:
        raise ValueError("Saved responses do not match the case IDs and order.")
    verdicts = []
    for case, answer in zip(cases, raw):
        verdict = grade("" if "error" in answer else answer["text"], case["expected"])
        if "error" in answer:
            verdict["errors"] = [answer["error"]]
        verdicts.append({"id": case["id"], **verdict})

    total = len(cases)
    passed = sum(v["passed"] for v in verdicts)
    correct = {f: sum(f in v["correct"] for v in verdicts) for f in FIELDS}
    tokens = {name: sum(r["usage"].get(name, 0) for r in raw) for name in
              ("promptTokenCount", "candidatesTokenCount", "thoughtsTokenCount", "totalTokenCount")}
    errors = sum("error" in r for r in raw)
    summary = dict(**info, valid=errors == 0, total=total, passed=passed, pass_rate=passed / total,
                   from_failure=sum(c.get("source") == "from_failure" for c in cases),
                   field_correct=correct, field_accuracy={f: n / total for f, n in correct.items()},
                   tokens=tokens, api_errors=errors,
                   missing_usage=sum("totalTokenCount" not in r["usage"] for r in raw),
                   fences=sum(v["fenced"] for v in verdicts),
                   format_strict=sum(v["format_strict"] for v in verdicts) / total,
                   retries=sum(len(r.get("retries", [])) for r in raw),
                   failed_ids=[v["id"] for v in verdicts if not v["passed"]])
    return summary, verdicts


def differences(diffs):
    return ", ".join(
        f"{f} {json.dumps(d['expected'])} → {json.dumps(d['actual'])}"
        for f, d in diffs.items()
    )


def render(s, verdicts):
    status = "VALID" if s["valid"] else "INVALID — API errors. Excluded from comparisons."
    lines = [f"# {s['run_id']}", "", status, "",
             "| Model | Prompt | Passed | Rate | format_strict | Seconds | Tokens | API errors |",
             "|---|---|---:|---:|---:|---:|---:|---:|",
             f"| {s['model']} | {s['prompt']} | {s['passed']}/{s['total']} | "
             f"{s['pass_rate']:.1%} | {s['format_strict']:.1%} | {s['seconds']:.3f} | {s['tokens']['totalTokenCount']} "
             f"| {s['api_errors']} |", "",
             " | ".join(f"{f} {p:.1%}" for f, p in s["field_accuracy"].items()), "",
             f"Accepted a single Markdown fence for grading on {s['fences']} replies. "
             "Only raw JSON objects count toward format_strict.", "",
             "## Failures (expected → actual)", ""]
    for v in verdicts:
        if v["passed"]:
            continue
        reasons = v["errors"] + [differences(v["diffs"])]
        lines.append(f"- `{v['id']}` " + " · ".join(filter(None, reasons)))
    if not s["failed_ids"]:
        lines.append("All cases passed.")
    return "\n".join(lines) + "\n"


def save(folder, summary, verdicts):
    write_reports(folder, summary, verdicts)
    append_history(folder, summary)


def write_reports(folder, summary, verdicts):
    (folder / "verdicts.jsonl").write_text("".join(json.dumps(v) + "\n" for v in verdicts))
    (folder / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    (folder / "summary.md").write_text(render(summary, verdicts), encoding="utf-8")


def append_history(folder, summary):
    history = folder.parent / "history.csv"
    columns = "run_id,model,prompt,valid,total,passed,pass_rate,format_strict,seconds,api_errors".split(",")
    with history.open("a", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=columns, extrasaction="ignore", lineterminator="\n")
        if stream.tell() == 0:
            writer.writeheader()
        writer.writerow(summary)
