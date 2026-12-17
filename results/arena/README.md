# Earlier measurements

The original experiment compared Gemma 4 and Gemini 3.5 Flash-Lite in
[a primary matrix](matrix.json), then added [Gemini 3.1 Flash-Lite](extra.json).
These manifests, [summary](comparison/summary.json), [gate replays](ci_gate_demo.txt)
and [verification](verification/summary.json) describe that experiment.
The recordings still live in the parent directory under their original
run IDs. The full report is available locally with
`git show 8d6e756:RESULTS.md`.

[The new comparison](../../RESULTS.md) uses a separate
[manifest](../matrix.json) and fresh replies for each model.
Both experiments and the original seed runs appear in
[history.csv](../history.csv). Replay any row from the repository root
with `python -m evals.run_evals --replay results/<run_id>`.
