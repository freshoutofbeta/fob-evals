"""One case passes only if the wire format and every field pass."""
import json
import math

ENUMS = {
    "intent": ("refund", "return", "shipping_status", "cancel", "billing_error", "other"),
    "currency": ("EUR", "USD", "GBP", None),
    "urgency": ("low", "normal", "high"),
}
FIELDS = ("intent", "order_id", "amount", "currency", "urgency", "needs_human")


def exact(actual, expected):
    # Python otherwise treats True and 1 as equal.
    return type(actual) is type(expected) and actual == expected


def normalize(value):
    """For free text. Read English whole numbers from zero to ninety-nine."""
    if not isinstance(value, str):
        return value
    text = " ".join(value.casefold().split())
    small = ("zero one two three four five six seven eight nine ten eleven twelve "
             "thirteen fourteen fifteen sixteen seventeen eighteen nineteen").split()
    tens = "twenty thirty forty fifty sixty seventy eighty ninety".split()
    if text in small:
        return small.index(text)
    words = text.replace("-", " ").split()
    if words and words[0] in tens:
        base = 20 + 10 * tens.index(words[0])
        if len(words) == 1:
            return base
        if len(words) == 2 and words[1] in small[1:10]:
            return base + small.index(words[1])
    return text


def number(value):
    return type(value) is int or (type(value) is float and math.isfinite(value))


def schema_errors(obj):
    if not isinstance(obj, dict):
        return ["expected a JSON object"]
    errors = [f"missing {f}" for f in FIELDS if f not in obj]
    errors += [f"unexpected {f}" for f in obj if f not in FIELDS]
    for field, choices in ENUMS.items():
        if field in obj and obj[field] not in choices:
            errors.append(f"invalid {field}")
    if obj.get("order_id") is not None and not isinstance(obj["order_id"], str):
        errors.append("order_id must be a string or null")
    if obj.get("amount") is not None and not number(obj["amount"]):
        errors.append("amount must be numeric or null")
    if "needs_human" in obj and type(obj["needs_human"]) is not bool:
        errors.append("needs_human must be boolean")
    return errors


def matches(field, actual, expected):
    if field == "order_id" and isinstance(actual, str) and isinstance(expected, str):
        return normalize(actual) == normalize(expected)
    if field == "amount" and number(actual) and number(expected):
        return actual == expected
    return exact(actual, expected)


def unique_object(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise ValueError("duplicate JSON field")
    return obj


def reject_constant(token):
    raise ValueError(f"invalid JSON number {token}")


def grade(text, expected):
    try:
        obj = json.loads(text, object_pairs_hook=unique_object, parse_constant=reject_constant)
        errors = schema_errors(obj)
    except ValueError as exc:
        obj = None
        errors = ["invalid JSON: " + str(exc)]
        if text.strip().startswith("```"):
            errors = ["invalid JSON: Markdown fence"]
    if not isinstance(obj, dict):
        return {"passed": False, "errors": errors, "correct": [], "diffs": {}}
    correct, diffs = [], {}
    for field in FIELDS:
        if field in obj and matches(field, obj[field], expected[field]):
            correct.append(field)
        else:
            diffs[field] = {"expected": expected[field], "actual": obj.get(field, "<missing>")}
    return {"passed": not (errors or diffs), "errors": errors, "correct": correct, "diffs": diffs}


def diagnose(text, expected):
    """Show mistakes under a single Markdown fence without granting credit."""
    result = grade(text, expected)
    lines = text.strip().splitlines()
    if len(lines) > 2 and lines[0].lower() in {"```json", "```"} and lines[-1] == "```":
        inner = grade("\n".join(lines[1:-1]), expected)
        result["inside_fence"] = inner["diffs"]
        result["fence_only"] = inner["passed"]
    return result
