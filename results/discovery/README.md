# Choosing the models

[The discovery log](summary.json) contains the ListModels IDs advertising
`generateContent` and the results of asking for a single word. Each probe
used a user message and temperature zero. Listing a name did not guarantee
a working endpoint. Only Gemma 4 26B and Gemini 3.5 Flash-Lite returned the
requested word in the initial check.

* Both rejected a [zero thinking budget](budget_zero.json). Both accepted
  [minimal thinking](minimal.json) and returned text. This is the setting in
  the saved runs. We kept the normal output limit to leave room for JSON.
* [Minimal](flash_minimal.json) and [low](flash_low.json) thinking probes
  for Gemini 3.8 Flash failed. We skipped that model.
* [Gemini 3.1 Flash-Lite](lite31_minimal.json) answered at minimal thinking.
  It joined the comparison after the initial pair tied on the first repeats.
* A short [quota check](quota.json) confirmed a per-minute limit on Gemma.
  Later checks on [Flash-Lite 3.5](quota_lite.json) and
  [Flash-Lite 3.1](quota_lite31.json) received replies while some evaluation
  calls were still backing off.

These are connectivity checks. They don't enter the pass rates or token
totals for the ticket runs.

## Model selection for the new matrix

The [initial probes](m2_probes.json) and [follow-up](m2_followup.json)
ran before collecting tickets. The Pro endpoints and Gemini 4 Neon
reported a zero free-tier daily request allowance. Argon returned HTTP
404. Gemini 3.7 Flash identified its serving version as Gemini 3.8 Flash.
The [recorded 429](m2_budget.json) for that version gives a daily limit of
20, below even one 40-ticket run. Gemini 3.5 Flash timed out twice. The
Gemma endpoints returned service errors or timed out. A failed probe
doesn't establish the quality or quota of a model.

We selected the two Flash-Lite versions that returned the requested word
at minimal thinking. Neither exposed a daily cap in successful responses.
[Google's quota documentation](https://aistudio.google.com/docs/rate-limits)
places the reset at midnight Pacific time. After reset we budgeted one
probe and 240 tickets per version. The [pre-run budget](m2_budget.json)
counts successful ticket responses from the preceding quota day, including
the saved portion of the interrupted captures. Those observations support
the planned volume. They cannot guarantee today's quota or account for
other use of the project. A daily 429 stops further calls on that model.
The CI and replay checks use saved responses.

The [retry check for Gemma 4 26B](m2_gemma.json) exhausted its attempts
on the one-word probe. None of the discovery probes count as suite runs.

Both first baselines encountered HTTP 429 responses. An [additional
one-word check](m2_during_v1.json) used one more request per version.
Both answered. The [observed limits and retry delays](m2_pacing.json)
suggested a per-minute limit of 15, so we added a cap across all v2
attempts, including retries, per model per clock minute. The provider
may use different windows. The settings and any subsequent retries are
in each run directory.
