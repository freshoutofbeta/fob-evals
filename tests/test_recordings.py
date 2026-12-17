"""Check the evidence without calling a model or trusting recorded scores."""
import csv
import json
from pathlib import Path

from evals.compare import field_table, groups, run_table, table
from evals.report import evaluate, read_rows, render

RESULTS = Path("results")


def test_saved_runs_reproduce_the_reports():
    with (RESULTS / "history.csv").open(newline="") as stream:
        history = list(csv.DictReader(stream))
    assert history and len({row["run_id"] for row in history}) == len(history)
    for row in history:
        folder = RESULTS / row["run_id"]
        score, verdicts = evaluate(folder)
        assert score == json.loads((folder / "summary.json").read_text())
        assert verdicts == read_rows(folder / "verdicts.jsonl")
        assert render(score, verdicts) == (folder / "summary.md").read_text(encoding="utf-8")
        assert all(str(score[field]) == value for field, value in row.items())


def test_comparison_uses_identical_inputs():
    prompts = {}
    snapshots = set()
    seen = set()
    for path in ["matrix.json", "arena/matrix.json", "arena/extra.json"]:
        for run in json.loads((RESULTS / path).read_text())["runs"]:
            assert run not in seen
            seen.add(run)
            folder = RESULTS / run
            snapshots.add((folder / "cases.jsonl").read_bytes())
            info = json.loads((folder / "run.json").read_text())
            assert info["settings"]["temperature"] == 0
            text = (folder / "prompt.txt").read_bytes()
            assert text == prompts.setdefault(info["prompt"], text)
    assert len(snapshots) == 1


def test_results_tables_match_the_frozen_matrix():
    manifest = json.loads((RESULTS / "matrix.json").read_text())
    configs = groups(manifest)
    assert len(manifest["models"]) >= 2
    for model in manifest["models"]:
        for prompt in ("v1", "v2"):
            runs = configs[model, prompt]
            assert len(runs) == 3
            assert all(r["total"] == 40 for r in runs)
    report = Path("RESULTS.md").read_text(encoding="utf-8")
    for make_table in (table, field_table, run_table):
        assert "\n".join(make_table(configs)) in report
