# 20261216T154820252911Z-gemini-3.5-flash-lite-v1

INVALID — API errors. Excluded from comparisons.

| Model | Prompt | Passed | Rate | format_strict | Seconds | Tokens | API errors |
|---|---|---:|---:|---:|---:|---:|---:|
| gemini-3.5-flash-lite | v1 | 13/28 | 46.4% | 17.9% | 43.928 | 4342 | 2 |

intent 85.7% | order_id 85.7% | amount 92.9% | currency 89.3% | urgency 82.1% | needs_human 67.9%

Accepted a single Markdown fence for grading on 21 replies. Only raw JSON objects count toward format_strict.

## Failures (expected → actual)

- `legal-letter` urgency "normal" → "high"
- `polite-stop` needs_human false → true
- `angry-parcel` urgency "normal" → "high", needs_human false → true
- `twice` needs_human false → true
- `weekend` intent "other" → "shipping_status"
- `no-receipt` needs_human false → true
- `wrong-price` needs_human false → true
- `callback` HTTP 429 after 5 attempts
- `never-mind` HTTP 429 after 5 attempts
- `postcode` intent "other" → "shipping_status"
- `currency-unknown` currency null → "EUR", needs_human false → true
- `late-gift` needs_human false → true
- `quiet-manager` order_id "FOB-40486" → null
- `chargeback` urgency "normal" → "high"
- `return-not-refund` order_id "FOB-95142" → null
