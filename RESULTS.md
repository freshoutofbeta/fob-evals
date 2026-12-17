# What changed when we gave the model the shop rules?

**On these tickets, the prompt mattered far more than the model.**
V2 lifted the mean pass rate by **37.50 percentage points** on
Gemini 3.1 Flash-Lite and **36.67 points** on Gemini 3.5 Flash-Lite.
Changing models moved the mean by 3.33 points on v1 and
4.17 points on v2. Both gaps fell short of the 10-point target.

## Pass rate and raw JSON compliance

| Model | Prompt | Mean pass rate | format_strict | Pass range | Spread | Within 5 pp |
|---|---|---:|---:|---:|---:|---|
| gemini-3.1-flash-lite | v1 | 47.50% | 0.00% | 47.5%–47.5% | 0.0 pp | PASS |
| gemini-3.1-flash-lite | v2 | 85.00% | 100.00% | 85.0%–85.0% | 0.0 pp | PASS |
| gemini-3.5-flash-lite | v1 | 44.17% | 13.33% | 42.5%–45.0% | 2.5 pp | PASS |
| gemini-3.5-flash-lite | v2 | 80.83% | 100.00% | 80.0%–82.5% | 2.5 pp | PASS |

The [matrix](results/matrix.json) contains **12 valid runs** covering
480 ticket responses. The fresh matrix had **0 invalid runs**.
An API error after retries invalidates the entire run, including for CI.
A successful retry counts as a reply. The [history](results/history.csv)
also labels 10 older completed runs invalid. The 6
[interrupted captures](results/arena/interrupted/summary.json) have no scores.
All earlier recordings stay outside these means.

Each case needs the correct shape and every field right under the
[shop policy](cases/POLICY.md). One Markdown JSON block is accepted.
Prose and multiple objects fail. **format_strict** measures how often the
reply already parses as a bare JSON object, regardless of field values.
It never affects the pass rate. In the [first 3.1 baseline](results/20261217T080735046267Z-gemini-3.1-flash-lite-v1/summary.md),
40 replies were fenced and 19 passed. On [3.5](results/20261217T080733795990Z-gemini-3.5-flash-lite-v1/summary.md),
`return-not-refund` failed in raw JSON because the order ID disappeared and
the model requested a human. [Every new v1 miss](tests/test_recordings.py)
contained a field difference.

Means weight repeats equally. Spread is the highest pass rate minus the
lowest in percentage points (pp). Every configuration met the 5 pp spread target.
See the [calculated gains, gaps and timing](results/comparison/summary.json).

## Which decisions changed?

| Model | Prompt | intent | order_id | amount | currency | urgency | needs_human |
|---|---|---:|---:|---:|---:|---:|---:|
| gemini-3.1-flash-lite | v1 | 97.50% | 100.00% | 100.00% | 97.50% | 75.00% | 57.50% |
| gemini-3.1-flash-lite | v2 | 97.50% | 100.00% | 100.00% | 97.50% | 92.50% | 97.50% |
| gemini-3.5-flash-lite | v1 | 89.17% | 95.00% | 100.00% | 97.50% | 85.00% | 66.67% |
| gemini-3.5-flash-lite | v2 | 97.50% | 100.00% | 99.17% | 95.00% | 91.67% | 97.50% |

Human handoff was the largest source of baseline mistakes on both models.
Across repeats, [missed or unnecessary handoffs](results/comparison/summary.json)
fell from 51 to 3 on 3.1 and from 40 to 3 on 3.5. On 3.5, currency errors
rose from 3 to 6. A higher overall score can hide a worse individual field.

Each field uses all tickets as its denominator. A correct value still earns
field credit when a different value loses the case. An unreadable reply
earns no field credit.

* **An invented currency.** On `currency-unknown`, the customer reported an
  extra debit of 23.50 without a currency. The first [3.1 baseline](results/20261217T080735046267Z-gemini-3.1-flash-lite-v1/summary.md)
  guessed USD. The first [3.5 baseline](results/20261217T080733795990Z-gemini-3.5-flash-lite-v1/summary.md) guessed EUR.
  [3.1 v2](results/20261217T090027318728Z-gemini-3.1-flash-lite-v2/summary.md) and [3.5 v2](results/20261217T090026068393Z-gemini-3.5-flash-lite-v2/summary.md) both kept the amount and left the
  currency null.
