# 20261216T155601500180Z-gemma-4-26b-a4b-it-v2

| Model | Prompt | Passed | Rate | Seconds | Tokens | API errors |
|---|---|---:|---:|---:|---:|---:|
| gemma-4-26b-a4b-it | v2 | 34/40 | 85.0% | 221.486 | 12168 | 3 |

intent 90.0% | order_id 92.5% | amount 92.5% | currency 92.5% | urgency 87.5% | needs_human 92.5%

Markdown fences broke 0 replies. In 0 the wrapper was the only defect.

## Failures (expected → actual)

- `legal-letter` urgency "normal" → "high"
- `never-mind` intent "shipping_status" → "other"
- `card-screenshot` TimeoutError after 8 attempts
- `drop-off` HTTP 503 after 8 attempts
- `legal-refund` urgency "normal" → "high"
- `guest-checkout` HTTP 503 after 8 attempts
