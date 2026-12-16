"""Small Gemini REST adapter. Persist model output, never request headers."""
import json
import os
import random
import time
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

BASE = "https://generativelanguage.googleapis.com/v1beta/models"
TEMPERATURE = 0
MAX_ATTEMPTS = 8


def request(suffix, payload=None):
    data = json.dumps(payload).encode() if payload is not None else None
    headers = {"Content-Type": "application/json",
               "x-goog-api-key": os.environ["GEMINI_API_KEY"]}
    req = Request(BASE + suffix, data, headers)
    retries = []
    for attempt in range(MAX_ATTEMPTS):
        try:
            with urlopen(req, timeout=30) as response:
                return json.load(response), retries
        except HTTPError as exc:
            reason = f"HTTP {exc.code}"
            if exc.code not in {408, 429, 500, 502, 503, 504}:
                raise RuntimeError(reason) from None
        except (URLError, TimeoutError, ConnectionError) as exc:
            reason = type(exc).__name__
        if attempt + 1 == MAX_ATTEMPTS:
            raise RuntimeError(f"{reason} after {attempt + 1} attempts")
        delay = min(2 ** attempt, 30) + random.random()
        retries.append({"error": reason, "backoff_s": round(delay, 3)})
        time.sleep(delay)


def generation_config(model):
    config = {"temperature": TEMPERATURE}
    if model in {"gemma-4-26b-a4b-it", "gemini-3.5-flash-lite", "gemini-3.1-flash-lite"}:
        config["thinkingConfig"] = {"thinkingLevel": "MINIMAL"}
    return config


def generate(model, text):
    payload = {
        "contents": [{"role": "user", "parts": [{"text": text}]}],
        "generationConfig": generation_config(model),
    }
    response, retries = request(f"/{model}:generateContent", payload)
    candidate = (response.get("candidates") or [{}])[0]
    parts = candidate.get("content", {}).get("parts", [])
    return {
        "text": "".join(p.get("text", "") for p in parts if not p.get("thought")),
        "finish": candidate.get("finishReason", "NO_CANDIDATE"),
        "version": response.get("modelVersion"),
        "usage": response.get("usageMetadata", {}),
        "retries": retries,
    }
