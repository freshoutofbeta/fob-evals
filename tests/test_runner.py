"""Exercise the examples without making any network requests."""
import json
import sys
from argparse import Namespace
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
        assert case["field"] in seed["diffs"]


@pytest.fixture
def saved(tmp_path, monkeypatch):
    cases = read_cases(Path("cases/cases.jsonl"))[:2]
    monkeypatch.chdir(tmp_path)
    Path("prompt.txt").write_text("Extract.")
    answers = iter([json.dumps(cases[0]["expected"]), "oops"])

    def stub(model, text, pace):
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


def test_runs_share_one_threshold(tmp_path, monkeypatch):
    cases = read_cases(Path("cases/cases.jsonl"))[:1]
    monkeypatch.chdir(tmp_path)
    Path("test.jsonl").write_text(json.dumps(cases[0]) + "\n")
    Path("one.txt").write_text("Extract.")
    answers = iter(["nonsense", json.dumps(cases[0]["expected"])])

    def responder(*args):
        return {"text": next(answers), "usage": {"totalTokenCount": 17}}

    monkeypatch.setattr(capture, "generate", responder)
    monkeypatch.setattr(run_evals, "arguments", lambda: Namespace(
        model="offline", prompt=Path("one.txt"), cases=Path("test.jsonl"),
        replay=None, rpm=None, runs=2, concurrency=1, interval=0, min_pass_rate=0.5))
    assert run_evals.main() == 1
    assert len(list(Path("results").glob("*/summary.json"))) == 2


@pytest.mark.parametrize("flag, value", [("--concurrency", "0"), ("--runs", "-1"),
                                          ("--rpm", "0"), ("--interval", "nan"), ("--min-pass-rate", "90")])
def test_bad_flags_are_rejected(monkeypatch, flag, value):
    monkeypatch.setattr(sys, "argv", ["evals", "--replay", "offline", flag, value])
    with pytest.raises(SystemExit) as exc:
        run_evals.arguments()
    assert exc.value.code == 2


def test_one_transport_error_invalidates_entire_run(saved, monkeypatch):
    path = saved / "raw.jsonl"
    rows = read_rows(path)
    error = {"error": "HTTP 503", "text": "", "usage": {}}
    rows[1].update(error)
    path.write_text("".join(json.dumps(r) + "\n" for r in rows))
    summary, _ = evaluate(saved)
    assert not summary["valid"]
    assert summary["api_errors"] == 1 and summary["pass_rate"] == 0.5
    monkeypatch.setattr(sys, "argv", ["evals", "--replay", str(saved), "--min-pass-rate", "0.5"])
    assert run_evals.main() == 1
    monkeypatch.setattr(sys, "argv", ["evals", "--replay", str(saved)])
    assert run_evals.main() == 1
    rows[0].update(error)
    path.write_text("".join(json.dumps(r) + "\n" for r in rows))
    monkeypatch.setattr(sys, "argv", ["evals", "--replay", str(saved)])
    assert run_evals.main() == 1


def test_throttling_respects_quota_hint(monkeypatch):
    from io import BytesIO

    replies = iter([429, 200])
    sleeps = []

    def respond(request, timeout):
        if next(replies) == 429:
            body = BytesIO(b'{"retryDelay": "12s"}')
            raise HTTPError("offline", 429, "", {}, body)
        return BytesIO(b"{}")

    monkeypatch.setenv("GEMINI_API_KEY", "")
    monkeypatch.setattr(models, "urlopen", respond)
    monkeypatch.setattr(models.time, "sleep", sleeps.append)
    _, retries = models.request("/local")
    assert len(sleeps) == 1 and 12 <= sleeps[0] < 13
    assert retries == [{"error": "HTTP 429", "backoff_s": round(sleeps[0], 3)}]
    assert models.retry_seconds(BytesIO(b"Please retry in 3.1s")) == 3.1
    assert models.retry_seconds(BytesIO(b"retry in 900s")) == 60
    assert models.retry_seconds(BytesIO(b"retry later")) == 0


