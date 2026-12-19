# L001 · What can an observer infer about a graph state from limited measurements?

Literature review, initial pass · 2026-12-19

**Prior exposure.** This is not a fresh context. Earlier in this session I reviewed the Hop Zero repository, recommended this anchor paper, and saw a tool-relayed summary of it. For this report I re-read every source directly from arXiv and used nothing from the repository. My choice of search terms and candidate extensions is informed, not blind.

**Access.** Browsing worked. I read arXiv full texts directly and used search summaries only to locate sources.

## 1 · Verdict: replicate only

- The anchor answers a narrower question than L001. It asks which graph states are the same up to local basis changes, judged by entropy-type summaries. It does not ask what measurements reveal.
- The natural extension is already published: [2] Table 1 counts the classes those summaries cannot separate at 10 and 11 qubits.
- The equivalence question that motivated the anchor is closed up to 26 qubits [3].
- One measurement-relevant candidate remains (section 3b). Its theory dates from 2008–2015. I found no catalogue, which does not show that none exists.

## 2 · Five things that must be kept apart

| Notion | What it contains | Where treated |
| --- | --- | --- |
| Full reduced state on a subset M | Every stabilizer element supported in M, with its Pauli letters and sign ([1] Eq. 17) | [9], [10] |
| Mathematical summary | d_M = \|M\| − cut-rank, i.e. the entropy across the cut ([1] Eqs. 21, 23), and the lists l_k, t_k, T_k built from it | [1], [2], [8] |
| Measurement settings | Which single-qubit bases, on how many copies | [12] |
| Distinguishing a known pair | One Pauli product that is certain for one state and not the other | Elementary; used in [1] Lemma 12 |
| Reconstructing an unknown state | Identify the graph from data alone | [10], [12] |

Assumptions that change the answer:

- **Labels.** Known qubit labels, or classes up to permutation.
- **Local bases.** Known Pauli frame, or arbitrary single-qubit unitaries (LU).
- **Equivalence.** Equality of labelled states, local Clifford (LC), or LU. LC and LU coincide up to 26 qubits [3].
- **Cost.** Marginal size k, number of settings (at most 3^k per subset for tomography), and copies.

A summary is weaker than the reduced state it comes from, and it is not measured directly. The anchor's nine-qubit pair L, R shows this. Their summaries agree on every subset, yet [1] Lemma 12 separates them using the Pauli letters of two four-qubit stabilizers. With known labels and bases, one four-qubit Pauli setting separates L from R. Such pairs are indistinguishable to the summaries, not to an observer.

## 3 · Closest prior results and the remaining difference

**(a) The census.** [2] Sec. VIII and Table 1 count pairs of unlabelled LC classes that share a cut-rank function under some labelling: none below nine qubits, then 1, 3 and 15 at n = 9, 10, 11. All are shown LU-inequivalent. Earlier, [7] Table I reported 2, 8, 78 and 472 "problematic" classes at n = 9 to 12 for a different invariant family.

*Remaining difference:* the cut-rank count at n = 12 does not appear in the works I read. It no longer bears on equivalence [3], and it needs the catalogue of 1,274,068 classes [7].

**(b) The observer version.** [9] defines η(G), the smallest k such that the stabilizer has a generating set of elements acting on at most k qubits, and proves it is the minimal interaction size for a non-degenerate ground state (Theorem 3). Published values are η = 3 for ring and line cluster states and η = 5 for 2D cluster states (Sec. IV B). [10] Theorem 2 shows the reduced states on the supports of n independent generators determine a graph state among all states, and gives a four-qubit example where smaller ones fail. [11] Theorem 2 gives the matching "irreducible k-particle correlation" as a difference of generator counts.

*Remaining difference:* I found no table of η, or of the vector in [11], across the catalogued classes, and no comparison of η with graph quantities such as one plus the smallest maximum degree in the LC class. The theory is settled. What might remain is tabulation and one pattern test.

**(c) Measurement settings.** [12] learns an unknown d-regular graph state from product measurements in two bases with N = O(d log(1/ε) + d² log n) copies. Its open problem is asymptotic optimality, a proof question.

**Named follow-ups.** [3] proves LU = LC up to 26 qubits (Theorem 1). [4] concerns circle graph states and does not cite the anchor in the text I scanned. [5] claims a polynomial-time LU test. It is a single-author preprint from an "agentic scientific research" series, and I did not check its proof.

## 4 · Reproducible benchmark and inputs

**Target.** [1] Table 3 for n = 3 to 9: the combined ratio R equals 1 through eight qubits and 0.998 at nine, with "2 of 440 classes" unseparated (Sec. III.1). Then [2] Table 1 at n = 9 and 10 (1 and 3 pairs).

**Cost.** Each d_M is one binary matrix rank. Nine qubits means 440 classes with 512 subsets each.

**Inputs.**

- *Class representatives.* [1] used the supplementary tables of [7], hosted on L. E. Danielsen's site. The address cited in [2] and [7] redirected to a generic university page on 2026-12-19. The Internet Archive reports a May 2025 snapshot, but its content was blocked from my environment, so this is unverified.
- *Fallback.* Regenerate the classes for n ≤ 9 by enumerating graphs and merging them under local complementation.
- *The pair L, R.* Given only as a figure ([1] Fig. 9), with no edge list in the text.
- *Code.* None found for [1] or [2]. [6] cites a GitHub repository, which returned an access error to my client. [5] has a Zenodo deposit, which I opened.

