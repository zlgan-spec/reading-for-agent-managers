---
id: S01
kind: scenario
title: "The task I handed off went off course"
playbook: P01
books: [B38, B04, B07, B06, B16]
cues: ["it went off-topic", "not what I asked for", "it did too much", "it ignored my instructions", "I keep re-explaining", "it missed the point", "how do I brief an agent", "scope creep"]
status: untested
---

# The task I handed off went off course

**English** · [中文](s01-delegation-drift.zh-CN.md)

[All problems](INDEX.md) · Tool for this problem: [Task Brief](../playbooks/p01-task-brief.md)

You hand a task over. The agent does a lot, and it is not what you wanted. You explain the goal again, pull the scope back, and end up making the key calls yourself. The more the agent runs, the heavier your load of checking and explaining.

## Tell which kind it is

- The problem was never stated. You and the agent understand "what should improve" differently.
- The limits were not given. What must not change, how much to spend, what it has no right to do: none of it was written down.
- Missing material or ability. However clear the goal, it does not have what it needs to do the job.
- You are managing too closely. You keep reversing small decisions you had already handed over.

The first two are solved by saying the task clearly. For the third, rewording does nothing: supply the material or change the approach. The fourth is yours to change.

## What you can do

Before handing a task over, write four things in a few sentences: the problem to solve, what done looks like, what is out of scope, and when to stop and ask you. Leave the how to the agent.

Not every small task needs this. Fixing a typo does not need a brief. More detail is not always better either. Shape Up says the work you hand over should be rough, leaving room for the person doing it to use judgment, and should say where it ends.

A block you can give an agent as it is:

```text
Before you start, restate in your own words: the problem to solve, what done looks like, and what is out of scope.
If you have enough to go on, choose how to do it yourself. If goals conflict, if something is beyond the
permissions I gave you, or if key material is missing, stop and tell me what is missing and what it affects. Do not guess.
```

## Example

This example is made up for illustration.

Vague: "Using these materials, pick a suitable product for the team and make a comparison table."

Clear: "Help a team of 5 shortlist products that support CSV export for under 30 dollars a month. Use only the materials given, and mark anything they do not cover as unknown. Make a comparison table and give a conditional recommendation. Do not buy anything or contact vendors. The table layout is up to you. If an unknown would change the conclusion, tell me what needs confirming."

Both versions come with exactly the same materials. Only the wording of the task differs. The second says who it is for, what the limits are, what not to do, and what to do about unknowns.

## What others have seen

**Bret Taylor**, co-founder of Sierra ([01:13:41](https://github.com/ChatPRD/lennys-podcast-transcripts/blob/main/episodes/bret-taylor/transcript.md)): when a good model makes a poor decision, the cause is almost always missing context. His team's rule is to fix that at the root: find what the coding agent did not have, and supply it.

**Scott Wu**, CEO of Cognition, which makes Devin ([00:17:44](https://github.com/ChatPRD/lennys-podcast-transcripts/blob/main/episodes/scott-wu/transcript.md)): new users often opened by asking for a re-architecture of the whole codebase. What worked was the order you would use with a new junior engineer. Set up the repository, give the agent a way to run the tests and the linter, hand over a couple of small tasks so it gets to know the code, then go bigger. He also says (00:15:26) the product moved from handing off a task and waiting for finished code to scoping the task together and commenting on the plan.

**Julie Zhuo**, former head of design for the Facebook app ([00:10:07](https://github.com/ChatPRD/lennys-podcast-transcripts/blob/main/episodes/julie-zhuo-20/transcript.md)): the basics of managing carry over to agentic systems. You still need a goal and a clear picture of the outcome, you need to know what each model is good at, and you decide which tools it gets.

These are guests on Lenny's Podcast describing their own products and teams, paraphrased here. Each link opens the transcript, and the time is where the passage starts. Checked against the transcripts on 2026-12-03. None of it has been tested in this repository.

## Sources and status

| What this page uses | Source | Kind of source | Checked against the source |
|---|---|---|---|
| Narrow the problem and decide what it is worth before handing it over | [Shape Up](../books/38-shape-up.md): [chapter 3, Set Boundaries](https://basecamp.com/shapeup/1.2-chapter-03) | Book text, official free edition | Found on the page, 2026-12-02 |
| Hand over work that is rough and bounded | [Shape Up](../books/38-shape-up.md): [chapter 2, Principles of Shaping](https://basecamp.com/shapeup/1.1-chapter-02) | Book text, official free edition | Found on the page, 2026-12-02 |
| Describe the finished result first | [Working Backwards](../books/04-working-backwards.md): [Concepts page, PR/FAQ](https://workingbackwards.com/concepts/) | Author's site | Found on the page, 2026-12-02 |
| A broad goal is not a diagnosis | [Good Strategy Bad Strategy](../books/07-good-strategy-bad-strategy.md): [introduction, uncorrected proof](https://www.richardrumelt.com/books_excerpts/GSBS_excerpt.pdf) | Book text, author's excerpt | Found on the page, 2026-12-02 |
| Give a problem, not a feature list | [Inspired](../books/06-inspired.md): [Marty Cagan on Lenny's Podcast, from 00:00:31](https://github.com/ChatPRD/lennys-podcast-transcripts/blob/main/episodes/marty-cagan/transcript.md) | Author interview, transcript | Found on the page, 2026-12-02 |
| Ask "are you opposed to", and have it played back | [Never Split the Difference](../books/16-never-split-the-difference.md): [Evan LaPointe, 01:02:49; Bob Moesta, 00:27:37](https://github.com/ChatPRD/lennys-podcast-transcripts/blob/main/episodes/evan-lapointe/transcript.md) | Guest's account of the book, transcript | Found on the page, 2026-12-02 |

What is under "What you can do", and the templates, are this repository's application of these sources to agents. They are not the authors' claims and have not been tested in controlled runs.

## How to tell if it is better

Watch four things: how much of the output is outside the scope, whether anything important is missing, how often you re-explain the goal, and the total time spent. Do not judge by word count or by the agent saying it is done.

If a clearer brief makes it miss things you care about, or costs you more explaining, make the requirements coarser. If you wrote "do not do X" and it did X anyway, the brief is not enough: remove that ability at the level of tool permissions.
