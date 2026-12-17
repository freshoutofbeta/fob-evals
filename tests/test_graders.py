import json

import pytest

from evals.graders import exact, grade, normalize, schema_errors

LABEL = dict(intent="refund", order_id="FOB-01234", amount=50,
             currency="GBP", urgency="normal", needs_human=False)


def check(**changes):
    return grade(json.dumps({**LABEL, **changes}), LABEL)


def test_happy_path():
    assert check()["passed"]


def test_exact_is_type_sensitive():
    assert not exact(False, 0)
    assert not exact("GBP", "gbp")


@pytest.mark.parametrize("value, expected", [
    ("  Send\t BACK ", "send back"), ("fifty", 50), ("Twenty-Six", 26),
    ("zero", 0), ("ninety nine", 99), ("fifty quid", "fifty quid"), (None, None),
])
def test_normalization(value, expected):
    assert normalize(value) == expected


def test_id_is_normalized_but_digits_matter():
    assert check(order_id=" fob-01234 ")["passed"]
    assert check(order_id="FOB-1234")["diffs"] == {
        "order_id": {"expected": "FOB-01234", "actual": "FOB-1234"}}


def test_json_number():
    assert check(amount=50.0)["passed"]
    assert not check(amount=50.01)["passed"]


@pytest.mark.parametrize("bad", [
    {"amount": True}, {"amount": "fifty"}, {"amount": "50"}, {"order_id": 1234},
    {"currency": "gbp"}, {"intent": "exchange"}, {"urgency": "urgent"},
    {"needs_human": 0}, {"needs_human": "false"}, {"extra": "surprise"},
])
def test_schema_rejections(bad):
    result = check(**bad)
    assert result["errors"] and not result["passed"]


def test_missing_is_different_from_null():
    obj = {**LABEL, "amount": None, "currency": None, "order_id": None}
    assert grade(json.dumps(obj), obj)["passed"]
    assert not grade(json.dumps(LABEL | {"amount": None, "currency": None}), obj)["passed"]
    del obj["amount"]
    assert "missing amount" in schema_errors(obj)


@pytest.mark.parametrize("text", ["", "Oops!", "[]", "false", "null",
                                  '{"a":1,"a":2}', '{"amount": NaN}', '{"amount": Infinity}'])
def test_bad_payloads_get_no_credit(text):
    result = grade(text, LABEL)
    assert not result["passed"] and not result["correct"] and result["errors"]


@pytest.mark.parametrize("language", ["json", "JSON", ""])
def test_one_fence_can_pass_without_strict_format(language):
    result = grade(f"  ```{language}\r\n{json.dumps(LABEL)}\r\n```\n", LABEL)
    assert result["passed"] and result["fenced"] and not result["format_strict"]


def test_format_does_not_depend_on_field_correctness():
    assert check()["format_strict"]
    assert check(currency="USD")["format_strict"]
    assert check(amount="50")["format_strict"]
    body = json.dumps({**LABEL, "currency": "USD"})
    result = grade(f"```json\n{body}\n```", LABEL)
    assert result["diffs"]["currency"]["actual"] == "USD"
    assert len(result["correct"]) == 5
    assert not result["passed"] and not result["format_strict"]


@pytest.mark.parametrize("wrapper", [
    "Here you go: {}", "{} done", "Here:\n```json\n{}\n```", "```json\n{}\n```\nOK",
    "```json\n{0}\n```\n```json\n{0}\n```", "```js\n{}\n```", "```json\n{}",
    "```json\n???\n```", "```json\n[{}]\n```", "```json\n```json\n{}\n```\n```",
])
def test_prose_multiple_or_invalid_blocks_fail(wrapper):
    result = grade(wrapper.format(json.dumps(LABEL)), LABEL)
    assert not result["passed"] and not result["format_strict"] and not result["correct"]


def test_wrong_field_does_not_erase_correct_fields():
    result = check(intent="return")
    assert len(result["correct"]) == 5
    assert not result["passed"]
