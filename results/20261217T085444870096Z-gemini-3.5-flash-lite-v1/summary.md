# 20261217T085444870096Z-gemini-3.5-flash-lite-v1

VALID

| Model | Prompt | Passed | Rate | format_strict | Seconds | Tokens | API errors |
|---|---|---:|---:|---:|---:|---:|---:|
| gemini-3.5-flash-lite | v1 | 17/40 | 42.5% | 15.0% | 164.376 | 6738 | 0 |

intent 87.5% | order_id 95.0% | amount 100.0% | currency 97.5% | urgency 85.0% | needs_human 67.5%

Accepted a single Markdown fence for grading on 34 replies. Only raw JSON objects count toward format_strict.

## Failures (expected → actual)

- `legal-letter` urgency "normal" → "high"
- `polite-stop` needs_human false → true
- `angry-parcel` urgency "normal" → "high", needs_human false → true
- `twice` needs_human false → true
- `weekend` intent "other" → "shipping_status"
- `old-thread` needs_human false → true
- `no-receipt` needs_human false → true
- `wrong-price` needs_human false → true
- `postcode` intent "other" → "shipping_status"
- `currency-unknown` currency null → "EUR", needs_human false → true
- `late-gift` needs_human false → true
- `quiet-manager` order_id "FOB-40486" → null
- `chargeback` urgency "normal" → "high"
- `return-not-refund` order_id "FOB-95142" → null
- `store-credit` needs_human false → true
- `courier-locker` intent "other" → "shipping_status", urgency "normal" → "low"
- `shipping-zone` intent "other" → "shipping_status"
- `seam-photo` intent "other" → "return"
- `all-caps` urgency "normal" → "high", needs_human false → true
- `legal-refund` urgency "normal" → "high"
- `cutoff` needs_human false → true
- `guest-checkout` needs_human false → true
- `receipt-math` needs_human false → true
