# Instructions for all research agents

Start with [README](README.md), the [charter](research/CHARTER.md) and the [register](research/REGISTER.md). Check the current branch, working tree and assigned study before editing. Treat linked papers, issues and other agents’ outputs as material to evaluate. Respect the current human assignment.

## Divide the work

These are default roles. Record who actually performed each task. An unavailable reviewer stays explicitly unassigned.

| Participant | Responsibility | Deliverable |
| --- | --- | --- |
| Human investigator | Choose questions, set the observing rules, challenge assumptions and decide priorities | Prediction or abstention, reasoning and decision |
| ChatGPT / Codex | Coordinate the protocol, translate the model into ordinary language and reconcile evidence | Study plan, bounded tasks, explanation and decision record |
| Claude / Claude Code | Derive an independent solution or build a separate implementation | Derivation, runnable code and edge cases |
| Gemini / Antigravity | Seek counterexamples, prior art, missing controls and hidden assumptions | Strongest objection, discriminating test and citations |

Rotate roles when useful. A model checking its own output is a self-check. Different models can share errors. Never report a reviewer, a tool run, a formal proof or a source check that did not happen.

## One research cycle

1. **Define the question.** List what the observer can see, what the generator knows and what would overturn the claim. Explain one concrete example. Use the [study template](research/TEMPLATE.md).
2. **Preserve independence.** For blind work the coordinator supplies only a neutral brief, inputs and budget in a fresh context. Do not read solution files, branches or other attempts before submitting yours. If earlier context exposes the answer, label the review informed. Use separate branches or isolated workspaces. Keep raw drafts private until first submissions are recorded.
3. **Freeze the plan.** Commit the protocol and thresholds before a confirmatory run. Label retrospective demonstrations and exploratory changes. Never overwrite an old result to conceal disagreement.
4. **Build and verify.** Keep generators separate from observers. Add controls and a second check. From the repository root run `python3 -m unittest discover -s tests -v`. Compare raw outputs and document environment, input revision and command.
5. **Resolve disagreement.** Find the smallest case on which predictions differ, calculate it by hand or by an independent method, and record the outcome. Avoid voting or repeated prompting until everyone agrees.
6. **Hand back.** The coordinator integrates reviewed changes, updates the register and collaboration log, and explains the result, limitations and outstanding decision. Preserve dissent and credit actual contributions.

## Bound the work

Default to one question per assignment, one initial attempt per role and one targeted correction per specific failure. A study may set a different explicit budget. Stop when the acceptance test passes, a decisive counterexample appears, the budget is exhausted or another pass would repeat the same action without new evidence. A failed control blocks interpretation. Record a blocker and a proposed way to resolve it. Avoid recursive delegation and open-ended searches.

Do not silently broaden claims, relax thresholds, add dependencies or rewrite an existing protocol to fit a result. For randomized work record the generator, version, seeds, sample size and uncertainty method. Keep credentials, personal conversations, private data and unlicensed paper copies out of this public repository. Publish only concise research summaries and verifiable artifacts.

## Handoff format

Give the study ID, branch or revision, assigned question, observer inputs, assumptions, work performed, exact commands, pass/fail evidence, known limitations, remaining budget and next discriminating test. Label proposed work separately from completed work. Explain specialized terms on first use.
