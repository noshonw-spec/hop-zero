# H003 · Could two networks look identical from every router?

**Proposed. No search has been run for this study.** This is a small test of our research process and an exercise in graph inference. A familiar mathematical example is a valid outcome.

Imagine each router hands you a row of numbers. The first number is one, the router itself. The next is its cumulative reach within one hop, then within two, and so on. You get all rows, including duplicates. You never get the names of the reachable routers.

**Before reading a solution**, make a prediction. Could two genuinely different wiring diagrams give you exactly the same stack of rows? Which extra piece of telemetry would you request if you had one more query?

## Proposed protocol

- Consider simple, connected, undirected graphs with 1 through 6 vertices. Every node in a given graph must have the same degree. Each link costs one hop.
- For each origin record the number of distinct vertices within each radius from 0 through n−1. Sort the rows as a multiset. Compare graphs with the same n. A different drawing or renaming of vertices does not count as different wiring.
- Test the claim that matching profiles imply an isomorphism throughout this finite class. One certified pair of non-isomorphic graphs with matching profiles rejects it. An exhaustive verified search without a pair supports it only for this range.
- A witness must include both edge lists, all rows and a property preserved by every renaming that differs between the graphs. A minimality claim also requires a complete check at every smaller size.
- Controls include a relabeled cycle as a positive match and a four-cycle versus the complete four-node graph as a negative match. Verify the counts by a second method. Test connectivity and regularity directly.
- Enumerate at most 33,867 labeled candidates across all six sizes (sum of 2 raised to the number of possible edges at each size). Stop at the first certified witness unless testing minimality. One enumeration and one independent verification pass. If the verifier disagrees, archive the smallest conflict and mark the result unresolved.

## First session

1. Record the human prediction, reasoning and proposed extra measurement before revealing any machine solution. If the human chooses to abstain, record that instead.
2. Give separate fresh sessions only the question and protocol. Ask one to construct an example or proof by reasoning, another to outline exhaustive verification. Save their initial answers separately before comparison.
3. Freeze any protocol changes in a commit before running the search. Report the result, rejected alternatives, and whether the human’s extra query helps. If selected after the outcome, label the query exploratory.

The observer has an unusually powerful global view of counts. Access to a named destination list would change the question, since the radius-one lists would already give the links.
