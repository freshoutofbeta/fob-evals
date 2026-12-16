# What changed after v1?

Read the [Gemma seed report](../results/20261216T154820252396Z-gemma-4-26b-a4b-it-v1/summary.md)
and [Flash-Lite seed report](../results/20261216T154820252911Z-gemini-3.5-flash-lite-v1/summary.md).
A Markdown wrapper breaks the API contract even if the object inside is
correct. The reports also inspect that object to help diagnose the next
problem. Only the original response earns points.

| Observed seed failure | Change in v2 |
|---|---|
| Flash-Lite called `weekend` and `postcode` shipment lookups. | Reserve shipping status for actual shipments. |
| Flash-Lite lost the IDs in `quiet-manager` and `return-not-refund`. | Keep IDs across request types. |
| Flash-Lite supplied EUR in `currency-unknown`. | Decide currency independently of amount. |
| Gemma raised `angry-parcel` and lowered `postcode`. Flash-Lite raised `legal-letter` and `chargeback`. | State the default urgency and the evidence required to change it. |
| Gemma escalated `polite-stop`, `wrong-price` and `label`. Flash-Lite escalated `no-receipt`. | List the shop's handoff triggers and separate them from urgency. |
| Both wrapped `track-mug` and `fifty-quid` in backticks. | Specify the opening and closing characters and forbid Markdown. |

No prompt change for transport errors. The runner handles those. The cases
and shop rules are frozen for the comparison. No answers or case IDs go into
the model prompt.
