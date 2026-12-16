# Support-ticket triage results

**V2 improved the mean pass rate on every model.** The gains were
77.50 percentage points (pp) on Gemini 3.5 Flash-Lite, 86.67 pp on
Gemma 4 and 85.00 pp on Gemini 3.1 Flash-Lite.

The most visible change was getting a response the parser could read.
Every v2 reply arrived without Markdown fences. The revised prompt also
changed the routing instructions, so these runs cannot isolate the effect
of any one edit.

## Case pass rate

| Model | Prompt | Mean | Min–max | Spread | Within 5 pp |
|---|---|---:|---:|---:|---|
| gemini-3.5-flash-lite | v1 | 5.00% | 0.0%–10.0% | 10.0 pp | FAIL |
| gemini-3.5-flash-lite | v2 | 82.50% | 80.0%–85.0% | 5.0 pp | PASS |
| gemma-4-26b-a4b-it | v1 | 0.00% | 0.0%–0.0% | 0.0 pp | PASS |
| gemma-4-26b-a4b-it | v2 | 86.67% | 85.0%–90.0% | 5.0 pp | PASS |
| gemini-3.1-flash-lite | v1 | 0.00% | 0.0%–0.0% | 0.0 pp | PASS |
| gemini-3.1-flash-lite | v2 | 85.00% | 85.0%–85.0% | 0.0 pp | PASS |

**Stability · FAIL.** Only Gemini 3.5 Flash-Lite on v1 exceeded the limit.
Its best and worst scores differed by 10.0 pp.

**Separation and improvement · FAIL.** The largest gap between model
means was 5.00 pp on v1 and 4.17 pp on v2. Both fell short of the 10 pp
target. The additional model did not widen either gap.

The [original matrix](results/matrix.json) compared Gemma 4 and Gemini 3.5
Flash-Lite. Both tied on the first repetition of both prompts. We then added
[Gemini 3.1 Flash-Lite](results/extra.json) as an exploratory comparison.
All runs are shown. Every model used the same frozen inputs and grader.

## Field accuracy

| Model | Prompt | intent | order_id | amount | currency | urgency | needs_human |
|---|---|---:|---:|---:|---:|---:|---:|
| gemini-3.5-flash-lite | v1 | 10.00% | 10.83% | 10.83% | 10.83% | 9.17% | 6.67% |
| gemini-3.5-flash-lite | v2 | 96.67% | 99.17% | 99.17% | 95.83% | 90.83% | 96.67% |
| gemma-4-26b-a4b-it | v1 | 0.00% | 0.00% | 0.00% | 0.00% | 0.00% | 0.00% |
| gemma-4-26b-a4b-it | v2 | 91.67% | 94.17% | 94.17% | 94.17% | 89.17% | 94.17% |
| gemini-3.1-flash-lite | v1 | 0.00% | 0.00% | 0.00% | 0.00% | 0.00% | 0.00% |
| gemini-3.1-flash-lite | v2 | 97.50% | 100.00% | 100.00% | 97.50% | 92.50% | 97.50% |

## Wall time and tokens

**Speed · FAIL.** The fastest complete run took **105.506 s**, within
the 120 s limit. The matrix took **1,415.746 s**, over the 1,200 s limit.
The additional comparison ran for 824.070 s entirely within that window.

