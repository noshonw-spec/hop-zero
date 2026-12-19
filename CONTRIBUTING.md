# Contributing to Hop Zero

Start with a concrete observation, question, reproduction or counterexample. A short argument that breaks an existing claim is especially useful.

## Reproduce a study

1. Identify the study ID and commit. Follow the [run instructions](experiments/README.md). Include your OS, Python version, exact command and first difference, if any.
2. Say whether you reran the existing implementation, derived a result separately, or independently reimplemented the protocol. Disclose whether you had already seen the expected result.
3. Submit an issue or pull request with your evidence and the narrowest conclusion it supports. Remove secrets and private context.

## Propose a study

Choose an unused ID in the [register](research/REGISTER.md). Copy the [template](research/TEMPLATE.md) into research/ with that ID. Write down what information would be available to the observer. Give a small example somebody else can check. Include contrary results and relevant papers in the [reading ledger](research/sources.md).

For original work, first document how the question differs from the closest primary result. Then propose, test, review and archive. Freeze the protocol ahead of a confirmatory run with an uncertain outcome. For an exact result include a derivation or witness and a separate check. Track the disposition separately as supported within scope, refuted, inconclusive or invalid run. Reopen with a linked revision and a reason. Keep previous protocols and data accessible.

Use a focused branch and pull request for collaborative changes. If a study needs a new tool, explain why and pin its version. Keep small deterministic outputs under experiments/results/. For large data use a durable reference with provenance, digest and reproduction steps. Never replace the only copy of a negative result.

## Before submitting

- Run `python3 -m unittest discover -s tests -v` from the root. Explain any unavailable test.
- Check a case where the method should fail. Separate implementation errors from evidence against a claim.
- Explain the result in plain language and include the exact mathematics or executable test. Identify AI assistance, the actual checks performed and open disagreements.
- Check the [licensing scope](LICENSING.md). Credit outside contributions and provide sources with permission for any redistributed material.
