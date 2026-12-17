# 20261216T154820252396Z-gemma-4-26b-a4b-it-v1

INVALID — API errors. Excluded from comparisons.

| Model | Prompt | Passed | Rate | format_strict | Seconds | Tokens | API errors |
|---|---|---:|---:|---:|---:|---:|---:|
| gemma-4-26b-a4b-it | v1 | 4/28 | 14.3% | 0.0% | 45.456 | 3503 | 7 |

intent 75.0% | order_id 75.0% | amount 75.0% | currency 75.0% | urgency 57.1% | needs_human 17.9%

Accepted a single Markdown fence for grading on 21 replies. Only raw JSON objects count toward format_strict.

## Failures (expected → actual)

- `keep-boots` needs_human false → true
- `fifty-quid` urgency "normal" → "high", needs_human false → true
- `legal-letter` HTTP 503 after 5 attempts
- `label` needs_human false → true
- `polite-stop` needs_human false → true
- `angry-parcel` urgency "normal" → "high", needs_human false → true
- `twice` urgency "normal" → "high", needs_human false → true
- `weekend` needs_human false → true
- `old-thread` needs_human false → true
- `sin-prisa` needs_human false → true
- `no-receipt` needs_human false → true
- `wrong-price` urgency "normal" → "high", needs_human false → true
- `postcode` urgency "normal" → "low"
- `euro-comma` needs_human false → true
- `split-shipment` needs_human false → true
- `chat-log` needs_human false → true
- `currency-unknown` HTTP 429 after 5 attempts
- `late-gift` HTTP 429 after 5 attempts
- `refund-pending` HTTP 429 after 5 attempts
- `mistyped-id` needs_human false → true
- `size-chart` needs_human false → true
- `quiet-manager` HTTP 429 after 5 attempts
- `chargeback` HTTP 429 after 5 attempts
- `return-not-refund` HTTP 429 after 5 attempts
