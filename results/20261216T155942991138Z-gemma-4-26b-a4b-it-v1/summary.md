# 20261216T155942991138Z-gemma-4-26b-a4b-it-v1

INVALID — API errors. Excluded from comparisons.

| Model | Prompt | Passed | Rate | format_strict | Seconds | Tokens | API errors |
|---|---|---:|---:|---:|---:|---:|---:|
| gemma-4-26b-a4b-it | v1 | 8/40 | 20.0% | 0.0% | 190.421 | 6143 | 4 |

intent 90.0% | order_id 90.0% | amount 90.0% | currency 90.0% | urgency 65.0% | needs_human 30.0%

Accepted a single Markdown fence for grading on 36 replies. Only raw JSON objects count toward format_strict.

## Failures (expected → actual)

- `track-mug` HTTP 429 after 8 attempts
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
- `split-shipment` needs_human false → true
- `chat-log` needs_human false → true
- `currency-unknown` urgency "normal" → "high", needs_human false → true
- `late-gift` needs_human false → true
- `refund-pending` needs_human false → true
- `mistyped-id` needs_human false → true
- `size-chart` HTTP 503 after 8 attempts
- `quiet-manager` HTTP 503 after 8 attempts
- `chargeback` urgency "normal" → "high"
- `card-screenshot` urgency "normal" → "high", needs_human false → true
- `store-credit` needs_human false → true
- `courier-locker` HTTP 503 after 8 attempts
- `shipping-zone` needs_human false → true
- `all-caps` urgency "normal" → "high", needs_human false → true
- `legal-refund` urgency "normal" → "high"
- `cutoff` needs_human false → true
- `guest-checkout` needs_human false → true
- `receipt-math` needs_human false → true
