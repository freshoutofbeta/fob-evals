# 20261216T160506673849Z-gemini-3.5-flash-lite-v2

| Model | Prompt | Passed | Rate | Seconds | Tokens | API errors |
|---|---|---:|---:|---:|---:|---:|
| gemini-3.5-flash-lite | v2 | 32/40 | 80.0% | 145.978 | 13407 | 0 |

intent 97.5% | order_id 100.0% | amount 100.0% | currency 95.0% | urgency 90.0% | needs_human 97.5%

Markdown fences broke 0 replies. In 0 the wrapper was the only defect.

## Failures (expected → actual)

- `legal-letter` urgency "normal" → "high"
- `no-receipt` currency "USD" → null
- `hacked` intent "billing_error" → "other"
- `split-shipment` currency "USD" → null
- `chargeback` urgency "normal" → "high"
- `drop-off` urgency "normal" → "low"
- `slow-dispute` needs_human true → false
- `legal-refund` urgency "normal" → "high"
