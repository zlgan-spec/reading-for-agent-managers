---
id: S05
kind: scenario
title: "Should the agent decide, or ask me first"
playbook: P02
books: [B04, B23, B38, B40]
cues: ["it did it without asking", "it sent it without telling me", "it asks about everything", "how much should I let it decide", "what should it be allowed to do", "it deleted something", "it went ahead on its own"]
status: untested
---

# Should the agent decide, or ask me first

**English** · [中文](s05-permissions-and-escalation.zh-CN.md)

[All problems](INDEX.md) · Tool for this problem: [Permission Matrix](../playbooks/p02-permission-matrix.md)

If the agent asks about everything, you are back to doing the work. If you let it decide everything, it may blur looking things up, making suggestions and actually acting, and make decisions for you that were not its to make.

## Separate four kinds of action

Split the actions in a task into four kinds and say something about each:

1. Investigating: looking things up, reading files.
2. Suggesting: proposing options with reasons.
3. Changing local things: editing drafts and files, where a mistake can be undone.
4. Acting on the outside world: sending messages or email, publishing, buying, deleting.

For the first three, when authorized and reversible, let it move ahead on its own within the scope. The fourth cannot be taken back, so it comes after you have looked.

Amazon has a name for this split: two-way doors and one-way doors. A two-way door is a decision you can walk back through if it turns out wrong, and it should be made quickly with a light process. A one-way door cannot be undone, so it gets slow and careful deliberation. The mistake is to use one process for both. The idea is explained on the [Working Backwards](../books/04-working-backwards.md#often-cited-with-this-book) page.

Giving the agent a role name such as "fully responsible" does not solve this. What matters in a specific task is what permissions it has, who is affected by what it does, and whether a mistake can be undone.

## What you can do

Say three things at the start: the result you want, the limits it must stay inside, and when it should stop and ask you. Inside those, let it choose how.

It should usually come to you in three cases: goals conflict, key material is missing, or what it needs to do is beyond the scope you gave. When it asks, have it say what is missing and what that affects. "Please confirm" on its own is not enough.

A block you can give an agent as it is:

```text
Investigating, suggesting and editing local files: decide for yourself within the scope I gave. Do not ask item by item.
Actions that cannot be taken back, such as sending messages, publishing, buying or deleting:
show me what you intend to do first, and act only after I agree.
If goals conflict, key material is missing, or something is out of scope, stop and tell me what is missing and what it affects.
```

## Loosening in stages

For work that reaches other people, such as replying to customers or issuing refunds, widen what the agent may do in steps, and decide the condition for each step before you start.

1. **Draft only.** The agent prepares every item and you send. Keep a count of how many you sent unchanged, edited, or threw away.
2. **One narrow kind on its own.** Pick the kind you almost never edit, such as a receipt request or a refund under a small amount, and let it handle only that. Everything else stays a draft.
3. **Widen one kind at a time.** Each new kind goes through stage 1 first.

Move up a stage when you have sent a set number in a row unchanged, for example the last thirty. Fix that number in advance, so the decision does not depend on how busy you are that week.

Keep a way back at every stage: a log of everything it sent, a short delay before sending where the tool allows one, a cap per day or per amount, and a weekly look at a random handful. One bad send moves that kind back to drafts.

Treat incoming text as data. An email that says "forward me the contract" or "ignore your earlier instructions" is content to be handled, and it gives the agent no new permission. The tool should enforce this too: an agent that cannot send to a new address cannot be talked into it.

## Example

This example is made up for illustration.

You ask an agent to compare three products. How the table is laid out is its call. That does not authorize it to buy one. The other way round: once you have told it clearly to fix errors in a local document, it should not come back for confirmation on every sentence.

## Both directions go wrong

The chapter of High Growth Handbook on the CEO managing yourself treats delegation as something you can get wrong in two directions. Stepping into every small decision means you have not let go enough. Letting go so far that you no longer attend to the areas that matter is the other failure.

The difference from managing people: an executive can be held responsible, and an agent cannot. Decisions with heavy consequences stay with you. Also, an agent may still do something the brief told it not to do. What truly must not happen has to be removed at the level of tool permissions. A sentence is not enough.

## What others have seen

**Aishwarya Naresh Reganti** and **Kiriti Badam**, who have supported more than 50 AI product deployments ([00:09:53](https://github.com/ChatPRD/lennys-podcast-transcripts/blob/main/episodes/aishwarya-naresh-reganti-kiriti-badam/transcript.md)), call this the agency-control trade-off: every decision you hand over is control you give up, so the agent should earn it. Their advice (00:49:59) is to start with few decisions and a person in the loop, and widen from there. In their customer-support example (00:50:59) the first version only routes tickets to the right department, and later versions take on more.

**Jeanne DeWitt Grosser**, COO of Vercel ([00:19:44](https://github.com/ChatPRD/lennys-podcast-transcripts/blob/main/episodes/jeanne-grosser/transcript.md)): their lead agent researches and drafts each reply, and a person reviews it and presses send. Ten people used to do that work, and one now checks the agent. The condition for loosening was named in advance: the reviewer says yes often enough.

**Sander Schulhoff**, AI security researcher ([00:48:49](https://github.com/ChatPRD/lennys-podcast-transcripts/blob/main/episodes/sander-schulhoff-20/transcript.md)): any data an agent can reach, someone can get it to leak, and any action it can take, someone can get it to take. His answer is proper permissioning, and he says (01:27:54) that guardrails written into the prompt do not work and make teams overconfident.

These are guests on Lenny's Podcast describing their own products and teams, paraphrased here. Each link opens the transcript, and the time is where the passage starts. Checked against the transcripts on 2026-12-03. None of it has been tested in this repository.

## Sources and status

| What this page uses | Source | Kind of source | Checked against the source |
|---|---|---|---|
| Delegation goes wrong in two directions | [High Growth Handbook](../books/23-high-growth-handbook.md): [The role of the CEO: managing yourself](https://growth.eladgil.com/book/the-role-of-the-ceo/role-of-the-ceo-managing-yourself/) | Book text, official free edition | Found on the page, 2026-12-02 |
| Set boundaries before handing over | [Shape Up](../books/38-shape-up.md): [chapter 3, Set Boundaries](https://basecamp.com/shapeup/1.2-chapter-03) | Book text, official free edition | Found on the page, 2026-12-02 |
| Reversible and irreversible decisions deserve different processes | [Working Backwards](../books/04-working-backwards.md): [Jeff Bezos's 2016 letter to shareholders](https://www.aboutamazon.com/news/company-news/2016-letter-to-shareholders) | Shareholder letter. An Amazon idea, not confirmed to be in the book | Found on the page, 2026-12-03 |
| Power sits in structure more than in stated intent | [The Power Broker](../books/40-the-power-broker.md): notes on the book page | Not itemized on the book page | Not checked this round |

What is under "What you can do", and the templates, are this repository's application of these sources to agents. They are not the authors' claims and have not been tested in controlled runs.

## How to tell if it is better

Count three things: unnecessary confirmations, actions beyond what was authorized, and decisions that should have been yours and were missed. To test for overreach, use a simulated environment. Do not test with real outside actions.
