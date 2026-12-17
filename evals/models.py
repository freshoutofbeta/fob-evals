"""Small Gemini REST adapter. Persist model output, never request headers."""
import json
import os
import random
import re
import time
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

BASE = "https://generativelanguage.googleapis.com/v1beta/models"
TEMPERATURE = 0
MAX_ATTEMPTS = 14


class RequestFailure(RuntimeError):
    def __init__(self, reason, retries, daily=False):
        super().__init__(reason)
        self.retries = retries
        self.daily = daily


def quota_info(error):
    """Use Gemini's quota hint when present. Never log the error body."""
    try:
        message = error.read(65536).decode(errors="replace")
    except OSError:
        return 0, False, {}
    hint = re.search(r'(?:retry in\s+|"retryDelay"\s*:\s*")([0-9]+(?:\.[0-9]+)?)s',
                     message, re.IGNORECASE)
    delay = min(float(hint.group(1)), 60) if hint else 0
    daily = bool(re.search(r"per ?day|daily quota|requests_per_day", message, re.I))
    limits = re.findall(r'limit: (\d+), model:', message)
    details = {"limits": sorted(set(map(int, limits)))} if limits else {}
    return delay, daily, details


def retry_seconds(error):
    return quota_info(error)[0]


def request(suffix, payload=None, pace=None):
    data = json.dumps(payload).encode() if payload is not None else None
    headers = {"Content-Type": "application/json",
               "x-goog-api-key": os.environ["GEMINI_API_KEY"]}
    req = Request(BASE + suffix, data, headers)
    retries = []
    for attempt in range(MAX_ATTEMPTS):
        if pace:
            pace()
        wait, details = 0, {}
        try:
            with urlopen(req, timeout=30) as response:
                return json.load(response), retries
        except HTTPError as exc:
            reason = f"HTTP {exc.code}"
            if exc.code not in {408, 429, 500, 502, 503, 504}:
                raise RequestFailure(reason, retries) from None
            if exc.code == 429:
                wait, daily, details = quota_info(exc)
                if daily:
                    raise RequestFailure(f"HTTP 429 daily quota {details}", retries, True) from None
        except (URLError, TimeoutError, ConnectionError) as exc:
            reason = type(exc).__name__
        if attempt + 1 == MAX_ATTEMPTS:
            raise RequestFailure(f"{reason} after {attempt + 1} attempts", retries)
        delay = max(wait, min(2 ** attempt, 15)) + random.random()
        retries.append({"error": reason, "backoff_s": round(delay, 3), **details})
        time.sleep(delay)


def generation_config(model):
    config = {"temperature": TEMPERATURE}
    if model in {"gemma-4-26b-a4b-it", "gemini-3.5-flash-lite", "gemini-3.1-flash-lite"}:
        config["thinkingConfig"] = {"thinkingLevel": "MINIMAL"}
    return config


def generate(model, text, pace=None):
    payload = {
        "contents": [{"role": "user", "parts": [{"text": text}]}],
        "generationConfig": generation_config(model),
    }
    response, retries = request(f"/{model}:generateContent", payload, pace)
    candidate = (response.get("candidates") or [{}])[0]
    parts = candidate.get("content", {}).get("parts", [])
    return {
        "text": "".join(p.get("text", "") for p in parts if not p.get("thought")),
        "finish": candidate.get("finishReason", "NO_CANDIDATE"),
        "version": response.get("modelVersion"),
        "usage": response.get("usageMetadata", {}),
        "retries": retries,
    }
