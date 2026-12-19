# Experiment notebook · 2026-12-18

[Protocols as committed before the runs](https://github.com/noshonw-spec/hop-zero/tree/7321fc8bf2d92130622bcbfb713f6ed65bbda75e/research) · [Code and archived results](https://github.com/noshonw-spec/hop-zero/tree/cd4f5e5534572f17ea1f891949da4063f4f83f75/experiments)

Both studies ran locally on Linux x86-64, CPython 3.12.16, standard library only. The calculations are deterministic. There is no sampling error or seed. The choice of models and measurement scale still affects the conclusions. The authoring assistant implemented and checked both runs. The [informed review](../research/reviews/2026-12-19-claude-code.md) subsequently supplied separate calculations using distance histograms and stabilizers.

## H001 · Counting hops

[Procedure](../research/H001.md) · [Implementation](growth.py) · [All scales](results/H001.csv)

| Grid lengths | Within 16 hops | Within 32 hops | Growth estimate | Target |
| --- | ---: | ---: | ---: | ---: |
| 65 | 33 | 65 | 0.978 | 1 |
| 65 × 65 | 545 | 2,113 | 1.955 | 2 |
| 65 × 65 × 65 | 6,017 | 45,825 | 2.929 | 3 |
| 65 × 65 × 5 | 2,349 | 9,805 | 2.061 | 2 |
| 5 | 5 | 5 | 0.000 | 0 |

All targets passed. The first four errors are below 0.15. The small ring saturates exactly. An independent counting formula matched breadth-first search at each radius from 0 through 32 on the four large grids. The tests also check repeated visits, isolated components and labels without coordinates.

The two six-link grids first differ in cumulative count at **three** hops. The thin grid can only reach five distinct layers along its short axis. More hops mostly extend the search in the two remaining directions. On any finite connected network, sufficiently long searches eventually count every node and give zero further growth.

## H002 · One ring or two?

[Procedure](../research/H002.md) · [Implementation](rings.py) · [Nonzero XZZ triples](results/H002.json)

| Preparation | Pairs equal to I/4 | XZZ tests | Always even | Chance of even parity for X₁ Z₂ Z₁₀ |
| --- | ---: | ---: | ---: | ---: |
| One ten-node ring | 45/45 | 360 | 10 | 100% |
| Two five-node rings | 45/45 | 360 | 10 | 50% |

All remaining XZZ expectations were zero. In the JSON each triple lists the X site first, then both Z sites. Labels run from 1 to 10. The code uses zero-based indices internally.

The pair calculation sums outer products over the unobserved eight bits. Each diagonal sum was 256, each off-diagonal sum zero, with common denominator 1,024. Each pair therefore has the state of two independent, perfectly random qubits. A separate control containing an isolated edge produced a non-mixed pair as expected.

**Why parity works.** Flipping bit 1 changes its amplitude sign once for each neighboring bit set to 1. In the ten-node ring the Z measurements on 2 and 10 supply exactly the same signs, so the factors cancel. In the two-ring case the true neighbors are 2 and 5. The remaining factor depends on bits 5 and 10, and the two signs occur equally often. The tests also check that every pair has distinct nonempty neighbor sets outside the pair, the binary cut-rank check for these graph states.

The universal pair-sufficiency claim fails on these examples. This says nothing yet about which measurements are physically accessible to an observer inside a universe.

## H002 follow-up · What the original measurement choice hid

[Reviewer’s derivation](../research/reviews/2026-12-19-claude-code.md) · [Direct calculation](pauli_triples.py) · [Nonzero expectations](results/H002-pauli.csv) · [Checks](../tests/test_pauli_triples.py)

The original scan chose one X and two Z axes. Fable used a different method, enumerating the products of the state's stabilizers, and found additional correlations. We checked that observation directly using the original amplitudes. This is a retrospective check with a known target.

For each state we examined all 120 sets of three distinct sites and all 27 assignments of X, Y and Z on each set. Each row below counts measurements whose **product** is certain. Individual outcomes still vary. The types group permutations of the axes.

| Preparation | XZZ type | XYY type | Other types | Total out of 3,240 |
| --- | ---: | ---: | ---: | ---: |
| One ring | 10 | 0 | 0 | 10 |
| Two rings | 10 | 10 | 0 | 20 |

Every nonzero product expectation was +1. For X₁Y₃Y₄ an odd parity rules out the ideal two-ring state, while X₁Z₂Z₁₀ can rule out the ideal single ring. These tests presume known labels and axes. They do not generalize automatically to unknown local bases.

The direct check uses Y = iXZ. Each Y flips its bit and contributes a phase. Two Y factors supply a minus sign. An odd number gives zero expectation on these real states. The CSV omits zeros and gives axes in ascending site order. The tests also compare all 360 XZZ values per state with H002 and include a separate negative-sign control.

## Reproduce without changing the archive

Run in the repository root at the current revision. The original code revision above predates the follow-up.

```sh
python3 --version
python3 -m unittest discover -s tests -v
python3 -m experiments.growth | diff -u experiments/results/H001.csv -
python3 -m experiments.rings | diff -u experiments/results/H002.json -
python3 -m experiments.pauli_triples | diff -u experiments/results/H002-pauli.csv -
```

All three diffs should be empty. Report deviations with the commit, environment and first differing row. A rerun uses our code. An independent replication starts from the protocol and derives its own implementation.