* **A missing ID.** In `quiet-manager`, the customer wanted a supervisor
  about the packaging on FOB-40486. [3.5 v1](results/20261217T080733795990Z-gemini-3.5-flash-lite-v1/summary.md) returned null for the ID.
  [V2](results/20261217T090026068393Z-gemini-3.5-flash-lite-v2/summary.md) kept it. Read the [prompt change log](prompts/CHANGELOG.md)
  for the cases behind each instruction.
* **A new routing error.** On `slow-dispute`, a bank was already
  investigating a double charge. [3.1 v1](results/20261217T080735046267Z-gemini-3.1-flash-lite-v1/summary.md) correctly set
  `needs_human` to true. [V2](results/20261217T090027318728Z-gemini-3.1-flash-lite-v2/summary.md) changed it to false. The customer
  could wait, but the bank dispute still required a person.
* **Same score, different risk.** The [second](results/20261217T163824280343Z-gemini-3.5-flash-lite-v2/summary.md)
  and [third](results/20261217T164512251109Z-gemini-3.5-flash-lite-v2/summary.md)
  3.5 v2 runs both scored 80.0%. The third got the urgency of `chargeback`
  right but doubled the amount on `twice`. The customer disputed one
  excess charge of USD 18.25. The model returned 36.50.

### Regressions by repeat

| Model | Repeat | Newly passing | Newly failing |
|---|---:|---:|---|
| gemini-3.1-flash-lite | 1 | 17 | `hacked`, `slow-dispute` |
| gemini-3.1-flash-lite | 2 | 17 | `hacked`, `slow-dispute` |
| gemini-3.1-flash-lite | 3 | 17 | `hacked`, `slow-dispute` |
| gemini-3.5-flash-lite | 1 | 19 | `drop-off`, `hacked`, `slow-dispute`, `split-shipment` |
| gemini-3.5-flash-lite | 2 | 19 | `drop-off`, `hacked`, `no-receipt`, `slow-dispute`, `split-shipment` |
| gemini-3.5-flash-lite | 3 | 19 | `drop-off`, `hacked`, `slow-dispute`, `split-shipment` |

Each row pairs the same model and repeat number. A new failure passed v1
and failed v2. Pairing helps locate individual changes. It cannot isolate
a single prompt edit or rule out model variation.

## Time, retries and token usage

**Speed target missed.** The fastest fresh suite took **149.541 s** by UTC
timestamps. None finished in under 120 seconds. The shortest process
timer was **141.479 s**. An [earlier valid suite](results/20261216T160953247018Z-gemini-3.1-flash-lite-v1/summary.json)
took 105.506 s with different pacing and stays outside this comparison.
The full [matrix](results/matrix.json) spanned **34,787.193 s**
from the recorded UTC start to the end of the last phase, including
pacing, retries and review between prompts. It exceeded 1,200 seconds.

