# Build your own evals · Part 1

A customer says their card was debited twice for 23.50. The model picks
the right intent and the right amount. It also invents a currency.

This is the companion repo for Fresh Out of Beta's support-ticket tutorial.
Turn that kind of bug into a test, compare prompts on 40 synthetic tickets,
and stop a change in CI if the pass rate falls below your threshold.

## Quickstart

From the repository root, use Python 3.10+ in an active virtual environment.
These three commands work without an API account. Only installing pytest
needs a package download.

```sh
python -m pip install pytest
python -m pytest -q
python -m evals.run_evals --replay results/20261216T160036918957Z-gemini-3.5-flash-lite-v2 --min-pass-rate 0.80
```

Replay reads the saved tickets and raw replies, runs today's grader and
prints the score, field accuracy and failure list. It leaves the original
reports and [history](results/history.csv) untouched. The time and tokens
are from the live capture. You should see [33 of 40 tickets pass](results/20261216T160036918957Z-gemini-3.5-flash-lite-v2/summary.json)
and a successful gate at 80%.

## Run your first live eval

Make `GEMINI_API_KEY` available through your environment or secret manager.
The runner uses only Python's standard library. Live calls consume API
quota and may incur charges.

```sh
python -m evals.run_evals --model gemini-3.5-flash-lite --prompt prompts/v2.txt
```

The runner sends the prompt and one message per request. Labels stay local.
It saves each run under `results/<run_id>/`. Start with `summary.md`, then open
`raw.jsonl` and `verdicts.jsonl` for the evidence. The folder also holds
`summary.json`, the prompt, the case snapshot and the run settings.

### See the bug

```sh
python -m evals.show results/20261216T154820252911Z-gemini-3.5-flash-lite-v1 currency-unknown
```

Look at the raw reply. The Markdown fence would break a JSON parser. Inside
it, the model picked EUR even though the customer gave no currency. Now
search [the cases](cases/cases.jsonl) for `card-screenshot` and compare
[the prompt edits](prompts/CHANGELOG.md). The [case-writing guide](CASES_GUIDE.md)
explains how to make a new test from a failed one.

## What earns a pass?

The [shop policy](cases/POLICY.md) defines the label. For example, the
ticket “FOB-68121 never turned up. Can I get my fifty quid back please?”
asks for a refund and gives no deadline.

```json
{
  "intent": "refund",
  "order_id": "FOB-68121",
  "amount": 50,
  "currency": "GBP",
  "urgency": "normal",
  "needs_human": false
}
```

* **Rules** require one valid JSON object with exactly the expected fields.
  A wrapper, duplicate field, wrong type or unknown enum fails the case.
* **Exact matches** protect routing values and booleans. A JSON number may
  have a decimal point. A quoted number or a boolean fails the amount rule.
* **Normalization** tolerates case and surrounding whitespace in order IDs.
  The reusable text helper also reads English number words. The numeric
  schema still requires the extractor to turn “fifty” into a number.

A case needs every field and every rule to pass. Field accuracy shows
which values matched across **all** tickets. An unreadable reply gets no
field credit. The report can still show differences inside a Markdown
fence as a diagnostic. Missing API replies count as failed cases. The gate uses
the resulting rate, so a run with some API errors can still clear a low enough threshold.
A total API outage always fails.

## Compare and gate

[RESULTS.md](RESULTS.md) links the measured runs. Regenerate its tables
offline with `python -m evals.compare`. The [matrix](results/matrix.json)
pins the run IDs in repeat order. New runs append to [history](results/history.csv)
without changing this comparison. To collect new measurements, use
`--runs 3` for each model and prompt.

```sh
python -m evals.run_evals --model gemma-4-26b-a4b-it --prompt prompts/v1.txt \
  --cases cases/cases.jsonl --runs 3 --concurrency 10 --interval 2.4
```

`--concurrency` caps simultaneous requests. `--interval` spaces new starts
in seconds. The client retries transient errors with exponential backoff
and jitter. It also checks for a retry delay in a quota error.
Increase the interval if you hit rate limits. The
[recorded models](results/discovery/README.md) use temperature zero and
minimal thinking.

`--min-pass-rate` takes a fraction. Equality passes. Each repeated run must
clear the threshold. See [the recorded terminal session](results/ci_gate_demo.txt)
for both exits at the same threshold. An [earlier replay](results/arena/ci_gate_with_timeouts.txt)
shows how timeouts affect the gate. [CI](.github/workflows/evals.yml)
always runs the offline tests. It uses a live gate when the secret is
available and replays a pinned run otherwise. Replay checks the grader.
Testing a new prompt needs fresh model replies.

## Adapt it

1. Write down what the next system will do with each value. Decide how to
   represent uncertainty. Start a separate JSONL file and pass it with
   `--cases`.
2. Change `FIELDS`, `ENUMS`, `schema_errors` and `matches` in
   [graders.py](evals/graders.py). Test one wrong value at a time in
   [test_graders.py](tests/test_graders.py). The archived-run tests check
   the original contract. Keep that grader for historical comparisons or
   update those tests alongside a deliberate contract change.
3. Replace the prompt and, for another provider, the adapter in
   [models.py](evals/models.py). Run a baseline. Add synthetic versions
   of observed failures, then compare both prompts on the expanded suite.
4. Choose a gate from your own tolerance for errors and measured run-to-run
   variation. Reserve unseen cases for a check before release.

All tickets are fictional. Review saved data before sharing a run.
[MIT licensed](LICENSE).
