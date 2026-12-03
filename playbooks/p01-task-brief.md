---
id: P01
kind: playbook
title: "Task Brief"
scenario: S01
books: [B38, B04, B07, B06, B16]
cues: ["task brief template", "how to brief an agent", "a prompt for delegating a task"]
status: untested
---

# Task Brief

**English** · [中文](p01-task-brief.zh-CN.md)

[All playbooks](INDEX.md) · Problem page: [The task I handed off went off course](../scenarios/s01-delegation-drift.md)

A short brief to write before handing a task to an agent. It says what problem to solve, what done looks like, what is out of scope, and when to stop and ask.

## When to use it

- The task takes more than a few minutes and you will not watch it.
- A previous hand-off drifted or needed re-explaining.
- More than one agent or session will touch the work.

## When not to use it

- A one-line edit or a quick question. Writing the brief costs more than the task.
- Open exploration where you cannot yet say what done looks like. Set a learning goal for this round and leave the final answer open.

## Template

```text
Task: [one sentence]
Problem to solve: [what is going wrong now, and for whom]
Done looks like: [what exists when this is finished, and how I will check it]
Out of scope: [what not to touch or do]
Budget: [time, length, or number of options]
Materials: [files or links to use; say so if only these may be used]
Unknowns: mark anything the materials do not cover as unknown. Do not guess.
Stop and ask me when: goals conflict, key material is missing, or something is beyond these permissions.
Before you start: restate the problem, the done state and the out-of-scope items in your own words.
```

## Example

This example is made up for illustration.

```text
Task: shortlist project tools for our team.
Problem to solve: a team of 5 needs a tool that exports CSV, for under 30 dollars a month.
Done looks like: a comparison table and one conditional recommendation I can check against the materials.
Out of scope: buying anything, contacting vendors.
Budget: one page.
Materials: the three product sheets attached. Use only these.
Unknowns: mark missing fields as unknown.
Stop and ask me when: an unknown would change the recommendation.
```

## Where it comes from

- [Shape Up](../books/38-shape-up.md), chapters 2 and 3: narrow the problem, set the appetite, hand over work that is rough and bounded.
- [Working Backwards](../books/04-working-backwards.md): describe the finished result first.
- [Good Strategy Bad Strategy](../books/07-good-strategy-bad-strategy.md): a broad goal contains no diagnosis.
- [Inspired](../books/06-inspired.md): give the problem, not a feature list.
- [Never Split the Difference](../books/16-never-split-the-difference.md): have the other side play it back.

## How to tell it is working

Compare a few tasks before and after: how much output is out of scope, whether anything essential is missing, how often you re-explain the goal, total time. If briefs get longer and results do not get better, cut the brief.

This is a practice drawn from the books above and adapted for agents by this repository. It has not been tested in controlled runs.