| Run ID | Repeat | Passed | Pass rate | format_strict | Timer (s) | UTC span (s) | Tokens | Retries |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| [20261217T080735046267Z-gemini-3.1-flash-lite-v1](results/20261217T080735046267Z-gemini-3.1-flash-lite-v1/summary.json) | 1 | 19/40 | 47.5% | 0.0% | 158.043 | 158.043 | 6774 | 4 |
| [20261217T081015592401Z-gemini-3.1-flash-lite-v1](results/20261217T081015592401Z-gemini-3.1-flash-lite-v1/summary.json) | 2 | 19/40 | 47.5% | 0.0% | 169.470 | 2668.384 | 6774 | 7 |
| [20261217T085446479685Z-gemini-3.1-flash-lite-v1](results/20261217T085446479685Z-gemini-3.1-flash-lite-v1/summary.json) | 3 | 19/40 | 47.5% | 0.0% | 182.940 | 182.940 | 6774 | 5 |
| [20261217T090027318728Z-gemini-3.1-flash-lite-v2](results/20261217T090027318728Z-gemini-3.1-flash-lite-v2/summary.json) | 1 | 34/40 | 85.0% | 100.0% | 149.743 | 27486.469 | 13168 | 4 |
| [20261217T163833791210Z-gemini-3.1-flash-lite-v2](results/20261217T163833791210Z-gemini-3.1-flash-lite-v2/summary.json) | 2 | 34/40 | 85.0% | 100.0% | 392.125 | 392.125 | 13168 | 9 |
| [20261217T164505919340Z-gemini-3.1-flash-lite-v2](results/20261217T164505919340Z-gemini-3.1-flash-lite-v2/summary.json) | 3 | 34/40 | 85.0% | 100.0% | 191.205 | 3735.066 | 13168 | 11 |
| [20261217T080733795990Z-gemini-3.5-flash-lite-v1](results/20261217T080733795990Z-gemini-3.5-flash-lite-v1/summary.json) | 1 | 18/40 | 45.0% | 12.5% | 149.541 | 149.541 | 6744 | 7 |
| [20261217T081005839752Z-gemini-3.5-flash-lite-v1](results/20261217T081005839752Z-gemini-3.5-flash-lite-v1/summary.json) | 2 | 18/40 | 45.0% | 12.5% | 177.608 | 2676.522 | 6743 | 8 |
| [20261217T085444870096Z-gemini-3.5-flash-lite-v1](results/20261217T085444870096Z-gemini-3.5-flash-lite-v1/summary.json) | 3 | 17/40 | 42.5% | 15.0% | 164.376 | 164.376 | 6738 | 4 |
| [20261217T090026068393Z-gemini-3.5-flash-lite-v2](results/20261217T090026068393Z-gemini-3.5-flash-lite-v2/summary.json) | 1 | 33/40 | 82.5% | 100.0% | 141.479 | 27478.206 | 13406 | 6 |
| [20261217T163824280343Z-gemini-3.5-flash-lite-v2](results/20261217T163824280343Z-gemini-3.5-flash-lite-v2/summary.json) | 2 | 32/40 | 80.0% | 100.0% | 407.964 | 407.964 | 13407 | 4 |
| [20261217T164512251109Z-gemini-3.5-flash-lite-v2](results/20261217T164512251109Z-gemini-3.5-flash-lite-v2/summary.json) | 3 | 32/40 | 80.0% | 100.0% | 178.882 | 3722.742 | 13408 | 5 |

The timer is Python's monotonic performance counter. UTC span subtracts
each run's start timestamp from its end timestamp. They diverged sharply
on the second v1 repeat and the first and third v2 repeats. For example, the
[first 3.1 v2 run](results/20261217T090027318728Z-gemini-3.1-flash-lite-v2/summary.md) recorded 149.743 s on its timer
and 27,486.469 s between timestamps. The logs do not establish why.
We kept both readings. The matrix duration cannot be attributed to API
latency alone.

Valid runs recorded 74 retries and 120,272 total tokens. Tokens sum
`totalTokenCount` from returned usage metadata. They cannot establish
a billed cost or usage on unsuccessful attempts.

## Scope and reproducibility

* Both versions answered the [model checks](results/discovery/README.md).
  The higher-capacity candidates we checked lacked demonstrated quota or
  reliable access for this experiment. These results compare two versions
  in one family. They support no broader ranking.
* We froze the [40 synthetic tickets](cases/cases.jsonl) across repeats.
  The 12 failure-derived cases and v2 draw on earlier mistakes. This is a
  regression suite. Measure generalization separately on unseen tickets.
* Each model received one ticket per request at temperature zero with
  minimal thinking. The two streams ran concurrently. All v1 repeats ran
  before v2. We reduced concurrency from 4 to 3 per model and added
  [a minute cap](results/discovery/m2_pacing.json) after observing throttling.
  Prompt order and changing service conditions are possible confounders.
* Rebuild the tables offline with `python -m evals.compare`. The
  [gate replay](results/ci_gate_demo.txt) uses the first 3.1 pair at the
  same 80% floor. [Verification](results/verification/summary.json)
  includes replay checks, actual exit codes and local tests. No hosted
  workflow was triggered.
