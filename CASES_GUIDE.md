# Turn a bug into a case

A good test tells you exactly what broke. It should still make sense if you
hide the prompt, the model name and yesterday's answer.

## Worked example — a currency that wasn't there

> On FOB-88004 the same 23.50 was debited twice. Can you remove the second debit?

[Open the seed report](results/20261216T154820252911Z-gemini-3.5-flash-lite-v1/summary.md)
and find `currency-unknown`. Flash-Lite wrapped its reply in Markdown.
Inside the fence it supplied EUR. Stripping the wrapper would still leave
a bad payment instruction.

The [shop policy](cases/POLICY.md) treats the amount and its currency
independently. The correct amount is `23.5`. The correct currency is `null`.
We added two fresh tickets. In `card-screenshot` a comma looks like a clue
to the currency. In `store-credit` the customer asks for a partial refund.
Neither has enough evidence to name a currency. Compare `euro-comma`, where
the customer actually wrote the euro sign.

## Checklist for your feature

- [ ] **Write the decision rule.** Which downstream action uses this field?
      If two reviewers can defend different answers, clarify the policy,
      rewrite the input or leave it out of an exact-match suite.
- [ ] **Start with a straightforward example.** Then change one thing.
      Pair an angry tracking request with a polite urgent one. Put a second
      ID in the quoted thread. Leave an optional value out.
- [ ] **Label before running.** Fill every field, including nulls. Test
      the grader on outputs that look plausible but would break the caller.
- [ ] **Look at the raw failure.** Separate a bad response from a timeout.
      Check both the format and the values. Never infer a model mistake
      from a request that failed to reach it.
- [ ] **Write a synthetic sibling.** Preserve the decision that failed.
      Replace the story, identifiers, phrasing and amounts. Keep real
      correspondence, identifying details and credentials out of the repo.
- [ ] **Link back to the evidence.** Append a JSON object on one line in
      [cases.jsonl](cases/cases.jsonl). Give it a unique `id`, a short
      `tags` list, `input` and `expected`. For a new pattern use
      `source: seed`. For a regression use `source: from_failure` and add
      `run_id` (the saved folder name), `seed_id` and the mistaken `field`.
- [ ] **Freeze and compare.** Run the old and new prompts on the same
      cases. Document each edit and inspect newly broken cases. Keep an
      independent set of unseen examples for a release decision.

The original suite has a provenance test in
[tests/test_runner.py](tests/test_runner.py). Update its size check when
you deliberately change the suite. A custom suite can also live in its own
file and be selected with `--cases`.