| Model | Prompt | Run | Passed | Rate | Seconds | Tokens | Fenced | Fence only | API errors |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| gemini-3.5-flash-lite | v1 | [1](results/20261216T155117792591Z-gemini-3.5-flash-lite-v1/summary.json) | 0/40 | 0.0% | 167.479 | 6588 | 37 | 17 | 1 |
| gemini-3.5-flash-lite | v1 | [2](results/20261216T155706272494Z-gemini-3.5-flash-lite-v1/summary.json) | 4/40 | 10.0% | 210.643 | 6721 | 33 | 15 | 0 |
| gemini-3.5-flash-lite | v1 | [3](results/20261216T160317869234Z-gemini-3.5-flash-lite-v1/summary.json) | 2/40 | 5.0% | 108.801 | 6747 | 36 | 15 | 0 |
| gemini-3.5-flash-lite | v2 | [1](results/20261216T155405276193Z-gemini-3.5-flash-lite-v2/summary.json) | 34/40 | 85.0% | 180.993 | 13083 | 0 | 0 | 1 |
| gemini-3.5-flash-lite | v2 | [2](results/20261216T160036918957Z-gemini-3.5-flash-lite-v2/summary.json) | 33/40 | 82.5% | 160.948 | 13411 | 0 | 0 | 0 |
| gemini-3.5-flash-lite | v2 | [3](results/20261216T160506673849Z-gemini-3.5-flash-lite-v2/summary.json) | 32/40 | 80.0% | 145.978 | 13407 | 0 | 0 | 0 |
| gemma-4-26b-a4b-it | v1 | [1](results/20261216T155117791979Z-gemma-4-26b-a4b-it-v1/summary.json) | 0/40 | 0.0% | 283.704 | 6070 | 36 | 8 | 4 |
| gemma-4-26b-a4b-it | v1 | [2](results/20261216T155942991138Z-gemma-4-26b-a4b-it-v1/summary.json) | 0/40 | 0.0% | 190.421 | 6143 | 36 | 8 | 4 |
| gemma-4-26b-a4b-it | v1 | [3](results/20261216T160654517367Z-gemma-4-26b-a4b-it-v1/summary.json) | 0/40 | 0.0% | 287.760 | 6419 | 38 | 10 | 2 |
| gemma-4-26b-a4b-it | v2 | [1](results/20261216T155601500180Z-gemma-4-26b-a4b-it-v2/summary.json) | 34/40 | 85.0% | 221.486 | 12168 | 0 | 0 | 3 |
| gemma-4-26b-a4b-it | v2 | [2](results/20261216T160253415607Z-gemma-4-26b-a4b-it-v2/summary.json) | 34/40 | 85.0% | 241.090 | 12182 | 0 | 0 | 3 |
| gemma-4-26b-a4b-it | v2 | [3](results/20261216T161142280699Z-gemma-4-26b-a4b-it-v2/summary.json) | 36/40 | 90.0% | 191.249 | 12840 | 0 | 0 | 1 |
| gemini-3.1-flash-lite | v1 | [1](results/20261216T160036704506Z-gemini-3.1-flash-lite-v1/summary.json) | 0/40 | 0.0% | 180.860 | 6774 | 40 | 19 | 0 |
| gemini-3.1-flash-lite | v1 | [2](results/20261216T160547116341Z-gemini-3.1-flash-lite-v1/summary.json) | 0/40 | 0.0% | 120.538 | 6774 | 40 | 19 | 0 |
| gemini-3.1-flash-lite | v1 | [3](results/20261216T160953247018Z-gemini-3.1-flash-lite-v1/summary.json) | 0/40 | 0.0% | 105.506 | 6774 | 40 | 19 | 0 |
| gemini-3.1-flash-lite | v2 | [1](results/20261216T160337568787Z-gemini-3.1-flash-lite-v2/summary.json) | 34/40 | 85.0% | 129.544 | 13168 | 0 | 0 | 0 |
| gemini-3.1-flash-lite | v2 | [2](results/20261216T160747658341Z-gemini-3.1-flash-lite-v2/summary.json) | 34/40 | 85.0% | 125.585 | 13168 | 0 | 0 | 0 |
| gemini-3.1-flash-lite | v2 | [3](results/20261216T161138757726Z-gemini-3.1-flash-lite-v2/summary.json) | 34/40 | 85.0% | 162.010 | 13168 | 0 | 0 | 0 |

**19 of 720 ticket requests** exhausted their retries. These remained
in the denominator as failures. Token totals include only reported usage. See the
[aggregate check](results/comparison/summary.json) and
[run history](results/history.csv). To rebuild the tables offline, run
`python -m evals.compare`.

## Read the failures

**A parser can hide a second bug.** In [the first Flash-Lite 3.5 baseline](results/20261216T155117792591Z-gemini-3.5-flash-lite-v1/summary.md),
37 replies had Markdown wrappers. In 17 the wrapper was the only defect.
Open `currency-unknown` in that run. An extra debit of 23.50 became EUR,
and the ticket was escalated. The [first v2 run](results/20261216T155405276193Z-gemini-3.5-flash-lite-v2/summary.md)
returned plain JSON, left currency null and kept the ticket automated.
For `return-not-refund`, v1 lost the order ID and v2 kept it.

