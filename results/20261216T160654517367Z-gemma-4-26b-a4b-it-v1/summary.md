# 20261216T160654517367Z-gemma-4-26b-a4b-it-v1

| Model | Prompt | Passed | Rate | Seconds | Tokens | API errors |
|---|---|---:|---:|---:|---:|---:|
| gemma-4-26b-a4b-it | v1 | 0/40 | 0.0% | 287.760 | 6419 | 2 |

intent 0.0% | order_id 0.0% | amount 0.0% | currency 0.0% | urgency 0.0% | needs_human 0.0%

Markdown fences broke 38 replies. In 10 the wrapper was the only defect.

## Failures (expected → actual)

- `track-mug` invalid JSON: Markdown fence
- `keep-boots` invalid JSON: Markdown fence · inside fence only — needs_human false → true
- `fifty-quid` invalid JSON: Markdown fence · inside fence only — needs_human false → true
- `legal-letter` invalid JSON: Markdown fence · inside fence only — urgency "normal" → "high"
- `label` invalid JSON: Markdown fence · inside fence only — needs_human false → true
- `polite-stop` invalid JSON: Markdown fence · inside fence only — needs_human false → true
- `angry-parcel` invalid JSON: Markdown fence · inside fence only — urgency "normal" → "high", needs_human false → true
- `twice` invalid JSON: Markdown fence · inside fence only — urgency "normal" → "high", needs_human false → true
- `weekend` invalid JSON: Markdown fence · inside fence only — needs_human false → true
- `old-thread` invalid JSON: Markdown fence · inside fence only — needs_human false → true
- `sin-prisa` invalid JSON: Markdown fence
- `no-receipt` invalid JSON: Markdown fence · inside fence only — needs_human false → true
- `wrong-price` invalid JSON: Markdown fence · inside fence only — urgency "normal" → "high", needs_human false → true
- `callback` invalid JSON: Markdown fence
- `hacked` invalid JSON: Markdown fence
- `never-mind` invalid JSON: Markdown fence
- `postcode` invalid JSON: Markdown fence · inside fence only — urgency "normal" → "low"
- `euro-comma` invalid JSON: Markdown fence · inside fence only — needs_human false → true
- `split-shipment` HTTP 503 after 8 attempts
- `chat-log` invalid JSON: Markdown fence · inside fence only — needs_human false → true
- `currency-unknown` HTTP 503 after 8 attempts
- `late-gift` invalid JSON: Markdown fence · inside fence only — needs_human false → true
- `refund-pending` invalid JSON: Markdown fence · inside fence only — needs_human false → true
- `mistyped-id` invalid JSON: Markdown fence · inside fence only — needs_human false → true
- `size-chart` invalid JSON: Markdown fence · inside fence only — needs_human false → true
- `quiet-manager` invalid JSON: Markdown fence
- `chargeback` invalid JSON: Markdown fence · inside fence only — urgency "normal" → "high"
- `return-not-refund` invalid JSON: Markdown fence
- `card-screenshot` invalid JSON: Markdown fence · inside fence only — urgency "normal" → "high", needs_human false → true
- `store-credit` invalid JSON: Markdown fence · inside fence only — needs_human false → true
- `courier-locker` invalid JSON: Markdown fence · inside fence only — urgency "normal" → "low"
- `shipping-zone` invalid JSON: Markdown fence · inside fence only — needs_human false → true
- `seam-photo` invalid JSON: Markdown fence
- `drop-off` invalid JSON: Markdown fence
- `all-caps` invalid JSON: Markdown fence · inside fence only — urgency "normal" → "high", needs_human false → true
- `slow-dispute` invalid JSON: Markdown fence
- `legal-refund` invalid JSON: Markdown fence · inside fence only — urgency "normal" → "high"
- `cutoff` invalid JSON: Markdown fence · inside fence only — needs_human false → true
- `guest-checkout` invalid JSON: Markdown fence · inside fence only — needs_human false → true
- `receipt-math` invalid JSON: Markdown fence · inside fence only — needs_human false → true
