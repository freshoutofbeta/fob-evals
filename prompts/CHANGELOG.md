# How v1 failures shaped v2

The shop's [routing policy](../cases/POLICY.md) supplies the labels. The
original [Gemma](../results/20261216T154820252396Z-gemma-4-26b-a4b-it-v1/summary.md)
and [Flash-Lite](../results/20261216T154820252911Z-gemini-3.5-flash-lite-v1/summary.md)
seed runs exposed individual mistakes that inspired the regression cases
and the original v2. Both seed runs had missing replies. Use the recorded
field errors for provenance only.

## Check against fresh baselines

We kept [v2](v2.txt) unchanged. The same policy decisions failed again
after the grader began accepting a single JSON code block. These examples
come from the first valid v1 run on each model. Follow the links to the
case IDs and expected-to-actual differences.

| Fresh v1 evidence | Instruction already in v2 |
|---|---|
| [3.5](../results/20261217T080733795990Z-gemini-3.5-flash-lite-v1/summary.md) routed `weekend` and `postcode` as `shipping_status`. [3.1](../results/20261217T080735046267Z-gemini-3.1-flash-lite-v1/summary.md) did that on `shipping-zone`. | Reserve tracking for an actual shipment. General delivery questions go to `other`. |
| [3.5](../results/20261217T080733795990Z-gemini-3.5-flash-lite-v1/summary.md) returned null for the ID on `quiet-manager` and `return-not-refund`. | Keep the relevant ID for general questions and returns. |
| In `currency-unknown` the customer supplied an amount without a currency. [3.5](../results/20261217T080733795990Z-gemini-3.5-flash-lite-v1/summary.md) supplied EUR and [3.1](../results/20261217T080735046267Z-gemini-3.1-flash-lite-v1/summary.md) supplied USD. | Leave the currency null unless the message specifies it. |
| [3.1](../results/20261217T080735046267Z-gemini-3.1-flash-lite-v1/summary.md) raised `angry-parcel`, `legal-letter` and `chargeback` to high and lowered `postcode` to low. | Default to normal. Look for an actual deadline, immediate risk or explicit flexibility. |
| [3.5](../results/20261217T080733795990Z-gemini-3.5-flash-lite-v1/summary.md) sent `polite-stop`, `twice` and `no-receipt` to a human. | List the shop's handoff triggers. Urgency, a routine billing mistake or a missing ID alone doesn't require a person. |

## Separate format check

On [3.5](../results/20261217T080733795990Z-gemini-3.5-flash-lite-v1/verdicts.jsonl),
`fifty-quid` passed inside a fence while `return-not-refund` failed in
raw JSON. We retained the original request for plain JSON for consumers
that need it. Only `format_strict` measures wrapper compliance. No case IDs
or labels are sent with the prompt. The experiment changes several
instructions together, so it cannot tell us the effect of any single line.
