# Research register

This is the status index. Preserve rejected claims and inconclusive runs. Add dated changes below instead of silently replacing an earlier conclusion.

| ID | Claim under test | Stage and disposition | Evidence | Next action |
| --- | --- | --- | --- | --- |
| [H001](H001.md) | Hop volume meets five stated calibration targets | Tested · supported within fixtures | [Counts](../experiments/results/H001.csv) and [checks](../tests/test_experiments.py) | Independent rerun and review of the scale choice |
| [H002](H002.md) | Every preparation graph’s connectivity is determined by all pair marginals | Tested · refuted by counterexample | [Exact parity results](../experiments/results/H002.json) and [checks](../tests/test_experiments.py) | Independently derive the pair and triple predictions |
| [H003](NEXT.md) | All-origin volume profiles uniquely identify a connected regular graph up to relabeling for 1–6 vertices | Proposed · open | No run recorded | Human prediction and blind design review |

## Decision history

- 2026-12-18 · [Protocols](https://github.com/noshonw-spec/hop-zero/commit/7321fc8bf2d92130622bcbfb713f6ed65bbda75e) fixed the H001 thresholds and documented the prior knowledge for H002.
- 2026-12-18 · [First implementation](https://github.com/noshonw-spec/hop-zero/commit/cd4f5e5534572f17ea1f891949da4063f4f83f75) passed both sets of checks. [Run notes](../experiments/README.md) distinguish rejecting the H002 universal claim from reproducing the predicted counterexample.

## Rejected ideas and unresolved failures

**H002 · Pair information is always sufficient.** Even complete two-site information can discard the feature of interest. Revisit only with an explicit restriction on admissible states or a richer observation budget. Preserve the original counterexample.

When a run fails, record what failed, the smallest reproducing case, whether the model or implementation is implicated, and what new evidence could warrant reopening it. Keep the original ID and link any successor.
