---
id: S02
kind: scenario
title: "Many rounds of revision and it still is not finished"
playbook: P04
books: [B38, B07]
cues: ["it never ends", "endless revisions", "one more round", "when is it good enough", "I keep finding things to fix", "the reviewer keeps flagging things", "I can't ship it"]
status: untested
---

# Many rounds of revision and it still is not finished

**English** · [中文](s02-review-loops.zh-CN.md)

[All problems](INDEX.md) · Tool for this problem: [Stop Criteria](../playbooks/p04-stop-criteria.md)

Agents produce quickly, so checking and revising become the main load. Sometimes a serious problem slips through. Sometimes every round brings new small comments and the task never ends.

## Tell which kind it is

Put each comment in one of three groups:

- Defect: it breaks a requirement that was set at the start. An amount is wrong. A source is invented.
- New request: something you only thought of after seeing the result.
- Optional improvement: better if changed, usable if not.

Only the first group must be fixed. List the second separately and decide whether to widen the scope. The third depends on what this task is worth.

If the task itself is polishing copy, then title and tone are core requirements and are not optional. Sort comments against what this task asked for at the start.

## What you can do

Shape Up decides first how much a piece of work is worth, and by default gives no extension when time runs out. The comparison is with what you had before. An imagined perfect version is the wrong yardstick. Cutting scope means sorting core from peripheral, and quality stays where it was.

For each comment, write three things: where it is, what the effect is, and how to verify it really is a problem. A comment whose effect you cannot state usually belongs in the third group.

One thing does not bend: running out of budget is not a pass. If an important defect is still there at the round limit, say plainly that it did not pass, and decide what happens next. Rare problems with serious consequences, such as data loss or acting beyond permissions, are not downgraded because they are rare.

A block you can give a reviewing agent as it is:

```text
Review the actual output against the goal that was agreed. For each comment, give the exact location,
the effect, and how to reproduce or verify it. Sort comments into defects, new requests and optional improvements.
After a fix, check that the original problem is solved and nothing new was broken.
If the budget runs out with a key defect remaining, report that it did not pass and say who needs to decide.
Do not treat the number of rounds as evidence that it passed.
```

## Example

This example is made up for illustration.

A comparison table. The title could look better: optional improvement, and it should not block delivery. One product's price is wrong: a defect, and it cannot ship even though the last round is over. After reading the table you think of adding a column for after-sales policy: a new request, noted down and decided separately.

## What others have seen

**Benjamin Mann**, co-founder of Anthropic ([00:18:36](https://github.com/ChatPRD/lennys-podcast-transcripts/blob/main/episodes/benjamin-mann/transcript.md)): people who use Claude Code well ask for the ambitious change, and when it fails they start over and ask again. He says the success rate of a clean restart is much higher than that of pushing on with the attempt that did not work.

**Farhan Thawar**, head of engineering at Shopify ([00:23:12](https://github.com/ChatPRD/lennys-podcast-transcripts/blob/main/episodes/farhan-thawar/transcript.md)), talking about people: Shopify's CEO and CTO used to pair-program against a one-hour timer. If the feature was not finished, they deleted the code, kept the tests, and started again, on the view that running over meant the design was wrong. The same three parts work with an agent: a fixed budget, keep whatever defines right, throw the attempt away.

These are guests on Lenny's Podcast describing their own products and teams, paraphrased here. Each link opens the transcript, and the time is where the passage starts. Checked against the transcripts on 2026-12-03. None of it has been tested in this repository.

## Sources and status

| What this page uses | Source | Kind of source | Checked against the source |
|---|---|---|---|
| No extension by default when the budget runs out | [Shape Up](../books/38-shape-up.md): [chapter 8, The Betting Table, the circuit breaker](https://basecamp.com/shapeup/2.2-chapter-08) | Book text, official free edition | Found on the page, 2026-12-02 |
| Compare to baseline; sort core from peripheral; when to extend | [Shape Up](../books/38-shape-up.md): [chapter 14, Decide When to Stop](https://basecamp.com/shapeup/3.5-chapter-14) | Book text, official free edition | Found on the page, 2026-12-02 |
| Changes should serve the diagnosed problem | [Good Strategy Bad Strategy](../books/07-good-strategy-bad-strategy.md): [introduction, the kernel](https://www.richardrumelt.com/books_excerpts/GSBS_excerpt.pdf) | Book text, author's excerpt | Found on the page, 2026-12-02 |

What is under "What you can do", and the templates, are this repository's application of these sources to agents. They are not the authors' claims and have not been tested in controlled runs.

## How to tell if it is better

Watch these: whether a key defect got through, whether optional comments were treated as must-fix, whether a fix broke something else, how many times you stepped in, and the total time.
