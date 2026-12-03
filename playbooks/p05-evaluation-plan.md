---
id: P05
kind: playbook
title: "Evaluation Plan"
scenario: S04
books: [B30, B20, B35, B18, B39]
cues: ["evaluation plan", "compare two prompts", "test whether a setup works"]
status: untested
---

# Evaluation Plan

**English** · [中文](p05-evaluation-plan.zh-CN.md)

[All playbooks](INDEX.md) · Problem page: [Several models agree, and I still cannot tell if it is right](../scenarios/s04-decisions-and-evaluation.md)

A one-page plan to fill in before you judge an agent, a prompt or a workflow, so that one good or bad result does not decide for you.

## When to use it

- You are about to adopt, drop or change a way of working with agents.
- You are comparing two prompts, models or setups.
- Several models agree and you are still unsure.

## When not to use it

- A one-off task you will not repeat.
- Tasks too different to compare. Describe what you saw and do not compute a rate.
- A plain factual error. Fix it; no plan is needed.

## Template

```text
Before running
What I expect, and why: [..]
It passes if: [criteria set now]
What I know / do not know: [..]
What would change my mind: [..]

Comparison
The one thing that differs: [..]
Same for both: materials, tools, criteria.
Runs per option: [3 or more]
My own rough answer, written before looking: [..]

Record for each run
Result against the criteria / invented facts / actions beyond permissions / cost / anything surprising.
Keep the failures.

Deciding
Decide after [n] runs, not after the first.
A factual error is fixed at once, whatever the plan says.
A model's stated confidence is not a probability.
```

## Example

This example is made up for illustration.

Two ways of briefing a research task. The one thing that differs is the brief. Both get the same three documents, and each is run three times in fresh sessions. The criteria, written first: no invented facts, unknowns marked, nothing outside the scope. One brief passes three of three and the other one of three. You adopt the first and note that three runs is a small sample.

## Where it comes from

- [Thinking in Bets](../books/30-thinking-in-bets.md): judge the decision separately from the outcome.
- [Thinking, Fast and Slow](../books/20-thinking-fast-and-slow.md): what you see is all there is; anchoring.
- [Influence](../books/35-influence.md): authority and social proof.
- [The Lean Startup](../books/18-the-lean-startup.md): a series of experiments.
- [Sprint](../books/39-sprint.md): test with real people from outside.

## How to tell it is working

Look back after a month: could you explain each decision from what you wrote beforehand, and how often did a single result reverse your view.

This is a practice drawn from the books above and adapted for agents by this repository. It has not been tested in controlled runs.
