# Research register

This is the status index. Preserve rejected claims and inconclusive runs. Add dated changes below instead of silently replacing an earlier conclusion.

| ID | Scope and disposition | Evidence or next decision |
| --- | --- | --- |
| [L001](literature/README.md) | Active · prompts prepared, submissions pending | Compare prior art, reproducibility and value to a specialist before choosing a replication or stopping. |
| [H001](H001.md) | Calibration · five growth targets met | [Counts](../experiments/results/H001.csv) and Fable’s distance-histogram calculation agree. |
| [H002](H002.md) | Calibration · pair sufficiency refuted on known examples | [Original](../experiments/results/H002.json) and [wider scan](../experiments/results/H002-pauli.csv). Fable's stabilizers and direct amplitudes agree. |
| [H003](NEXT.md) | Educational · archived as a hand exercise | Distinguish two networks with one additional query. No exhaustive search or blind trial. |

## Decision history

- 2026-12-18 · [Protocols](https://github.com/noshonw-spec/hop-zero/commit/7321fc8bf2d92130622bcbfb713f6ed65bbda75e) fixed the H001 thresholds and documented the prior knowledge for H002.
- 2026-12-18 · [First implementation](https://github.com/noshonw-spec/hop-zero/commit/cd4f5e5534572f17ea1f891949da4063f4f83f75) passed both sets of checks. [Run notes](../experiments/README.md) distinguish rejecting the H002 universal claim from reproducing the predicted counterexample.
- 2026-12-18 · [Joint review decisions](reviews/README.md) narrow the active scope, preserve calibration history and record the human choice to count collaboration skill separately. H001 and H002 supply no prospective human predictions. L001 is prepared for dispatch.

## Rejected ideas and unresolved failures

**H002 · Pair information is always sufficient.** Even complete two-site information can discard the feature of interest. Revisit only with an explicit restriction on admissible states or a richer observation budget. Preserve the original counterexample.

When a run fails, record what failed, the smallest reproducing case, whether the model or implementation is implicated, and what new evidence could warrant reopening it. Keep the original ID and link any successor.