def test_daily_limit_cancels_pending_calls(tmp_path, monkeypatch):
    from io import BytesIO

    attempts = []

    def respond(request, timeout):
        attempts.append(1)
        body = BytesIO(b'{"message":"limit: 20, model: test. Requests per day"}')
        raise HTTPError("offline", 429, "", {}, body)

    cases = read_cases(Path("cases/cases.jsonl"))[:4]
    monkeypatch.chdir(tmp_path)
    monkeypatch.setenv("GEMINI_API_KEY", "")
    monkeypatch.setattr(models, "urlopen", respond)
    Path("prompt.txt").write_text("Extract.")
    folder = capture.capture("offline", Path("prompt.txt"), cases, 1)
    summary, verdicts = evaluate(folder)
    assert len(attempts) == 1
    assert summary["daily_limit"] and not summary["valid"]
    assert summary["api_errors"] == len(cases)
    assert "20" in verdicts[0]["errors"][0]


def test_exhaustion_preserves_attempts_and_paces_retries(monkeypatch):
    def respond(request, timeout):
        raise HTTPError("offline", 503, "", {}, None)

    starts = []
    monkeypatch.setenv("GEMINI_API_KEY", "")
    monkeypatch.setattr(models, "urlopen", respond)
    monkeypatch.setattr(models.time, "sleep", lambda _: None)
    with pytest.raises(models.RequestFailure) as failure:
        models.request("/local", pace=lambda: starts.append(1))
    assert len(starts) == models.MAX_ATTEMPTS
    assert len(failure.value.retries) == len(starts) - 1
    assert not failure.value.daily


def test_minute_budget_spacing_and_reset(monkeypatch):
    now = [50.0]

    def advance(delay):
        now[0] += delay

    monkeypatch.setattr(capture.time, "sleep", advance)
    monkeypatch.setattr(capture.time, "time", lambda: now[0])
    monkeypatch.setattr(capture.time, "monotonic", lambda: now[0])
    pacer = capture.Pacer(interval=2, rpm=2)
    for expected in [50, 52, 60.5, 62.5, 120.5]:
        pacer.wait()
        assert now[0] == expected


def test_gate_accepts_fenced_correct_answers_at_full_threshold(saved, monkeypatch):
    cases = read_cases(saved / "cases.jsonl")
    rows = read_rows(saved / "raw.jsonl")
    for row, case in zip(rows, cases):
        row["text"] = "```json\n" + json.dumps(case["expected"]) + "\n```"
    (saved / "raw.jsonl").write_text("".join(json.dumps(r) + "\n" for r in rows))
    summary, _ = evaluate(saved)
    assert summary["pass_rate"] == 1 and summary["format_strict"] == 0
    monkeypatch.setattr(sys, "argv", ["evals", "--replay", str(saved), "--min-pass-rate", "1"])
    assert run_evals.main() == 0


def test_matrix_resume_repeats_only_the_invalid_configuration(tmp_path, monkeypatch):
    from evals import matrix

    case = read_cases(Path("cases/cases.jsonl"))[0]
    monkeypatch.chdir(tmp_path)
    for folder in ["cases", "prompts", "results/discovery"]:
        Path(folder).mkdir(parents=True)
    Path("cases/cases.jsonl").write_text(json.dumps(case) + "\n")
    for name in ["v1", "v2"]:
        Path(f"prompts/{name}.txt").write_text(name)
    plan = dict(models=["offline"], prompt_order=["v1", "v1", "v2", "v2"],
                stagger_s=0, concurrency=1, interval=0)
    Path("results/discovery/m2_budget.json").write_text(json.dumps(plan))
    Path("results/discovery/m2_pacing.json").write_text('{"settings": {}}')
    path = Path("results/repeats.json")
    monkeypatch.setattr(matrix.subprocess, "check_output", lambda *a, **kw: "offline")
    monkeypatch.setenv("GEMINI_API_KEY", "offline")
    calls = []

    def answer(model, text, pace):
        calls.append(text.splitlines()[0])
        if len(calls) == 2:
            raise models.RequestFailure("HTTP 503", [])
        return {"text": "{}", "usage": {}}

    monkeypatch.setattr(capture, "generate", answer)
    monkeypatch.setattr(sys, "argv", ["matrix", "v1", "--manifest", str(path)])
    with pytest.raises(SystemExit, match="Invalid capture"):
        matrix.main()
    matrix.main()
    monkeypatch.setattr(sys, "argv", ["matrix", "v2", "--manifest", str(path)])
    matrix.main()
    manifest = json.loads(path.read_text())
    assert calls == ["v1", "v1", "v1", "v2", "v2"]
    assert len(manifest["runs"]) == 5 and "ended" in manifest
    assert [evaluate(path.parent / run)[0]["valid"] for run in manifest["runs"]] == [
        True, False, True, True, True]
