# 20261216T160547116341Z-gemini-3.1-flash-lite-v1

VALID

| Model | Prompt | Passed | Rate | format_strict | Seconds | Tokens | API errors |
|---|---|---:|---:|---:|---:|---:|---:|
| gemini-3.1-flash-lite | v1 | 19/40 | 47.5% | 0.0% | 120.538 | 6774 | 0 |

intent 97.5% | order_id 100.0% | amount 100.0% | currency 97.5% | urgency 75.0% | needs_human 57.5%

Accepted a single Markdown fence for grading on 40 replies. Only raw JSON objects count toward format_strict.

## Failures (expected → actual)

- `legal-letter` urgency "normal" → "high"
- `polite-stop` needs_human false → true
- `angry-parcel` urgency "normal" → "high", needs_human false → true
- `twice` urgency "normal" → "high", needs_human false → true
- `no-receipt` needs_human false → true
- `wrong-price` needs_human false → true
- `postcode` urgency "normal" → "low", needs_human false → true
- `currency-unknown` currency null → "USD", urgency "normal" → "high", needs_human false → true
- `late-gift` needs_human false → true
- `mistyped-id` urgency "normal" → "high"
- `size-chart` needs_human false → true
- `chargeback` urgency "normal" → "high"
- `return-not-refund` needs_human false → true
- `card-screenshot` needs_human false → true
- `courier-locker` urgency "normal" → "low", needs_human false → true
- `shipping-zone` intent "other" → "shipping_status", needs_human false → true
- `all-caps` urgency "normal" → "high", needs_human false → true
- `legal-refund` urgency "normal" → "high"
- `cutoff` needs_human false → true
- `guest-checkout` needs_human false → true
- `receipt-math` needs_human false → true
