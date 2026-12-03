---
id: P03
kind: playbook
title: "Acceptance Checklist"
scenario: S07
books: [B29, B34, B01, B04]
cues: ["acceptance checklist", "definition of done", "how to review agent output"]
status: untested
---

# Acceptance Checklist

**English** · [中文](p03-acceptance-checklist.zh-CN.md)

[All playbooks](INDEX.md) · Problem page: [It says done, but it is not](../scenarios/s07-done-but-not-done.md)

What to ask an agent to hand back with its result, and a short list for your own check, so that "done" comes with evidence.

## When to use it

- Results come back marked done and fail when you look.
- You run several agents and your review time is the bottleneck.
- The result will go to other people.

## When not to use it

- Throwaway drafts where an error costs nothing. Use them as they come.
- Creative work with no fixed requirements. Review it as a reader, and do not force a checklist on it.

## Template

```text
Ask the agent to deliver with:
1. Where the result is: file, link, exact location.
2. Each requirement in the brief: met or not met, and where to see it.
3. Checks it ran, and the result of each.
4. What was not done, what could not be verified, and what rests on inference.

Your own check:
[ ] Requirements marked "met": spot-check [3 to 5] at random against the result.
[ ] Facts, numbers, sources: spot-check [3 to 5] against the original.
[ ] Everything in item 4 read and decided on.
[ ] Going to other people? Then check all of it.
[ ] Result: pass / not passed, with the reason.
```

## Example

This example is made up for illustration.

A market summary with prices. The agent hands back the file, a line per requirement, the sources it opened, and a note that two prices could not be confirmed. You open five prices at random against the vendor pages, read the two unconfirmed ones, and send it back with one correction.

## Where it comes from

- [The Goal](../books/29-the-goal.md): the slowest step sets the pace, and after agents speed up production that step is your review.
- [How to Measure Anything](../books/34-how-to-measure-anything.md): say what you are measuring. What is easy to count often matters least.
- [High Output Management](../books/01-high-output-management.md): what counts is usable output.
- [Working Backwards](../books/04-working-backwards.md): watch the inputs you control.

## How to tell it is working

Keep three numbers for a week or two: the share of results that pass the first time, your time per result, and the number of rework rounds.

This is a practice drawn from the books above and adapted for agents by this repository. It has not been tested in controlled runs.