**Discrepancies a replication would settle.** [1] says r(T₂) is 0.001 "for eight qubits" in the text, while its Table 1 gives 0.02 at eight and 0.001 at nine. [2] Table 1 prints 404 classes at nine qubits where [1] and [7] give 440. I found no erratum.

## 5 · Failure conditions

- **Replication fails** if independently generated classes do not number 1, 1, 2, 4, 11, 26, 101, 440 for n = 2 to 9, or if the unseparated count at nine qubits is not two classes forming one pair. Find the smallest disagreeing case before interpreting anything.
- **Extension (b) is dropped** if a search of works citing [9], [10] and [11] finds a per-class table, or if computed values disagree with η = 3, 3, 5 from [9].

## 6 · Independent verification

- Compute d_M two ways: by matrix rank ([1] Eq. 21) and by counting stabilizer elements supported in M ([1] Eq. 15). They must agree on every subset.
- Confirm that L and R are LC-inequivalent by exhaustive orbit enumeration, not by the algorithm the paper used.
- Rebuild the two stabilizers in Lemma 12 by direct multiplication.

## 7 · One decision for the human investigator

Which observer does L001 mean?

- **A · Unknown local bases.** This is the anchor's setting. Replicate, record, stop.
- **B · Known labels and bases, all k-qubit reduced states.** This is the η question in 3b. It is closest to L001, and its novelty is unestablished.
- **C · Counted settings and copies.** This is [12]. It is a theory problem.

I recommend A as calibration, then B only if its prior-art gate passes.

## 8 · Search log (all 2026-12-19)

| Database | Query or action | Outcome |
| --- | --- | --- |
| arXiv | Direct download of the named papers and [2], [6] | Read as listed in references |
| arXiv | Backward citations from [1] refs. 14, 18, 22, 32, 33 and [2] refs. 22, 41, 42 | Led to [7], [8] and the database address |
| Web search | "same cut-rank function" not locally equivalent, Petersen | Secondary report of a Petersen-graph counterexample attributed to Fon-Der-Flaass (1996), in N. Claudet's thesis, arXiv:2511.22271, p. 8. Primary source not accessed |
| Web search | Graph states, uniquely determined, k-body marginals; learning with product measurements | Led to [10], [12]; no class table found |
| Web search | Minimal generator weight, η, irreducible correlations, all LC classes | Led to [9], [11]; no class table found |
| Web search | Code for marginal invariants; erratum on Phys. Rev. A 111, 052449 | Neither found |
| Internet Archive API | Danielsen database address | Snapshot reported; content blocked |
| Screened, not used | arXiv:1601.01630, 2410.12487, 1802.00783, 0904.3551 | No per-class η table in the parts scanned |

An unsuccessful search here means only that these queries, on this date, did not find the item.

## References and review level

| # | Work | Level of review |
| --- | --- | --- |
| 1 | Vandré, de Jong, Hahn, Burchardt, Gühne, Pappa, [arXiv:2406.09956v2](https://arxiv.org/abs/2406.09956), Phys. Rev. A 111, 052449 (2025) | Full text, including Appendices A–C |
| 2 | Burchardt, de Jong, Vandré, [arXiv:2410.03961v2](https://arxiv.org/abs/2410.03961) | Partial full text: Secs. I, II.4, III (Example 7), VII.1, VIII, Table 1, IX |
| 3 | Claudet, [arXiv:2603.25219v2](https://arxiv.org/abs/2603.25219) | Abstract, introduction, Theorem 1; proof not read |
| 4 | Hahn, McCarty, Poulsen Nautrup, Claudet, [arXiv:2603.08847v2](https://arxiv.org/abs/2603.08847) | Abstract and keyword scan |
| 5 | Zhang, [arXiv:2610.00527v2](https://arxiv.org/abs/2610.00527); deposit [doi:10.5281/zenodo.23032999](https://zenodo.org/records/23032999) | Abstract, keyword scan, provenance statement; deposit page opened |
| 6 | Claudet, Perdrix, [arXiv:2502.06566](https://arxiv.org/abs/2502.06566) | Sec. 4 statement (LU = LC up to 19 qubits) and conclusion |
| 7 | Cabello, Danielsen, López-Tarrida, Portillo, [arXiv:1011.5464](https://arxiv.org/abs/1011.5464), Phys. Rev. A 83, 042314 (2011) | Sec. II, Table I, ref. 15; supplementary data inaccessible |
| 8 | Hein, Eisert, Briegel, [arXiv:quant-ph/0307130](https://arxiv.org/abs/quant-ph/0307130), Phys. Rev. A 69, 062311 (2004) | Keyword scan: Schmidt-rank lists for graphs up to seven vertices |
| 9 | Van den Nest, Luttmer, Dür, Briegel, [arXiv:quant-ph/0612186](https://arxiv.org/abs/quant-ph/0612186), Phys. Rev. A 77, 012301 (2008) | Abstract, definitions, Theorem 3, Sec. IV B examples |
| 10 | Wu, Yang, Wang, Wen, Qin, Gao, [arXiv:1503.05421](https://arxiv.org/abs/1503.05421), Phys. Rev. A 92, 012305 (2015) | Abstract, Theorem 2, Corollary, four-qubit example |
| 11 | Zhou, [arXiv:0803.2747](https://arxiv.org/abs/0803.2747), Phys. Rev. Lett. 101, 180505 (2008) | Abstract, Theorem 2 |
| 12 | Ouyang, Tomamichel, [arXiv:2205.06432](https://arxiv.org/abs/2205.06432), IEEE ISIT 2022 | Abstract, introduction, measurement setting |
