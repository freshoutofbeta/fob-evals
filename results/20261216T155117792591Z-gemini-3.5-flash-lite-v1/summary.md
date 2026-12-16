# 20261216T155117792591Z-gemini-3.5-flash-lite-v1

| Model | Prompt | Passed | Rate | Seconds | Tokens | API errors |
|---|---|---:|---:|---:|---:|---:|
| gemini-3.5-flash-lite | v1 | 0/40 | 0.0% | 167.479 | 6588 | 1 |

intent 2.5% | order_id 5.0% | amount 5.0% | currency 5.0% | urgency 5.0% | needs_human 2.5%

Markdown fences broke 37 replies. In 17 the wrapper was the only defect.

## Failures (expected → actual)

- `track-mug` invalid JSON: Markdown fence
- `keep-boots` invalid JSON: Markdown fence
- `fifty-quid` TimeoutError after 8 attempts
- `legal-letter` invalid JSON: Markdown fence · inside fence only — urgency "normal" → "high"
- `label` invalid JSON: Markdown fence
- `polite-stop` invalid JSON: Markdown fence · inside fence only — needs_human false → true
- `angry-parcel` invalid JSON: Markdown fence · inside fence only — urgency "normal" → "high", needs_human false → true
- `twice` invalid JSON: Markdown fence · inside fence only — needs_human false → true
- `weekend` invalid JSON: Markdown fence · inside fence only — intent "other" → "shipping_status"
- `old-thread` invalid JSON: Markdown fence · inside fence only — needs_human false → true
- `sin-prisa` invalid JSON: Markdown fence
- `no-receipt` invalid JSON: Markdown fence
- `wrong-price` invalid JSON: Markdown fence · inside fence only — needs_human false → true
- `callback` invalid JSON: Markdown fence
- `hacked` invalid JSON: Markdown fence
- `never-mind` invalid JSON: Markdown fence
- `postcode` invalid JSON: Markdown fence · inside fence only — intent "other" → "shipping_status"
- `euro-comma` invalid JSON: Markdown fence
- `split-shipment` invalid JSON: Markdown fence
- `chat-log` invalid JSON: Markdown fence
- `currency-unknown` invalid JSON: Markdown fence · inside fence only — currency null → "EUR", needs_human false → true
- `late-gift` invalid JSON: Markdown fence · inside fence only — needs_human false → true
- `refund-pending` invalid JSON: Markdown fence
- `mistyped-id` invalid JSON: Markdown fence
- `size-chart` invalid JSON: Markdown fence
- `quiet-manager` invalid JSON: Markdown fence · inside fence only — order_id "FOB-40486" → null
- `chargeback` invalid JSON: Markdown fence · inside fence only — urgency "normal" → "high"
- `return-not-refund` invalid JSON: Markdown fence · inside fence only — order_id "FOB-95142" → null, needs_human false → true
- `card-screenshot` invalid JSON: Markdown fence · inside fence only — needs_human false → true
- `store-credit` invalid JSON: Markdown fence
- `courier-locker` invalid JSON: Markdown fence · inside fence only — intent "other" → "shipping_status", urgency "normal" → "low"
- `shipping-zone` intent "other" → "shipping_status"
- `seam-photo` invalid JSON: Markdown fence · inside fence only — intent "other" → "return", order_id "FOB-16009" → null
- `drop-off` invalid JSON: Markdown fence
- `all-caps` invalid JSON: Markdown fence · inside fence only — urgency "normal" → "high", needs_human false → true
- `slow-dispute` invalid JSON: Markdown fence
- `legal-refund` invalid JSON: Markdown fence · inside fence only — urgency "normal" → "high"
- `cutoff` invalid JSON: Markdown fence · inside fence only — needs_human false → true
- `guest-checkout` needs_human false → true
- `receipt-math` invalid JSON: Markdown fence · inside fence only — needs_human false → true
