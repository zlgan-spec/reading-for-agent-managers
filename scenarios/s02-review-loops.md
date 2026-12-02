# Many rounds of revision and it still is not finished

**English** · [中文](s02-review-loops.zh-CN.md)

[All problems](INDEX.md)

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

## Where this comes from

- [Shape Up](../books/38-shape-up.md): chapter 14 on when to stop, comparing against baseline to see what is core, and making trade-offs on added scope. The official online edition is free.
- [Good Strategy Bad Strategy](../books/07-good-strategy-bad-strategy.md): diagnosis, guiding policy and actions should fit together. Take a long list of individually sensible changes back to whether they deal with the diagnosed problem.

## How to tell if it is better

Watch these: whether a key defect got through, whether optional comments were treated as must-fix, whether a fix broke something else, how many times you stepped in, and the total time.
