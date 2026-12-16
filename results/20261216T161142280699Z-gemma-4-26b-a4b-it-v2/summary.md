# 20261216T161142280699Z-gemma-4-26b-a4b-it-v2

| Model | Prompt | Passed | Rate | Seconds | Tokens | API errors |
|---|---|---:|---:|---:|---:|---:|
| gemma-4-26b-a4b-it | v2 | 36/40 | 90.0% | 191.249 | 12840 | 1 |

intent 95.0% | order_id 97.5% | amount 97.5% | currency 97.5% | urgency 92.5% | needs_human 97.5%

Markdown fences broke 0 replies. In 0 the wrapper was the only defect.

## Failures (expected → actual)

- `legal-letter` urgency "normal" → "high"
- `callback` HTTP 503 after 8 attempts
- `never-mind` intent "shipping_status" → "other"
- `legal-refund` urgency "normal" → "high"
