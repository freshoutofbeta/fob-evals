# 20261216T155405276193Z-gemini-3.5-flash-lite-v2

INVALID — API errors. Excluded from comparisons.

| Model | Prompt | Passed | Rate | format_strict | Seconds | Tokens | API errors |
|---|---|---:|---:|---:|---:|---:|---:|
| gemini-3.5-flash-lite | v2 | 34/40 | 85.0% | 97.5% | 180.993 | 13083 | 1 |

intent 95.0% | order_id 97.5% | amount 97.5% | currency 97.5% | urgency 90.0% | needs_human 95.0%

Accepted a single Markdown fence for grading on 0 replies. Only raw JSON objects count toward format_strict.

## Failures (expected → actual)

- `legal-letter` urgency "normal" → "high"
- `no-receipt` TimeoutError after 8 attempts
- `hacked` intent "billing_error" → "other"
- `chargeback` urgency "normal" → "high"
- `slow-dispute` needs_human true → false
- `legal-refund` urgency "normal" → "high"
