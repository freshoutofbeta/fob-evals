"""Check the evidence without calling a model or trusting recorded scores."""
import csv
import json
from pathlib import Path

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
    for path in [RESULTS / "matrix.json", RESULTS / "extra.json"]:
        for run in json.loads(path.read_text())["runs"]:
            folder = RESULTS / run
            snapshots.add((folder / "cases.jsonl").read_bytes())
            info = json.loads((folder / "run.json").read_text())
            assert info["settings"]["temperature"] == 0
            text = (folder / "prompt.txt").read_bytes()
            assert text == prompts.setdefault(info["prompt"], text)
    assert len(snapshots) == 1
