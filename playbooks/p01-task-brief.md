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
Used for: [the decision or next step this result feeds]
Done looks like: [what exists when this is finished, and how I will check it]
Out of scope: [what not to touch or do]
Budget: [time, length, or number of options]
Materials: [files or links to use; say so if only these may be used]
Unknowns: mark anything the materials do not cover as unknown. Do not guess.
Stop and ask me when: goals conflict, key material is missing, or something is beyond these permissions.
Before you start: restate the problem, the done state and the out-of-scope items in your own words.
```

## Add the lines this kind of task needs

The template above is the part every task shares. Add the lines for the kind of task, and delete any that do not apply.

| Kind of task | Add these lines |
|---|---|
| Research or analysis, such as a competitor analysis, a market scan or a literature review | What to compare: which items, on which dimensions. Time window and region. Which sources are allowed. Every factual claim carries a link and the date it was opened. Each statement is labeled verified, inferred or unknown. Output order: conclusion, comparison table, findings per item, open questions |
| Summarizing or rewriting source material, such as release notes from a changelog, meeting notes or a digest of interviews | Which items go in and which stay out. What to do with an item that is unclear: list it separately, do not guess. Every line traceable to its source item. What a person must look at before it goes out, such as breaking changes or anything about security or money. Reader, format and length |
| Writing | Who reads it, and what they should do afterwards. Length and tone. What must not be claimed. One piece you consider good, as a reference |
| Code | Where the change goes. The command that runs the tests. What must not change: public interfaces, dependencies, unrelated files. What to hand back: test output, and how to see it working |
| Data work | Source tables and what each field means. Date range. How to treat missing and duplicate rows. A known total the result has to reconcile with |
| Anything that sends, publishes, buys or deletes | Add the [Permission Matrix](p02-permission-matrix.md) |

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

A research task, with the extra lines added. Also made up:

```text
Task: compare our product with [competitor A], [B] and [C].
Problem to solve: we do not know where we lose deals on price and packaging.
Used for: deciding whether to change our pricing tiers next quarter.
Done looks like: a two-page report I can check claim by claim. Conclusion first, then one table (rows: the three competitors and us; columns: the dimensions below), then three to five findings per competitor, then open questions.
What to compare: pricing and packaging, target customer, key features, positioning, recent launches. [Region], last 12 months.
Out of scope: technical teardown, legal analysis, contacting the companies, signing up under a false identity.
Budget: two pages plus a source list.
Materials: public sources only, such as pricing pages, docs, changelogs, review sites and filings.
Sources: every factual claim has a link and the date you opened it. Label each statement verified, inferred or unknown.
Unknowns: if a price is not public, write unknown. Do not estimate.
Stop and ask me when: a competitor on the list has changed its product line, or sources contradict each other on something that would change the conclusion.
Before you start: restate the decision this feeds, and send me the outline. Write the full report after I reply.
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
