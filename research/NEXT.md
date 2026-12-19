# H003 · Could two networks look identical from every router?

**Learning exercise.** This question is no longer a blind study. The [original search plan](https://github.com/noshonw-spec/hop-zero/blob/ae090f4543d9b6ee68672c452146df8f867cf344/research/NEXT.md) is preserved for context. The active research question is [L001](literature/README.md).

Every router reports a row of counts. The first number is one, the router itself. The next is its cumulative reach within one hop, then two hops and so on. You receive all the rows, including duplicates. You never get the names of the reachable routers.

Draw six routers. Give each exactly three distinct neighbors. Use undirected links and keep the network connected. Can you draw two different networks that produce the same reports? A change of names or layout does not count.

**Engineering question.** If you could add one yes/no field to each report, what would you ask? Try a proposal before opening the example. An answer after seeing the solution is useful practice, too.

<details>
<summary>Check one construction by hand</summary>

Draw two triangles and connect corresponding corners. Then draw two sets of three routers and connect every router in one set to all three in the other, with no links inside either set.

Both drawings give every router three immediate neighbors. Both reach the remaining two routers in two hops. Each therefore reports 1, 4, 6, 6, 6, 6. This is the diameter-two observation in Neon's review.

Ask whether any two immediate neighbors are directly linked. Every router in the first network says yes. Every router in the second says no. Renaming the nodes cannot change this property.

That one bit separates this pair. What extra information did the router need to collect to report it? A one-bit reply can require more than one bit of work.

</details>
