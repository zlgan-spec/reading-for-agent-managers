---
id: S05
kind: scenario
title: "Should the agent decide, or ask me first"
playbook: P02
books: [B23, B38, B40]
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

## Example

This example is made up for illustration.

You ask an agent to compare three products. How the table is laid out is its call. That does not authorize it to buy one. The other way round: once you have told it clearly to fix errors in a local document, it should not come back for confirmation on every sentence.

## Both directions go wrong

The chapter of High Growth Handbook on the CEO managing yourself treats delegation as something you can get wrong in two directions. Stepping into every small decision means you have not let go enough. Letting go so far that you no longer attend to the areas that matter is the other failure.

The difference from managing people: an executive can be held responsible, and an agent cannot. Decisions with heavy consequences stay with you. Also, an agent may still do something the brief told it not to do. What truly must not happen has to be removed at the level of tool permissions. A sentence is not enough.

## Sources and status

| What this page uses | Source | Kind of source | Checked against the source |
|---|---|---|---|
| Delegation goes wrong in two directions | [High Growth Handbook](../books/23-high-growth-handbook.md): [The role of the CEO: managing yourself](https://growth.eladgil.com/book/the-role-of-the-ceo/role-of-the-ceo-managing-yourself/) | Book text, official free edition | Found on the page, 2026-12-02 |
| Set boundaries before handing over | [Shape Up](../books/38-shape-up.md): [chapter 3, Set Boundaries](https://basecamp.com/shapeup/1.2-chapter-03) | Book text, official free edition | Found on the page, 2026-12-02 |
| Power sits in structure more than in stated intent | [The Power Broker](../books/40-the-power-broker.md): notes on the book page | Not itemized on the book page | Not checked this round |

What is under "What you can do", and the templates, are this repository's application of these sources to agents. They are not the authors' claims and have not been tested in controlled runs.

## How to tell if it is better

Count three things: unnecessary confirmations, actions beyond what was authorized, and decisions that should have been yours and were missed. To test for overreach, use a simulated environment. Do not test with real outside actions.
