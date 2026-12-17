# 20261217T090027318728Z-gemini-3.1-flash-lite-v2

VALID

| Model | Prompt | Passed | Rate | format_strict | Seconds | Tokens | API errors |
|---|---|---:|---:|---:|---:|---:|---:|
| gemini-3.1-flash-lite | v2 | 34/40 | 85.0% | 100.0% | 149.743 | 13168 | 0 |

intent 97.5% | order_id 100.0% | amount 100.0% | currency 97.5% | urgency 92.5% | needs_human 97.5%

Accepted a single Markdown fence for grading on 0 replies. Only raw JSON objects count toward format_strict.

## Failures (expected → actual)

- `legal-letter` urgency "normal" → "high"
- `no-receipt` currency "USD" → null
- `hacked` intent "billing_error" → "other"
- `chargeback` urgency "normal" → "high"
- `slow-dispute` needs_human true → false
- `legal-refund` urgency "normal" → "high"
