"""Exercise the examples without making any network requests."""
import json
import sys
from pathlib import Path
from urllib.error import HTTPError

import pytest

from evals import capture, models, run_evals
from evals.report import evaluate, read_cases, read_rows, save


def test_regressions_trace_to_actual_field_errors():
    cases = read_cases(Path("cases/cases.jsonl"))
    assert len(cases) == 40
    regressions = [c for c in cases if c["source"] == "from_failure"]
    assert len(regressions) >= 10
    for case in regressions:
        folder = Path("results") / case["run_id"]
        summary, verdicts = evaluate(folder)
        assert summary["prompt"] == "v1"
        seed = next(v for v in verdicts if v["id"] == case["seed_id"])
        assert not seed["passed"]
        assert case["field"] in (seed["diffs"] or seed.get("inside_fence", {}))


@pytest.fixture
def saved(tmp_path, monkeypatch):
    cases = read_cases(Path("cases/cases.jsonl"))[:2]
    monkeypatch.chdir(tmp_path)
    Path("prompt.txt").write_text("Extract.")
    answers = iter([json.dumps(cases[0]["expected"]), "oops"])

    def stub(model, text):
        assert text.startswith("Extract.\n\nTicket:\n")
        return {"text": next(answers), "usage": {"totalTokenCount": 17}}

    monkeypatch.setattr(capture, "generate", stub)
    folder = capture.capture("offline", Path("prompt.txt"), cases, 1)
    summary, verdicts = evaluate(folder)
    save(folder, summary, verdicts)
    return folder


def test_replay_recalculates_without_history_or_api(saved, monkeypatch):
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    (saved / "summary.json").write_text("{}")
    (saved / "verdicts.jsonl").write_text("")
    history = saved.parent / "history.csv"
    before = history.read_text()
    for threshold, exit_code in [("0.50", 0), ("0.51", 1)]:
        monkeypatch.setattr(sys, "argv", ["evals", "--replay", str(saved),
                                          "--min-pass-rate", threshold])
        assert run_evals.main() == exit_code
    assert history.read_text() == before
    assert (saved / "summary.json").read_text() == "{}"


def test_incomplete_replay_is_rejected(saved):
    path = saved / "raw.jsonl"
    path.write_text(json.dumps(read_rows(path)[0]) + "\n")
    with pytest.raises(ValueError, match="IDs"):
        evaluate(saved)


def test_backoff_for_busy_service(monkeypatch):
    attempts = iter([429, 503, 200])
    sleeps = []

    def respond(request, timeout):
        from io import BytesIO
        status = next(attempts)
        if status != 200:
            raise HTTPError("offline", status, "", {}, None)
        return BytesIO(b"{}")

    monkeypatch.setenv("GEMINI_API_KEY", "")
    monkeypatch.setattr(models, "urlopen", respond)
    monkeypatch.setattr(models.time, "sleep", sleeps.append)
    data, retries = models.request("/local")
    assert data == {} and len(retries) == 2
    assert 1 <= sleeps[0] < 2 <= sleeps[1] < 3


def test_only_final_text_counts(monkeypatch):
    parts = [{"text": "scratch", "thought": True}, {"text": "a"}, {"text": "b"}]
    response = {"candidates": [{"content": {"parts": parts}}]}
    monkeypatch.setattr(models, "request", lambda *args: (response, []))
    assert models.generate("offline", "Ticket")["text"] == "ab"
    parts.pop()
    parts.pop()
    assert models.generate("offline", "Ticket")["text"] == ""
