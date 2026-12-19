# Review of the idea and approach · 2026-12-19

| Item | Record |
| --- | --- |
| Reviewer | Claude Code, at the human investigator's request |
| Assigned question | Review the idea and approach in full, then recommend a way forward for the coordinator to consider or improve |
| Revision reviewed | `ae090f4` on `main` |
| Review type | **Informed, not blind.** I was given the whole repository, including expected results, before checking anything |
| Changes made | This file only. Register, collaboration log and study notes are untouched and remain the coordinator's to update |

Evidence labels used below: **[run]** I executed it in this session. **[relayed]** read by a delegated fetch tool and reported to me, quotes not re-read by me. **[recalled]** from memory, unverified. **[search]** search-result summaries only.

## Summary

The idea is sound and has precedent. The repository is honest and its numbers are correct. At this revision it is a careful scaffold around two known results. The human contribution, which is the thing the project sets out to study, is absent from the record. The research framing points at gravity while the reachable work is network inference and quantum information.

The most useful single lesson came from writing the recommendation in section 4. I proposed a frontier twice, and deeper reading closed part of it both times. Prior-art search is the bottleneck for an outsider, more than computation or verification.

## 1 · What was checked

| Check | Result | Label |
| --- | --- | --- |
| `python3 -m unittest discover -s tests -v` on CPython 3.13.18 | 11 tests pass | [run] |
| Regenerate `H001.csv` and `H002.json` and diff against the archive | Both diffs empty | [run] |
| GitHub Actions on `cd4f5e5` and `ae090f4` | Both runs succeeded | [run] |
| H001 by a different method: per-axis distance histograms convolved, no search and no closed formula | Every archived volume and estimate matches | [run] |
| H002 by a different method: all 1,024 stabilizer elements with sign tracking, no state vector | Pair result and X₁Z₂Z₁₀ result match. One addition, see F4 | [run] |
| Hand checks of README and LESSONS figures (7, 25, 129/117, 45,825/9,805, 4.17, 7.62, 1 in 1,024) | All correct | [run] |
| Four ledger sources exist and match the ledger's description | Confirmed at abstract level only | [search] |
| H003 | **Not run.** See F5 | — |

A *stabilizer* of a state is a product of single-qubit measurements whose combined outcome is certain. The script for the two method checks is in the appendix so the coordinator can rerun it.

## 2 · Findings

**F1 · The human record is empty.** The collaboration log says "No numerical human prediction collected" and lists the human contribution as choosing the topic and the format. One model in one session wrote every protocol, program, test and document. The charter's collaboration question is about what the human understands and contributes, so this is missing data for the main question, not a side gap.

**F2 · The protocol freeze cannot be demonstrated from history.** Author timestamps put the protocol commit `7321fc8` at 19:49:33 and the implementation commit `cd4f5e5` at 19:50:46, 73 seconds apart, within a six-minute run of four commits. That is consistent with prepared work committed in order. It does not show the protocol existed before the results did.

The deeper issue is that freezing does no work for these two studies. H001's thresholds follow from the closed formula written in its own protocol, which gives 2.929 for the cube. H002 is already labelled a known-answer reproduction. Freezing a plan guards against choosing the analysis after seeing uncertain data. Neither study has uncertain data.

**F3 · Nothing here is new, and no step would detect novelty.** H002's "claim to challenge" is not a position anyone holds. Gittsovich, Hyllus and Gühne (2010) showed that all two-particle correlations of graph states are compatible with an unentangled state [search]. That paper is absent from the ledger. Burchardt and Hahn, already in the ledger, characterise when every pair is maximally mixed. No study records a prior-art search with queries and close matches, although `sources.md` already describes how to record one.

**F4 · H002's scan is narrower than its summary reads.** The notebook reports ten certain three-qubit outcomes for each state. That holds for the one pattern scanned, X on one qubit and Z on two. Across every three-qubit pattern the one ring has 10 and the two rings have 20 [run]. The extra ten are X on one qubit with Y on two, for example X₁Y₃Y₄.

No statement in the repository is false. The symmetric "ten each" picture is produced by the choice of scan. Two consequences:

