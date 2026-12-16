# 20261216T155405276193Z-gemini-3.5-flash-lite-v2

| Model | Prompt | Passed | Rate | Seconds | Tokens | API errors |
|---|---|---:|---:|---:|---:|---:|
| gemini-3.5-flash-lite | v2 | 34/40 | 85.0% | 180.993 | 13083 | 1 |

intent 95.0% | order_id 97.5% | amount 97.5% | currency 97.5% | urgency 90.0% | needs_human 95.0%

Markdown fences broke 0 replies. In 0 the wrapper was the only defect.

## Failures (expected → actual)

- `legal-letter` urgency "normal" → "high"
- `no-receipt` TimeoutError after 8 attempts
- `hacked` intent "billing_error" → "other"
- `chargeback` urgency "normal" → "high"
- `slow-dispute` needs_human true → false
- `legal-refund` urgency "normal" → "high"
