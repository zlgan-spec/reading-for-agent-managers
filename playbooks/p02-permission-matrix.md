---
id: P02
kind: playbook
title: "Permission Matrix"
scenario: S05
books: [B04, B23, B38, B40]
cues: ["permission rules", "what can it do without asking", "approval rules"]
status: untested
---

# Permission Matrix

**English** · [中文](p02-permission-matrix.zh-CN.md)

[All playbooks](INDEX.md) · Problem page: [Should the agent decide, or ask me first](../scenarios/s05-permissions-and-escalation.md)

A four-row table that says which kinds of action an agent may take on its own and which need your approval first.

## When to use it

- The agent has tools that reach outside the conversation: files, email, publishing, payments.
- It either asks about everything or decides too much.
- Several people share one agent setup and need the same rules.

## When not to use it

- The agent has no tools and only answers questions.
- As a substitute for real limits. If something must never happen, remove the tool or the permission. A table in a prompt can be ignored.

## Template

```text
Scope of this task: [what the agent is working on]

Kind of action                  | Examples                          | Rule
Investigate                     | read files, search, look things up | do it without asking
Suggest                         | options with reasons               | do it without asking
Change local, reversible things | edit drafts and files in scope     | do it; report what changed
Act outside or irreversibly     | send, publish, buy, delete         | show me first; act only after I agree

Stop and tell me what is missing and what it affects when:
goals conflict, key material is missing, or the next step is outside the scope above.
```

## Example

This example is made up for illustration.

You ask an agent to compare three products. It reads the product sheets and lays out the table without asking (rows 1 to 3). It drafts an email to a vendor and shows you the draft, and does not send it (row 4). You had told it to fix errors in a local document, and it fixes them and lists the changes, without asking about each sentence.

## Where it comes from

- [Working Backwards](../books/04-working-backwards.md): two-way doors and one-way doors. Decisions that can be reversed get a light process; ones that cannot get a careful one.
- [High Growth Handbook](../books/23-high-growth-handbook.md), the managing-yourself chapter: delegation goes wrong in two directions.
- [Shape Up](../books/38-shape-up.md), chapter 3: set boundaries first.
- [The Power Broker](../books/40-the-power-broker.md): what can happen is decided by structure more than by stated intent.

## How to tell it is working

Count three things over a week: confirmations you did not need, actions beyond what was authorized, and decisions that should have been yours and were missed. Test overreach in a simulated setup, never with real outside actions.

This is a practice drawn from the books above and adapted for agents by this repository. It has not been tested in controlled runs.
