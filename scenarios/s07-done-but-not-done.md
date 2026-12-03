---
id: S07
kind: scenario
title: "It says done, but it is not"
playbook: P03
books: [B29, B34, B01, B04]
cues: ["it says done but it isn't", "half of it fails my review", "I spend all day checking", "it's more work than doing it myself", "it cut corners", "it claimed success", "too many agents to review", "it faked it"]
status: untested
---

# It says done, but it is not

**English** · [中文](s07-done-but-not-done.zh-CN.md)

[All problems](INDEX.md) · Tool for this problem: [Acceptance Checklist](../playbooks/p03-acceptance-checklist.md)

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

For anything a command can check, such as tests, a build or a link check, the evidence is the command and its raw output, pasted in full. A sentence saying the tests pass is a summary, and summaries are where the gap opens. Better still, take the claim out of the agent's hands. Run the check yourself in one step, or put it in a hook or a CI job that a hand-off cannot skip. When your run and its run disagree, compare the two setups before anything else: folder, branch, installed dependencies, and which tests were selected.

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

## What others have seen

**Alexander Embiricos**, product lead for Codex at OpenAI ([00:42:25](https://github.com/ChatPRD/lennys-podcast-transcripts/blob/main/episodes/alexander-embiricos/transcript.md)): the bottleneck now is validating that the code works and reviewing it. His direction (00:35:04) is to make the agent better at validating its own work, and to show the person the cheapest evidence first, such as a preview of what was built before the diff.

**Bret Taylor**, co-founder of Sierra ([01:10:10](https://github.com/ChatPRD/lennys-podcast-transcripts/blob/main/episodes/bret-taylor/transcript.md)): when a coding agent's output is often wrong, fixing it takes a lot of attention, and a team can ship many features while making the product worse.

**Jeanne DeWitt Grosser**, COO of Vercel ([00:30:57](https://github.com/ChatPRD/lennys-podcast-transcripts/blob/main/episodes/jeanne-grosser/transcript.md)): reviewing replies their lead agent had sent, she found some she would not have sent. The agent had been modeled on their best rep, who had two years of experience, and she had twenty. An acceptance standard is only as good as the person it was taken from.

These are guests on Lenny's Podcast describing their own products and teams, paraphrased here. Each link opens the transcript, and the time is where the passage starts. Checked against the transcripts on 2026-12-03. None of it has been tested in this repository.

## Sources and status

| What this page uses | Source | Kind of source | Checked against the source |
|---|---|---|---|
| The slowest step sets the pace; work on the constraint | [The Goal](../books/29-the-goal.md): [Wikipedia, Theory of constraints](https://en.wikipedia.org/wiki/Theory_of_constraints) | Wikipedia, secondary | Found on the page, 2026-12-02 |
| AI-written code exposes new bottlenecks | [The Goal](../books/29-the-goal.md): [Mike Krieger on Lenny's Podcast, 00:13:54](https://github.com/ChatPRD/lennys-podcast-transcripts/blob/main/episodes/mike-krieger/transcript.md) | Guest's account of the book, transcript | Found on the page, 2026-12-02 |
| Say what you are measuring first | [How to Measure Anything](../books/34-how-to-measure-anything.md): [chapter 1 excerpt from Wiley](https://catalogimages.wiley.com/images/db/pdf/9781118539279.excerpt.pdf) | Book text, official sample | Found on the page, 2026-12-02 |
| What is easiest to count often matters least | [How to Measure Anything](../books/34-how-to-measure-anything.md): [measurement inversion, on the author's site](https://hubbardresearch.com/) | Author's site | Found on the page, 2026-12-02 |
| A small random sample already tells you a lot | [How to Measure Anything](../books/34-how-to-measure-anything.md): the Rule of Five note on the book page | Not itemized on the book page | Not found in any source opened |
| A manager's output is the team's output | [High Output Management](../books/01-high-output-management.md): introduction, 2015 Vintage edition | Book text, introduction | Not checked this round |
| Watch the inputs you control | [Working Backwards](../books/04-working-backwards.md): [Concepts page, input metrics](https://workingbackwards.com/concepts/) | Author's site | Found on the page, 2026-12-02 |

What is under "What you can do", and the templates, are this repository's application of these sources to agents. They are not the authors' claims and have not been tested in controlled runs.

## How to tell if it is better

Keep three numbers: the share of results that pass the first time, the time you spend per result, and the number of rework rounds. Look at which way they are moving after a week or two.
