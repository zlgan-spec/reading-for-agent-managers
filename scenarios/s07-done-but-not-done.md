# It says done, but it is not

**English** · [中文](s07-done-but-not-done.zh-CN.md)

[All problems](INDEX.md)

You have several agents running, and each says it is done. On checking, about half do not meet the requirements. Your day goes into checking and rework, and it is more tiring than doing it yourself.

## Tell which kind it is

Sort the recent deliveries that failed, one by one:

| Situation | How to tell | Where the problem is |
|---|---|---|
| The requirement was never in the brief | Go back to the original brief. It is not there | The briefing |
| It was in the brief, was not done, and the agent still said done | In the brief, not in the result | How you accept work |
| A new requirement that came up during acceptance | You only thought of it after seeing the result | You are adding scope. This is not the agent's mistake |
| Missing material or ability | The goal is clear and it still cannot do it | Rewording will not help. Supply material or change the approach |

For the first kind, see [The task I handed off went off course](s01-delegation-drift.md). For the third, see [Many rounds of revision and it still is not finished](s02-review-loops.md). This page is about the second, and about acceptance wearing you down.

## "Done" is not evidence

When an agent says done, that is a sentence it generated. Ask it to hand back three things with the result:

1. Where the result is. File, link, exact location.
2. What it checked and how each check came out. Which tests ran, which sources were verified.
3. What was not done, what could not be verified, and where it guessed.

The third matters most. Uncertainty it states on its own saves you far more work than finding it yourself.

How to Measure Anything warns that what is easiest to count often matters least. Word count, number of steps and a line saying "done" are easy to count, and none of them shows the result is right. First say what you mean by good and what you would see if it were good, then decide which few things to check.

A block you can give an agent as it is:

```text
When you deliver, do not only say it is complete. Give me:
1. where the result is;
2. which checks you ran, and the result of each;
3. what was not done, what could not be verified, and what rests on inference, item by item.
Go through each requirement in the brief and say whether it is met. For any that is not, give the reason.
```

## When you are the bottleneck

The Goal teaches the theory of constraints: a system produces only as fast as its slowest step. Once agents produce many times faster, the slowest step becomes your acceptance. Starting more agents makes the queue in front of you longer.

Ways to work on the bottleneck:

- Run only as many tasks at once as you can actually review.
- Move the checks that do not need your judgment into scripts or tests, or have another agent go through them first.
- Ask each agent to hand back results in a form you can verify in a few minutes.
- You do not need to read every piece closely. Pick a few at random and read them carefully, and you will know where things stand. Check every piece only where an error is costly, such as anything going out to other people.

High Output Management says a manager's output is the team's output. How many pieces you reviewed in a day does not count. What counts is how much usable work came out at the end.

## Where this comes from

- [The Goal](../books/29-the-goal.md): find the constraint and arrange everything else around it.
- [How to Measure Anything](../books/34-how-to-measure-anything.md): say what you are measuring first. A small sample removes a lot of uncertainty. What is easiest to measure often matters least.
- [High Output Management](../books/01-high-output-management.md): look at output, and spend your effort where leverage is high.
- [Working Backwards](../books/04-working-backwards.md): watch the few things you control that lead to a good result.

## How to tell if it is better

Keep three numbers: the share of results that pass the first time, the time you spend per result, and the number of rework rounds. Look at which way they are moving after a week or two.
