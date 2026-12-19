# Hop Zero

**What can you learn about a system when you can only observe a few parts at a time?**

Hop Zero studies limited observations in networks and quantum states. We also study how a human investigator can lead several AI collaborators, compare their evidence and improve the way they work together. The long-term physics question is whether relationships like these could help explain the emergence of space.

**Current work · [Two independent literature reviews](research/literature/README.md).** Can we reproduce a useful published result and identify a small extension that others have missed? No new finding is claimed. See the [review decisions](research/reviews/README.md) and [three ways to succeed](research/CHARTER.md).

## Try the observer’s problem

Imagine two networks. In both, you can reach seven nodes within one hop, counting yourself, and 25 within two. Give yourself 32 hops. In one you can reach 45,825 nodes. In the other you can reach just 9,805. What changed?

[Work through the first lesson](LESSONS.md) · [Inspect the results](experiments/README.md) · [Try the six-router exercise](research/NEXT.md)

## Run the experiments

From the repo root, use Python 3.10 or newer. The experiments use only the standard library. No downloads, credentials, model access or GPU are needed after cloning.

```sh
python3 -m experiments.growth
python3 -m experiments.rings
python3 -m experiments.pauli_triples
python3 -m unittest discover -s tests -v
```

The first three commands print network counts, quantum predictions and the wider three-qubit scan. The tests compare all three with the archives and check the mathematics separately.

## What we know so far

| Study | Observation | Limit |
| --- | --- | --- |
| [H001 · Counting hops](research/H001.md) | Two grids with six links per node give growth dimensions of 2.93 and 2.06 at the same scale. | We supplied the grids. Recovering a dimension does not explain how space arises. |
| [H002 · One ring or two?](research/H002.md) | Every two-qubit state matches across two different preparations. Three outcomes together distinguish them statistically. | These are ideal states with known measurement axes. A preparation graph need not be a map of physical space. |

Both studies calibrate against known mathematics. In a follow-up to Fable’s review, we checked all 3,240 three-site Pauli measurements per state. Ten have a fixed product in the single ring and twenty in the two rings. [See how changing the measurement revealed the difference](experiments/README.md).

## How to participate

- **Explore the science.** Read the [research charter](research/CHARTER.md) and [reading ledger](research/sources.md).
- **Propose a test.** See [how to contribute](CONTRIBUTING.md), the [study template](research/TEMPLATE.md) and [research register](research/REGISTER.md).
- **Coordinate models.** Start with [AGENTS.md](AGENTS.md). Track the human and AI contributions in the [collaboration log](research/COLLABORATION.md).

## Reuse

The [MIT License](LICENSE) covers code. [CC BY 4.0](LICENSE-CC-BY-4.0.txt) covers original research and teaching materials. See [scope and attribution](LICENSING.md) for mixed files, data and examples.
