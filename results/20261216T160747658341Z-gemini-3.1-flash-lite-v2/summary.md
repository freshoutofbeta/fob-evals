# 20261216T160747658341Z-gemini-3.1-flash-lite-v2

| Model | Prompt | Passed | Rate | Seconds | Tokens | API errors |
|---|---|---:|---:|---:|---:|---:|
| gemini-3.1-flash-lite | v2 | 34/40 | 85.0% | 125.585 | 13168 | 0 |

intent 97.5% | order_id 100.0% | amount 100.0% | currency 97.5% | urgency 92.5% | needs_human 97.5%

Markdown fences broke 0 replies. In 0 the wrapper was the only defect.

## Failures (expected → actual)

- `legal-letter` urgency "normal" → "high"
- `no-receipt` currency "USD" → null
- `hacked` intent "billing_error" → "other"
- `chargeback` urgency "normal" → "high"
- `slow-dispute` needs_human true → false
- `legal-refund` urgency "normal" → "high"
