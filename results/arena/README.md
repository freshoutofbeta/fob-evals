# Earlier measurements

The [primary](matrix.json) and [exploratory](extra.json) manifests,
[aggregate](comparison/summary.json), [gate replays](ci_gate_demo.txt)
and [verification](verification/summary.json) document the original
experiment. Its parser rejected fences and its gate could accept a run
with missing replies. For that original report and matching scores see
`git show 8d6e756:RESULTS.md` and the run files at the same commit.

Completed recordings are still under their original IDs in the parent
directory. We regenerated their verdicts, summaries and
[history](../history.csv) with the current grader and validity rule.
Their raw answers, cases, prompts and capture times are unchanged.
Invalid runs provide debugging evidence only. Use
`python -m evals.run_evals --replay results/<run_id>` from the repository root.

The [interrupted captures](interrupted/summary.json) belong to a separate
attempt that the producer stopped. They have no end times or scores.
Their saved rows and [initial manifest](interrupted/matrix.json) remain
in that archive. The [current comparison](../../RESULTS.md) uses only
fresh, complete runs listed in its [own manifest](../matrix.json).
