---
id: P04
kind: playbook
title: "Stop Criteria"
scenario: S02
books: [B38, B07]
cues: ["when to stop revising", "good enough criteria", "how many review rounds"]
status: untested
---

# Stop Criteria

**English** · [中文](p04-stop-criteria.zh-CN.md)

[All playbooks](INDEX.md) · Problem page: [Many rounds of revision and it still is not finished](../scenarios/s02-review-loops.md)

A way to decide, before and during review, what must be fixed, what is a new request, and when to stop.

## When to use it

- Review rounds keep producing new comments.
- You are unsure whether a result is good enough to ship.
- A reviewing agent keeps finding things.

## When not to use it

- The task is the polishing itself. Then tone and wording are core.
- High-risk work. A round limit does not replace an expert check.

## Template

```text
Before starting
Budget: [time, rounds, or length]
Core, must be right: [..]
Nice to have: [..]

At each review, sort every comment
Defect: breaks a requirement set at the start. Must fix.
New request: thought of after seeing the result. List it; I decide whether to widen the scope.
Optional: better if changed, usable if not.
Each comment needs: where it is, what the effect is, how to verify it.

When the budget is used
No defect left in the core: stop and ship.
A core defect remains: report "not passed". I decide: extend, cut scope, or drop.
Extend only if what is left is all must-have and has no open unknowns.

Never waived by the budget: factual errors, actions beyond permissions, data loss.
```

## Example

This example is made up for illustration.

A comparison table after two rounds. "The title could be better" is optional and does not block. One wrong price is a defect and must be fixed even though the rounds are used up. "Add a column for support policy" is a new request and goes on a list.

## Where it comes from

- [Shape Up](../books/38-shape-up.md), chapters 8 and 14: the circuit breaker, comparing to baseline, scope hammering, when to extend.
- [Good Strategy Bad Strategy](../books/07-good-strategy-bad-strategy.md): changes should serve the diagnosed problem.

## How to tell it is working

Watch whether a core defect slipped through, whether optional comments were treated as must-fix, whether fixes broke something else, and the number of rounds and total time.

This is a practice drawn from the books above and adapted for agents by this repository. It has not been tested in controlled runs.
