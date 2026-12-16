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
