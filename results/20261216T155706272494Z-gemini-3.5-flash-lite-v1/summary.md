# 20261216T155706272494Z-gemini-3.5-flash-lite-v1

| Model | Prompt | Passed | Rate | Seconds | Tokens | API errors |
|---|---|---:|---:|---:|---:|---:|
| gemini-3.5-flash-lite | v1 | 4/40 | 10.0% | 210.643 | 6721 | 0 |

intent 17.5% | order_id 17.5% | amount 17.5% | currency 17.5% | urgency 17.5% | needs_human 10.0%

Markdown fences broke 33 replies. In 15 the wrapper was the only defect.

## Failures (expected → actual)

- `track-mug` invalid JSON: Markdown fence
- `keep-boots` invalid JSON: Markdown fence
- `legal-letter` invalid JSON: Markdown fence · inside fence only — urgency "normal" → "high"
- `label` invalid JSON: Markdown fence
- `polite-stop` invalid JSON: Markdown fence · inside fence only — needs_human false → true
- `angry-parcel` invalid JSON: Markdown fence · inside fence only — urgency "normal" → "high", needs_human false → true
- `twice` needs_human false → true
- `weekend` invalid JSON: Markdown fence · inside fence only — intent "other" → "shipping_status"
- `old-thread` invalid JSON: Markdown fence · inside fence only — needs_human false → true
- `sin-prisa` invalid JSON: Markdown fence
- `no-receipt` invalid JSON: Markdown fence · inside fence only — needs_human false → true
- `wrong-price` invalid JSON: Markdown fence
- `callback` invalid JSON: Markdown fence
- `hacked` invalid JSON: Markdown fence
- `never-mind` invalid JSON: Markdown fence
- `postcode` invalid JSON: Markdown fence · inside fence only — intent "other" → "shipping_status"
- `split-shipment` invalid JSON: Markdown fence
- `currency-unknown` invalid JSON: Markdown fence · inside fence only — currency null → "EUR", needs_human false → true
- `late-gift` needs_human false → true
- `refund-pending` invalid JSON: Markdown fence
- `size-chart` invalid JSON: Markdown fence
- `quiet-manager` invalid JSON: Markdown fence · inside fence only — order_id "FOB-40486" → null
- `chargeback` invalid JSON: Markdown fence · inside fence only — urgency "normal" → "high"
- `return-not-refund` invalid JSON: Markdown fence · inside fence only — order_id "FOB-95142" → null
- `card-screenshot` invalid JSON: Markdown fence · inside fence only — needs_human false → true
- `store-credit` invalid JSON: Markdown fence
- `courier-locker` invalid JSON: Markdown fence · inside fence only — intent "other" → "shipping_status", urgency "normal" → "low"
- `shipping-zone` invalid JSON: Markdown fence
- `seam-photo` invalid JSON: Markdown fence · inside fence only — intent "other" → "return", order_id "FOB-16009" → null
- `drop-off` invalid JSON: Markdown fence
- `all-caps` invalid JSON: Markdown fence · inside fence only — urgency "normal" → "high", needs_human false → true
- `slow-dispute` invalid JSON: Markdown fence
- `legal-refund` invalid JSON: Markdown fence · inside fence only — urgency "normal" → "high"
- `cutoff` invalid JSON: Markdown fence · inside fence only — needs_human false → true
- `guest-checkout` invalid JSON: Markdown fence · inside fence only — needs_human false → true
- `receipt-math` needs_human false → true
