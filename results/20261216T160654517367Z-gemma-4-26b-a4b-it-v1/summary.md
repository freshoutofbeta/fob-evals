# 20261216T160654517367Z-gemma-4-26b-a4b-it-v1

INVALID — API errors. Excluded from comparisons.

| Model | Prompt | Passed | Rate | format_strict | Seconds | Tokens | API errors |
|---|---|---:|---:|---:|---:|---:|---:|
| gemma-4-26b-a4b-it | v1 | 10/40 | 25.0% | 0.0% | 287.760 | 6419 | 2 |

intent 95.0% | order_id 95.0% | amount 95.0% | currency 95.0% | urgency 70.0% | needs_human 37.5%

Accepted a single Markdown fence for grading on 38 replies. Only raw JSON objects count toward format_strict.

## Failures (expected → actual)

- `keep-boots` needs_human false → true
- `fifty-quid` needs_human false → true
- `legal-letter` urgency "normal" → "high"
- `label` needs_human false → true
- `polite-stop` needs_human false → true
- `angry-parcel` urgency "normal" → "high", needs_human false → true
- `twice` urgency "normal" → "high", needs_human false → true
- `weekend` needs_human false → true
- `old-thread` needs_human false → true
- `no-receipt` needs_human false → true
- `wrong-price` urgency "normal" → "high", needs_human false → true
- `postcode` urgency "normal" → "low"
- `euro-comma` needs_human false → true
- `split-shipment` HTTP 503 after 8 attempts
- `chat-log` needs_human false → true
- `currency-unknown` HTTP 503 after 8 attempts
- `late-gift` needs_human false → true
- `refund-pending` needs_human false → true
- `mistyped-id` needs_human false → true
- `size-chart` needs_human false → true
- `chargeback` urgency "normal" → "high"
- `card-screenshot` urgency "normal" → "high", needs_human false → true
- `store-credit` needs_human false → true
- `courier-locker` urgency "normal" → "low"
- `shipping-zone` needs_human false → true
- `all-caps` urgency "normal" → "high", needs_human false → true
- `legal-refund` urgency "normal" → "high"
- `cutoff` needs_human false → true
- `guest-checkout` needs_human false → true
- `receipt-math` needs_human false → true
