# 20261216T155117792591Z-gemini-3.5-flash-lite-v1

INVALID — API errors. Excluded from comparisons.

| Model | Prompt | Passed | Rate | format_strict | Seconds | Tokens | API errors |
|---|---|---:|---:|---:|---:|---:|---:|
| gemini-3.5-flash-lite | v1 | 17/40 | 42.5% | 5.0% | 167.479 | 6588 | 1 |

intent 85.0% | order_id 90.0% | amount 97.5% | currency 95.0% | urgency 82.5% | needs_human 65.0%

Accepted a single Markdown fence for grading on 37 replies. Only raw JSON objects count toward format_strict.

## Failures (expected → actual)

- `fifty-quid` TimeoutError after 8 attempts
- `legal-letter` urgency "normal" → "high"
- `polite-stop` needs_human false → true
- `angry-parcel` urgency "normal" → "high", needs_human false → true
- `twice` needs_human false → true
- `weekend` intent "other" → "shipping_status"
- `old-thread` needs_human false → true
- `wrong-price` needs_human false → true
- `postcode` intent "other" → "shipping_status"
- `currency-unknown` currency null → "EUR", needs_human false → true
- `late-gift` needs_human false → true
- `quiet-manager` order_id "FOB-40486" → null
- `chargeback` urgency "normal" → "high"
- `return-not-refund` order_id "FOB-95142" → null, needs_human false → true
- `card-screenshot` needs_human false → true
- `courier-locker` intent "other" → "shipping_status", urgency "normal" → "low"
- `shipping-zone` intent "other" → "shipping_status"
- `seam-photo` intent "other" → "return", order_id "FOB-16009" → null
- `all-caps` urgency "normal" → "high", needs_human false → true
- `legal-refund` urgency "normal" → "high"
- `cutoff` needs_human false → true
- `guest-checkout` needs_human false → true
- `receipt-math` needs_human false → true