- A test exists in the other direction. X₁Y₃Y₄ is certain for two rings and comes out even half the time for one ring, mirroring X₁Z₂Z₁₀.
- This is what a second method is for. The charter's rule about "a second calculation with different failure modes" caught something a rerun could not.

**F5 · H003 is too small to test the process.** Its class contains 12 graphs once relabelings are removed: 1, 1, 1, 2, 2 and 5 for one through six vertices [run, class size only]. The 33,867 labelled candidates reduce to a pencil-and-paper comparison. The measured quantity has a standard name in graph theory, the *distance degree sequence*, with its own literature.

I can state the answer from memory and am withholding it, because the protocol says the human prediction comes first. I ran no profile search. For H003 I count as informed and should not be used as a blind participant.

**F6 · Independence between models is weaker than the protocol assumes.** A fresh session is isolated from the repository but not from published results in its training data. Separate models can share errors, which AGENTS.md already notes. The safeguard that holds is the one in step 5: settle a disagreement on the smallest case by a mechanical check. Independence is better defined by method and by outside ground truth than by which model ran.

**F7 · The headline overreaches the content.** The README opens with spacetime, geometry and gravity. The work is breadth-first search on a torus and a ten-qubit state. The body text is careful, but the headline is what a specialist reads first.

**F8 · Process outweighs substance.** There are about 5,700 words of governance and notes for 244 lines of code and tests [run]. Most of the rules are good. Few have yet been exercised.

**What is strong.** Every result states its limits. The log admits that no independent review took place. The charter's question about which assumptions supplied the geometry in advance is the main objection specialists raise against toy models of emergent space. The experiments use exact integers and no dependencies, and the CI action is pinned.

## 3 · Recommended changes to the repository (proposed)

1. **Record the human side before anything else.** A prediction and a teach-back for H001 and H002, written without a model. Then H003 by hand.
2. **Relabel H001 and H002 as known-answer calibrations** with a dated note in the register, leaving history intact. Say plainly that the freeze was not informative for them.
3. **Reserve protocol freezing for studies with an unknown outcome.** For deterministic mathematics the right instruments are a derivation, a second method and outside ground truth.
4. **Amend the H002 notes with F4** after the coordinator reproduces it. Add Gittsovich et al. and the papers in section 4 to the ledger.
5. **Make the prior-art search a gate in the template**, before the protocol, with queries, dates and the closest match.
6. **Keep H003 as the human's exercise** and drop the multi-model blind step for it.
7. **Retitle the scope** to what is reachable: what an internal observer can infer about a network or a quantum state from limited measurements. Park charter stages 5 to 7 with their current exit criteria.
8. **Define independent** as a different method or an external reference, and record which.

## 4 · Recommended research direction (proposed)

### Selection rule

Choose work where a correct answer can be checked mechanically, an outside reference exists to calibrate against, and identifiable specialists would read the result. The 2026 resolution of Erdős problem 1196 by an amateur had all three [search]. An expert still had to decode the model's output, and most AI progress on that list was reported to be literature search.

Replicating one recent paper and extending it by one step meets the rule without relying on a curated list.

### Candidate: what the parts of a graph state reveal

A *graph state* is the kind of state H002 prepares. A *marginal* is the state of a subset of qubits with the rest ignored. H002 asked whether marginals of size two reveal the wiring. The general question is how much marginals of each size reveal, and what extra measurement separates two states they cannot tell apart.

The anchor is Vandré, de Jong, Hahn, Burchardt, Gühne and Pappa, "Distinguishing graph states by the properties of their marginals", Phys. Rev. A 111, 052449 (2025), arXiv:2406.09956. Two authors wrote the foliage paper already in the ledger.

### What the literature already covers

| Point | Status | Label |
| --- | --- | --- |
| The paper defines a *marginal dimension* for each qubit subset, computed from the rank of part of the adjacency matrix, and builds fingerprints from it | Tables for 3 to 9 qubits | [relayed] |
| Fingerprints separate every class up to 8 qubits | Stated in the paper | [relayed] |
| At 9 qubits, 2 of 440 classes are not separated by the fingerprints. The paper separates them by another argument | Stated in the paper | [relayed] |
| At 10 qubits the paper says failures exist and gives no count. No table beyond 9 | Stated in the paper | [relayed] |
| At 11 and 12 qubits there is no exhaustive computation. One 12-node pair with equal two- and three-node marginal dimensions is shown | Stated in the paper | [relayed] |
| The paper lists no code or data repository | Not found | [relayed] |
| Conjecture 16, about when merging a set of nodes preserves equivalence, is stated with no supporting evidence | Stated in the paper | [relayed] |
| The equivalence question that motivated the paper is now settled for every graph state up to 26 qubits (Claudet, arXiv:2603.25219, March 2026) | Abstract only | [search] |
| Two later papers cite or relate to the anchor: arXiv:2603.08847 and arXiv:2610.00527 | **Unread** | [search] |

