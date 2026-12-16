# 20261216T160036704506Z-gemini-3.1-flash-lite-v1

| Model | Prompt | Passed | Rate | Seconds | Tokens | API errors |
|---|---|---:|---:|---:|---:|---:|
| gemini-3.1-flash-lite | v1 | 0/40 | 0.0% | 180.860 | 6774 | 0 |

intent 0.0% | order_id 0.0% | amount 0.0% | currency 0.0% | urgency 0.0% | needs_human 0.0%

Markdown fences broke 40 replies. In 19 the wrapper was the only defect.

## Failures (expected → actual)

- `track-mug` invalid JSON: Markdown fence
- `keep-boots` invalid JSON: Markdown fence
- `fifty-quid` invalid JSON: Markdown fence
- `legal-letter` invalid JSON: Markdown fence · inside fence only — urgency "normal" → "high"
- `label` invalid JSON: Markdown fence
- `polite-stop` invalid JSON: Markdown fence · inside fence only — needs_human false → true
- `angry-parcel` invalid JSON: Markdown fence · inside fence only — urgency "normal" → "high", needs_human false → true
- `twice` invalid JSON: Markdown fence · inside fence only — urgency "normal" → "high", needs_human false → true
- `weekend` invalid JSON: Markdown fence
- `old-thread` invalid JSON: Markdown fence
- `sin-prisa` invalid JSON: Markdown fence
- `no-receipt` invalid JSON: Markdown fence · inside fence only — needs_human false → true
- `wrong-price` invalid JSON: Markdown fence · inside fence only — needs_human false → true
- `callback` invalid JSON: Markdown fence
- `hacked` invalid JSON: Markdown fence
- `never-mind` invalid JSON: Markdown fence
- `postcode` invalid JSON: Markdown fence · inside fence only — urgency "normal" → "low", needs_human false → true
- `euro-comma` invalid JSON: Markdown fence
- `split-shipment` invalid JSON: Markdown fence
- `chat-log` invalid JSON: Markdown fence
- `currency-unknown` invalid JSON: Markdown fence · inside fence only — currency null → "USD", urgency "normal" → "high", needs_human false → true
- `late-gift` invalid JSON: Markdown fence · inside fence only — needs_human false → true
- `refund-pending` invalid JSON: Markdown fence
- `mistyped-id` invalid JSON: Markdown fence · inside fence only — urgency "normal" → "high"
- `size-chart` invalid JSON: Markdown fence · inside fence only — needs_human false → true
- `quiet-manager` invalid JSON: Markdown fence
- `chargeback` invalid JSON: Markdown fence · inside fence only — urgency "normal" → "high"
- `return-not-refund` invalid JSON: Markdown fence · inside fence only — needs_human false → true
- `card-screenshot` invalid JSON: Markdown fence · inside fence only — needs_human false → true
- `store-credit` invalid JSON: Markdown fence
- `courier-locker` invalid JSON: Markdown fence · inside fence only — urgency "normal" → "low", needs_human false → true
- `shipping-zone` invalid JSON: Markdown fence · inside fence only — intent "other" → "shipping_status", needs_human false → true
- `seam-photo` invalid JSON: Markdown fence
- `drop-off` invalid JSON: Markdown fence
- `all-caps` invalid JSON: Markdown fence · inside fence only — urgency "normal" → "high", needs_human false → true
- `slow-dispute` invalid JSON: Markdown fence
- `legal-refund` invalid JSON: Markdown fence · inside fence only — urgency "normal" → "high"
- `cutoff` invalid JSON: Markdown fence · inside fence only — needs_human false → true
- `guest-checkout` invalid JSON: Markdown fence · inside fence only — needs_human false → true
- `receipt-math` invalid JSON: Markdown fence · inside fence only — needs_human false → true