**Identical scores can hide a model difference.** On their second v1 runs,
[Gemma](results/20261216T155942991138Z-gemma-4-26b-a4b-it-v1/summary.json)
and [Flash-Lite 3.1](results/20261216T160547116341Z-gemini-3.1-flash-lite-v1/summary.json)
both scored zero. The wrapper was the only defect in 8 Gemma replies
and 19 Flash-Lite replies. Gemma also lost 4 requests to API errors.
The wrapper check helps explain what to fix. It never gives a case credit.

**Temperature zero still varied.** Compare the [first Gemini 3.5 Flash-Lite run](results/20261216T155117792591Z-gemini-3.5-flash-lite-v1/summary.md) with its
[second v1 run](results/20261216T155706272494Z-gemini-3.5-flash-lite-v1/summary.md).
The score moved from 0/40 to 4/40. The replies to `euro-comma`, `chat-log`
and `mistyped-id` had the right values both times. On the second run they
arrived without fences. The other new pass, `fifty-quid`, had timed out
on the first run. A single score mixes formatting, field quality and API
availability.

**Look past the headline gain.** For `slow-dispute`, the first Flash-Lite
3.5 baseline correctly requested a human inside a fenced object. The first
v2 run produced clean JSON but missed the handoff. Both failed under strict
grading. Gemma had a similar issue with `never-mind`. Compare the
[baseline](results/20261216T155117791979Z-gemma-4-26b-a4b-it-v1/summary.md)
and [revision](results/20261216T155601500180Z-gemma-4-26b-a4b-it-v2/summary.md).
Both models also gave `legal-letter` high urgency on their first v2 run.
This shop escalates a legal threat to a person and keeps normal urgency
when no immediate action is required.

**A stable score can hide changing failures.** The
[first](results/20261216T155601500180Z-gemma-4-26b-a4b-it-v2/summary.md)
and [second](results/20261216T160253415607Z-gemma-4-26b-a4b-it-v2/summary.md)
Gemma v2 runs both scored 34/40. The first lost `card-screenshot` and
`guest-checkout` to API errors. The next got those right but lost
`postcode` and `cutoff` to API errors. The pass rate alone hides that swap.

### Regressions by repeat

Every ticket that passed v1 also passed v2 in the corresponding repeat.
Very few v1 replies passed, so this check has limited power.

## How to read the tables

* Each cell in the comparison uses the same [40 tickets](cases/cases.jsonl)
  and [policy](cases/POLICY.md). The [seed runs](prompts/CHANGELOG.md)
  informed v2 and the 12 additional tickets. They are in the history and
  excluded from the fixed-suite comparison. This is a regression suite
  shaped by observed errors. It cannot estimate accuracy on unseen mail.
* Every model alternated v1 and v2, starting with v1. The model streams ran
  concurrently. Temperature was 0 with minimal thinking, up to 6 requests
  in flight per model and 2.1 seconds between new starts. Backoff and
  retries count toward elapsed time. The script sent each ticket separately.
* A pass requires a raw JSON object with every field right. Each field's
  denominator includes all tickets. Unparseable replies and exhausted
  requests earn no credit. **Fence only** is the subset of fenced replies
  that would pass if unwrapped. It is a diagnostic added after the initial
  runs. The pass rule stayed fixed.
* Each mean gives the runs equal weight. Spread is the best rate minus
  the worst, in percentage points (pp). The stability limit is 5 pp.
  Model gaps compare means on the same prompt. Paired comparisons use
  matching repeat numbers within one model.
* Run links point to the source summaries. Time is wall time in seconds
  from capture, including pacing and waits. The token total sums the API's
  `totalTokenCount` for replies with usage metadata. Requests that failed
  without metadata have unknown cost. No price estimate is implied.
* [The CI example](results/ci_gate_demo.txt) uses the second Flash-Lite 3.5
  pair. Both runs received every reply. A separate [first-pair replay](results/ci_gate_with_timeouts.txt)
  shows how timeouts count. Both use an illustrative 80% floor.
  The [offline checks](results/verification/summary.json) include the process
  exits. No hosted workflow was triggered.
