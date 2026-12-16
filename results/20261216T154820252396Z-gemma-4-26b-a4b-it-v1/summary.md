# 20261216T154820252396Z-gemma-4-26b-a4b-it-v1

| Model | Prompt | Passed | Rate | Seconds | Tokens | API errors |
|---|---|---:|---:|---:|---:|---:|
| gemma-4-26b-a4b-it | v1 | 0/28 | 0.0% | 45.456 | 3503 | 7 |

intent 0.0% | order_id 0.0% | amount 0.0% | currency 0.0% | urgency 0.0% | needs_human 0.0%

## Failures (expected → actual)

- `track-mug` invalid JSON: Markdown fence
- `keep-boots` invalid JSON: Markdown fence · inside fence only — needs_human False → True
- `fifty-quid` invalid JSON: Markdown fence · inside fence only — urgency 'normal' → 'high', needs_human False → True
- `legal-letter` HTTP 503 after 5 attempts
- `label` invalid JSON: Markdown fence · inside fence only — needs_human False → True
- `polite-stop` invalid JSON: Markdown fence · inside fence only — needs_human False → True
- `angry-parcel` invalid JSON: Markdown fence · inside fence only — urgency 'normal' → 'high', needs_human False → True
- `twice` invalid JSON: Markdown fence · inside fence only — urgency 'normal' → 'high', needs_human False → True
- `weekend` invalid JSON: Markdown fence · inside fence only — needs_human False → True
- `old-thread` invalid JSON: Markdown fence · inside fence only — needs_human False → True
- `sin-prisa` invalid JSON: Markdown fence · inside fence only — needs_human False → True
- `no-receipt` invalid JSON: Markdown fence · inside fence only — needs_human False → True
- `wrong-price` invalid JSON: Markdown fence · inside fence only — urgency 'normal' → 'high', needs_human False → True
- `callback` invalid JSON: Markdown fence
- `hacked` invalid JSON: Markdown fence
- `never-mind` invalid JSON: Markdown fence
- `postcode` invalid JSON: Markdown fence · inside fence only — urgency 'normal' → 'low'
- `euro-comma` invalid JSON: Markdown fence · inside fence only — needs_human False → True
- `split-shipment` invalid JSON: Markdown fence · inside fence only — needs_human False → True
- `chat-log` invalid JSON: Markdown fence · inside fence only — needs_human False → True
- `currency-unknown` HTTP 429 after 5 attempts
- `late-gift` HTTP 429 after 5 attempts
- `refund-pending` HTTP 429 after 5 attempts
- `mistyped-id` invalid JSON: Markdown fence · inside fence only — needs_human False → True
- `size-chart` invalid JSON: Markdown fence · inside fence only — needs_human False → True
- `quiet-manager` HTTP 429 after 5 attempts
- `chargeback` HTTP 429 after 5 attempts
- `return-not-refund` HTTP 429 after 5 attempts
