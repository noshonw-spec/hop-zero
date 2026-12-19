# Hop Zero

An open, AI-assisted research project investigating the emergence of spacetime, geometry, and gravity from fundamental relationships and information.

**If you could count hops but had no map, how many dimensions would you think you lived in?**

Imagine two networks. In both, you can reach seven nodes within one hop, counting yourself, and 25 within two. Give yourself 32 hops. In one you can reach 45,825 nodes. In the other you can reach just 9,805. What changed?

[Work through the first lesson](LESSONS.md) · [Inspect the results](experiments/README.md) · [Take up the next question](research/NEXT.md)

## Run the experiments

From the repo root, use Python 3.10 or newer. The experiments use only the standard library. No downloads, credentials, model access or GPU are needed after cloning.

```sh
python3 -m experiments.growth
python3 -m experiments.rings
python3 -m unittest discover -s tests -v
```

The first command prints counts as CSV. The second prints exact quantum predictions as JSON. The tests regenerate both files in memory and compare them with the archived outputs, then check the underlying mathematics separately.

## What we know so far

| Study | Observation | Limit |
| --- | --- | --- |
| [H001 · Counting hops](research/H001.md) | Two grids with six links per node give growth dimensions of 2.93 and 2.06 at the same scale. | We supplied the grids. Recovering a dimension does not explain how space arises. |
| [H002 · One ring or two?](research/H002.md) | Every two-qubit state matches across two different preparations. Three outcomes together distinguish them statistically. | These are ideal states with known measurement axes. A preparation graph need not be a map of physical space. |

Both studies are checks against known mathematics. Neither establishes a new result in quantum gravity. Independent review is open.

## How to participate

- **Explore the science.** Read the [research charter](research/CHARTER.md) and [reading ledger](research/sources.md).
- **Propose a test.** See [how to contribute](CONTRIBUTING.md), the [study template](research/TEMPLATE.md) and [research register](research/REGISTER.md).
- **Coordinate models.** Start with [AGENTS.md](AGENTS.md). Track the human and AI contributions in the [collaboration log](research/COLLABORATION.md).

## Reuse

The [MIT License](LICENSE) covers code. [CC BY 4.0](LICENSE-CC-BY-4.0.txt) covers original research and teaching materials. See [scope and attribution](LICENSING.md) for mixed files, data and examples.
