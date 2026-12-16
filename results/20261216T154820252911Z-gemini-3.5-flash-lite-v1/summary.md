# 20261216T154820252911Z-gemini-3.5-flash-lite-v1

| Model | Prompt | Passed | Rate | Seconds | Tokens | API errors |
|---|---|---:|---:|---:|---:|---:|
| gemini-3.5-flash-lite | v1 | 3/28 | 10.7% | 43.928 | 4342 | 2 |

intent 17.9% | order_id 17.9% | amount 17.9% | currency 17.9% | urgency 14.3% | needs_human 14.3%

Markdown fences broke 21 replies. In 10 the wrapper was the only defect.

## Failures (expected → actual)

- `track-mug` invalid JSON: Markdown fence
- `fifty-quid` invalid JSON: Markdown fence
- `legal-letter` invalid JSON: Markdown fence · inside fence only — urgency "normal" → "high"
- `label` invalid JSON: Markdown fence
- `polite-stop` invalid JSON: Markdown fence · inside fence only — needs_human false → true
- `angry-parcel` invalid JSON: Markdown fence · inside fence only — urgency "normal" → "high", needs_human false → true
- `twice` invalid JSON: Markdown fence · inside fence only — needs_human false → true
- `weekend` invalid JSON: Markdown fence · inside fence only — intent "other" → "shipping_status"
- `old-thread` invalid JSON: Markdown fence
- `sin-prisa` invalid JSON: Markdown fence
- `no-receipt` needs_human false → true
- `wrong-price` invalid JSON: Markdown fence · inside fence only — needs_human false → true
- `callback` HTTP 429 after 5 attempts
- `hacked` invalid JSON: Markdown fence
- `never-mind` HTTP 429 after 5 attempts
- `postcode` invalid JSON: Markdown fence · inside fence only — intent "other" → "shipping_status"
- `euro-comma` invalid JSON: Markdown fence
- `split-shipment` invalid JSON: Markdown fence
- `chat-log` invalid JSON: Markdown fence
- `currency-unknown` invalid JSON: Markdown fence · inside fence only — currency null → "EUR", needs_human false → true
- `late-gift` invalid JSON: Markdown fence · inside fence only — needs_human false → true
- `refund-pending` invalid JSON: Markdown fence
- `quiet-manager` invalid JSON: Markdown fence · inside fence only — order_id "FOB-40486" → null
- `chargeback` urgency "normal" → "high"
- `return-not-refund` invalid JSON: Markdown fence · inside fence only — order_id "FOB-95142" → null
