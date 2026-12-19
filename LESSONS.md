# An engineer’s route into geometry

## 1 · Count destinations, not packets

Imagine a flood routed with a hop limit. Each router has an opaque ID. You can deduplicate replies but cannot see an address prefix, link direction, cable length or map. Include yourself at hop zero. Assume reliable delivery and equal hop cost.

On a long line you reach two new routers per hop. On a square grid the first four shells add 4, 8, 12 and 16 routers. The count within four hops is 41. Try drawing the diamond and counting by row.

**Why double the radius?** Stretch a large square to twice its width and twice its height. The area grows by four. Double all sides of a cube and the volume grows by eight. For large regular grids the same idea works with hop balls. A logarithm here just asks how many doublings occurred.

| When the hop limit doubles, the population grows by about… | Inferred growth dimension |
| --- | ---: |
| ×1 | 0 |
| ×2 | 1 |
| ×4 | 2 |
| ×8 | 3 |

Call the count within r hops V(r). Our estimate is log₂(V(2r)/V(r)). A fractional answer can come from a small sample radius or a short loop in the network. It need not be a fundamental property of space.

**Try it.** Both networks below have six neighbors per node. Which one has a short loop around an entire axis?

| Hop budget | A | B |
| ---: | ---: | ---: |
| 1 | 7 | 7 |
| 2 | 25 | 25 |
| 4 | 129 | 117 |
| 8 | 833 | 541 |
| 16 | 6,017 | 2,349 |
| 32 | 45,825 | 9,805 |

<details>
<summary>Check your reasoning</summary>

B grows by a factor of 4.17 on the final doubling. Its third axis has only five positions, so you have seen every layer after two hops. A grows by a factor of 7.62. It still has room along all three axes. The generator tells us why this happened. The table alone would not prove that a short axis was the only possible cause.

</details>

## 2 · What pairwise monitoring misses

Take two independent fair bits A and B. Set C = A XOR B.

| A | B | C | A XOR B XOR C |
| --- | --- | --- | --- |
| 0 | 0 | 0 | 0 |
| 0 | 1 | 1 | 0 |
| 1 | 0 | 1 | 0 |
| 1 | 1 | 0 | 0 |

Pick any two columns among A, B and C. You see all four bit pairs equally often. Knowing both inputs together determines the third bit perfectly. This example is classical. It teaches why apparently independent pairs can hide a rule.

In H002, X and Z name different ways to measure a qubit. Each measurement yields a sign, which we convert into a bit. We measure X on node 1 and Z on 2 and 10 on the same copy. Across fresh copies, an odd result rules out the ideal single ring. An even result alone leaves both possible.

**Exercise.** If the system really is the two-ring state, how often would ten independent trials all come back even?

<details>
<summary>Check your answer</summary>

One chance in 1,024. That is the probability of these observations assuming two rings. To convert it into the probability of two rings given the observations, you would also need prior odds and a model of possible errors.

</details>

## Next skills, learned as needed

1. **Graph distance and ambiguity.** [Try the next problem](research/NEXT.md). Explain the difference between observing the same counts and observing the same links.
2. **Vectors and matrices.** Read one H002 pair matrix as a table. Learn why its off-diagonal entries matter before interpreting measurement probabilities.
3. **Information theory.** Compute the entropy of a fair bit and the XOR table. Then compare classical and quantum mutual information.
4. **Geometry.** Learn how a distance matrix can fail to fit a flat space. Only then tackle the assumptions of [Space from Hilbert Space](research/sources.md).

A useful check at each step is to predict one result before looking at the output and explain one observation that would change your mind.
