# 20261216T155601500180Z-gemma-4-26b-a4b-it-v2

INVALID — API errors. Excluded from comparisons.

| Model | Prompt | Passed | Rate | format_strict | Seconds | Tokens | API errors |
|---|---|---:|---:|---:|---:|---:|---:|
| gemma-4-26b-a4b-it | v2 | 34/40 | 85.0% | 92.5% | 221.486 | 12168 | 3 |

intent 90.0% | order_id 92.5% | amount 92.5% | currency 92.5% | urgency 87.5% | needs_human 92.5%

Accepted a single Markdown fence for grading on 0 replies. Only raw JSON objects count toward format_strict.

## Failures (expected → actual)

- `legal-letter` urgency "normal" → "high"
- `never-mind` intent "shipping_status" → "other"
- `card-screenshot` TimeoutError after 8 attempts
- `drop-off` HTTP 503 after 8 attempts
- `legal-refund` urgency "normal" → "high"
- `guest-checkout` HTTP 503 after 8 attempts