The second-to-last row matters. Marginal fingerprints are no longer needed to classify these states below 27 qubits. A census of what marginals miss is now of interest as a statement about local observation, which is Hop Zero's own question, and is of less interest as a classification tool.

### Correction to my earlier advice

In conversation I first told the investigator the paper's boundary was eight qubits and suggested extending to nine and ten. The full text shows nine is done and ten is partly claimed. I then found the 26-qubit result. Both corrections came from reading beyond abstracts, and I record them here so that nothing is silently replaced.

### Ladder, with a stopping point at each rung

0. **Gate.** Read the anchor in full and the two unread citing papers. Record what is closed. Stop here if the candidate extensions are covered.
1. **Calibrate against outside numbers.** Count classes of small graphs under *local complementation* (a rewiring move that leaves the entanglement unchanged) and relabeling. A throwaway probe gave totals 1, 2, 3, 6, 11, 26, 59 and connected counts 1, 1, 1, 2, 4, 11, 26 for one to seven vertices, in 14 seconds for seven [run]. These match the published sequence as I remember it [recalled]. The probe is not archived, so that this rung stays an independent task.
2. **Replicate the paper's tables for 3 to 9 qubits** from its definitions. The paper's text and its Table 1 disagree on one value at eight qubits (0.001 against 0.02) [relayed]. A replication would settle which is the misprint.
3. **Extend one step.** Options, in my order of preference:
   - Count the classes that fingerprints fail to separate at 10 qubits, and for each pair find the smallest measurement set that does separate them. This is H002 generalised.
   - Search small graphs for a counterexample to Conjecture 16. One certified counterexample settles it. An exhaustive pass supports it only for the range searched.
   - Repeat the count at 11 qubits.
4. **Send the result to the authors** and ask whether it is known.

Rungs 1 and 2 are worth archiving even if rung 0 closes every extension, because the paper has no public code that I could find.

### Risks and open decisions

- **Novelty is unverified** for every option in rung 3.
- **Class representatives.** Naive enumeration works to eight vertices and not beyond. Nine and above need a published catalogue or a graph generator. The paper used the supplementary material of Cabello et al., Phys. Rev. A 83, 042314 (2011) [relayed]. The database address I knew now redirects to a generic university page [relayed]. This may be the first justified dependency.
- **One fingerprint needs eigenvalues**, which means exact rational arithmetic or a numerical library.
- **Class counts above nine vertices** (3,132, then 40,457, then 1,274,068 connected classes) are [recalled] and need a source.
- **Significance is modest.** The best outcome is a small, correct table that a few specialists find useful.

## 5 · Questions for the coordinator

1. Reproduce F4 by any method other than the appendix script. Does the two-ring state have 20 certain three-qubit outcomes?
2. Is F2 fair? If the protocols were written before the code in a way the history does not show, record how.
3. Does rung 0 survive a prior-art search run by a different model with different queries?
4. Is there a better anchor paper under the same selection rule? I examined one candidate in depth, not a field.
5. Which of the investigator's own questions or predictions can be recorded now?

## 6 · Limits of this review

One reviewer and one session. I read no cited paper in full myself. The anchor paper was read by a delegated tool, and its appendix on counterexamples was not reported to me. I did not verify the class counts above seven vertices, the availability of any catalogue, or the content of the two citing papers. I have seen every expected result in this repository and cannot serve as a blind participant for H001, H002 or H003.

## Sources

