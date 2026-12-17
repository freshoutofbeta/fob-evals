"""Check the evidence without calling a model or trusting recorded scores."""
import csv
import json
from pathlib import Path

from evals.compare import changes_table, comparison, field_table, groups, run_table, table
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
    for make_table in (table, field_table, run_table, changes_table):
        assert "\n".join(make_table(configs)) in report


def test_invalid_runs_never_enter_comparison():
    old = json.loads((RESULTS / "arena/matrix.json").read_text())
    rows = [r for config in groups(old).values() for r in config]
    assert 0 < len(rows) < len(old["runs"])
    assert all(r["valid"] and r["api_errors"] == 0 for r in rows)


def test_matrix_keeps_all_attempts_and_reports_valid_repeats():
    manifest = json.loads((RESULTS / "matrix.json").read_text())
    aggregate = json.loads((RESULTS / "comparison/summary.json").read_text())
    assert comparison(manifest) == aggregate
    captured = {p.parent.name for p in RESULTS.glob("*/run.json")
                if manifest["started"] <= json.loads(p.read_text())["started"] < manifest["ended"]}
    assert captured == set(manifest["runs"])
    for run in captured:
        folder = RESULTS / run
        summary = json.loads((folder / "summary.json").read_text())
        rows = read_rows(folder / "raw.jsonl")
        assert summary["valid"] == all("error" not in row for row in rows)
        assert summary["model"] in manifest["models"]
        assert summary["ended"] <= manifest["ended"]
        assert len(rows) == 40
        assert summary["prompt"] in ("v1", "v2")
        if summary["valid"]:
            assert all(row["version"] == summary["model"] for row in rows)


def test_interrupted_recordings_are_labelled_and_excluded():
    archive = RESULTS / "arena/interrupted"
    attempts = json.loads((archive / "summary.json").read_text())["runs"]
    assert {r["run_id"] for r in attempts} == {p.parent.name for p in archive.glob("*/raw.jsonl")}
    for r in attempts:
        rows = read_rows(archive / r["run_id"] / "raw.jsonl")
        assert not r["valid"]
        assert r["saved_rows"] == len(rows) < r["cases"]
        assert r["api_errors"] == sum("error" in row for row in rows)


def test_baseline_failures_have_content_differences():
    manifest = json.loads((RESULTS / "matrix.json").read_text())
    for (_, prompt), rows in groups(manifest).items():
        if prompt == "v1":
            for run in rows:
                verdicts = read_rows(RESULTS / run["run_id"] / "verdicts.jsonl")
                assert all(not v["errors"] for v in verdicts)
                assert all(v["diffs"] for v in verdicts if not v["passed"])
