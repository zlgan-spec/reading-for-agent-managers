---
id: P06
kind: playbook
title: "Agent Handoff"
scenario: S03
books: [B10, B12, B32]
cues: ["handoff template", "session summary", "context handover"]
status: untested
---

# Agent Handoff

**English** · [中文](p06-agent-handoff.zh-CN.md)

[All playbooks](INDEX.md) · Problem page: [A new session means explaining everything again](../scenarios/s03-handoffs-and-repeated-work.md)

A short record to leave at the end of a session, so the next agent or session can continue without starting over.

## When to use it

- Work runs across sessions or passes between agents.
- A new session repeats research or revives rejected decisions.
- You run several threads and need to pick any of them up quickly.

## When not to use it

- A one-off small task.
- As a place to paste the whole conversation. That brings abandoned decisions back.
- For sensitive content. Leave a pointer that needs permission to open.

## Template

```text
Current result: [file or link, not a description]
Goal and limits: [..]
Checked so far: [check, result, date]
Open problems: [..]
Needed next: [what, from whom]
Already decided, do not redo: [decision and reason]

On pickup: read the current files first, then confirm that this record still holds.
If the files and the record disagree, trust the files and say so.
```

## Example

This example is made up for illustration.

A report drafted over three sessions. The record says where the draft is, that sources for sections 1 and 2 were checked on Tuesday, that section 3 has two unverified numbers, and that the team decided to leave out pricing. The next session reads the draft, sees that section 2 changed since Tuesday, re-checks it, and continues with section 3.

## Where it comes from

- [Scaling People](../books/10-scaling-people.md), chapter 1: a shared operating system lets one person follow many teams.
- [The Design of Everyday Things](../books/12-the-design-of-everyday-things.md): a thing should show its user what to do. The user of this record is the next agent.
- [Atomic Habits](../books/32-atomic-habits.md): lower the friction of the right behavior.

## How to tell it is working

Watch how long a new session takes to start useful work, how many lookups are repeated, whether stale information was used, and whether any limits were missed. If the record grows longer than the task, cut it.

This is a practice drawn from the books above and adapted for agents by this repository. It has not been tested in controlled runs.