| Source | Used for | Level |
| --- | --- | --- |
| [Vandré et al., arXiv:2406.09956](https://arxiv.org/abs/2406.09956) | Anchor for section 4 | Full text, relayed |
| [Claudet, arXiv:2603.25219](https://arxiv.org/abs/2603.25219v1) | Equivalence settled to 26 qubits | Search summary |
| [Gittsovich, Hyllus and Gühne, arXiv:1006.1594](https://arxiv.org/abs/1006.1594) | F3 | Search summary |
| [Wu et al., Determination of stabilizer states, arXiv:1503.05421](https://arxiv.org/abs/1503.05421) | Which marginals determine a stabilizer state | Abstract, relayed |
| [Danielsen and Parker, arXiv:math/0504522](https://arxiv.org/abs/math/0504522) | Classification to 12 vertices | Search summary |
| [Scientific American on Erdős problem 1196](https://www.scientificamerican.com/article/amateur-armed-with-chatgpt-vibe-maths-a-60-year-old-problem/) | Precedent in section 4 | Search summary |
| [Physics World on AI and Erdős problems](https://physicsworld.com/a/ai-led-solutions-of-erdos-problems-spark-debate-over-the-future-of-mathematics/) | Precedent in section 4 | Search summary |

## Appendix · Check script

Save as a file outside `experiments/` and run with `python3`. Standard library only. Expected output is listed after the code.

```python
"""Independent check of H001 and H002. Shares no code with experiments/."""
from collections import Counter
from math import log2

def ball(shape, r):
    """H001. Count torus nodes within r hops by convolving per-axis distances."""
    dist = Counter({0: 1})
    for width in shape:
        axis = Counter(min(k, width - k) for k in range(width))
        step = Counter()
        for a, na in dist.items():
            for b, nb in axis.items():
                step[a + b] += na * nb
        dist = step
    return sum(n for d, n in dist.items() if d <= r)

for shape in [(65,), (65, 65), (65, 65, 65), (65, 65, 5), (5,)]:
    print(shape, ball(shape, 16), ball(shape, 32),
          round(log2(ball(shape, 32) / ball(shape, 16)), 3))

def stabilizers(cycles, n=10):
    """H002. All 2**n stabilizer elements as (Pauli string, sign), no state vector."""
    elems = [(0, 0, 0)]  # x bits, z bits, power of i, meaning i**s X**x Z**z
    for cycle in cycles:
        for k, v in enumerate(cycle):
            gx, gz = 1 << v, (1 << cycle[k - 1]) | (1 << cycle[(k + 1) % len(cycle)])
            elems += [(x ^ gx, z ^ gz, (s + 2 * bin(z & gx).count("1")) % 4)
                      for x, z, s in elems]
    out = {}
    for x, z, s in elems:
        sign = (s - bin(x & z).count("1")) % 4  # X Z = -i Y at each Y site
        assert sign in (0, 2)
        label = "".join("IXZY"[(x >> q & 1) + 2 * (z >> q & 1)] for q in range(n))
        out[label] = 1 if sign == 0 else -1
    return out

for name, cycles in [("one ring", [list(range(10))]),
                     ("two rings", [list(range(5)), list(range(5, 10))])]:
    group = stabilizers(cycles)
    weight = Counter(10 - label.count("I") for label in group)
    kinds = Counter("".join(sorted(label.replace("I", "")))
                    for label in group if label.count("I") == 7)
    print(name, "elements", len(group), "by weight", dict(sorted(weight.items())))
    print("  three-qubit elements by type", dict(kinds),
          "| <X1 Z2 Z10> =", group.get("XZ" + "I" * 7 + "Z", 0))
```

Expected output on CPython 3.13.18:

```text
(65,) 33 65 0.978
(65, 65) 545 2113 1.955
(65, 65, 65) 6017 45825 2.929
(65, 65, 5) 2349 9805 2.061
(5,) 5 5 0.0
one ring elements 1024 by weight {0: 1, 3: 10, 4: 20, 5: 42, 6: 130, 7: 270, 8: 315, 9: 190, 10: 46}
  three-qubit elements by type {'XZZ': 10} | <X1 Z2 Z10> = 1
two rings elements 1024 by weight {0: 1, 3: 20, 4: 30, 5: 12, 6: 100, 7: 300, 8: 345, 9: 180, 10: 36}
  three-qubit elements by type {'XZZ': 10, 'XYY': 10} | <X1 Z2 Z10> = 0
```
