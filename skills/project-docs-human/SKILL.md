---
name: project-docs-human
description: >-
  Write, update, and review human-facing project explanations, guides, design,
  specifications, and status. Use when people need to understand the project,
  complete an operation, or assess a decision; AI can use the same documents.
---

# Write Project Documentation for People

Read the [shared conventions](../project-docs/references/conventions.md).

- Identify what the reader needs to understand or do. Ask only when missing information materially changes the result.
- Classify the document by the reader's task: learn by doing (tutorial), complete a task (how-to), look up facts (reference), or understand a topic and its rationale (explanation). Choose the structure for that task. Keep each document focused on one mode, splitting or linking when that makes the material easier to use.
- Lead with a brief conclusion, outcome, key change, or action so readers can grasp the main point on a skim.
- Extract parallel findings, conditions, problems, or recommendations into scannable bullets. Choose the number of items to suit the content, without a fixed count. Each item should make one point, starting with a concise takeaway and adding only the explanation or evidence it needs. Use numbered lists for ordered steps.
- Add a short explanatory paragraph after the key points when it helps connect causes, relationships, or context. Keep each paragraph focused on one main point and add information rather than repeating the list.
- Use plain language, explain necessary terms, and connect technical details to their implications. Remove repetition and irrelevant background while preserving essential context, conditions, evidence, and limitations.
- When revising, simplify and reorganize the body itself; add an overview or reading guide only when navigation still needs one.
- Explain responsibilities and relationships in design documents. Verify claims about current behavior against code, tests, configuration, and authoritative documents. Support design rationale with accepted decisions or original change records, such as the introducing commit or PR discussion, when available. Mark interpretations of implementation as inferences, and say when the record does not establish the rationale.
- Provide usable steps and expected results in guides. For runnable procedures, check commands, options, and expected results against project scripts, configuration, or CLI help. Run them when safe in the available environment, and state when you could not verify a run.
- Summarize current status through verified milestones, outcomes, and meaningful blockers. Keep task execution detail in working records.

Check changed claims, examples, and links against their sources. Update the relevant entry point if navigation changes, and report important facts that remain unverified.

## Example

Fictional report section; adapt the structure and number of points to the content.

```markdown
**The trial improved matching accuracy, with slower responses.**

- **Accuracy:** Correct matches rose from 8/10 to 9/10 on the same test set.
- **Speed:** Average response time rose from one to two seconds.

The new flow performs an extra lookup, which explains the delay. Before adopting it, decide whether the accuracy gain justifies the extra wait.
```
