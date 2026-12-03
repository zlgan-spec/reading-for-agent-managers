---
id: P07
kind: playbook
title: "Feedback Loop"
scenario: S06
books: [B32, B03, B28, B31, B12]
cues: ["feedback loop", "lessons learned file", "rules file for the agent"]
status: untested
---

# Feedback Loop

**English** · [中文](p07-feedback-loop.zh-CN.md)

[All playbooks](INDEX.md) · Problem page: [The same mistake keeps coming back](../scenarios/s06-repeated-mistakes.md)

A small routine for turning a correction into something the next run will read and check, so the same mistake does not return.

## When to use it

- You have pointed out the same kind of mistake more than once.
- A correction made in one session is gone in the next.
- You want to keep what you learned from working with an agent.

## When not to use it

- The first time a small slip happens. Fix it and move on.
- As a rule for everything. A long rule file hides the rules that matter.

## Template

Decide the level first. The four levels are on the problem page, under [Fix it as high up as you can](../scenarios/s06-repeated-mistakes.md#fix-it-as-high-up-as-you-can). If the wrong option can be taken away, do that and skip the rest of the template.

```text
Mistake: [what happened, with one example]
Right looks like: [..]
Fix level: [1 take the wrong option away / 2 automatic check / 3 written rule]. Try 1 before 2, and 2 before 3.
Where the rule now lives: [the file the agent reads at the start of every run]
Check before delivery: [script, test or checklist item]
If the check fails: do not deliver; report where it is stuck.
Retest on new input: [date, result]
Review this rule on: [date]. Delete it if it no longer earns its place.

To the agent:
This mistake has happened before: [description and example].
Add the matching check to the steps before delivery, run it every time, and report the result.
```

## Example

This example is made up for illustration.

An agent keeps citing sources it did not open. You write the rule into its instructions file: every source in a report must have been opened in this run, with the date. You add a line to the delivery checklist: list the sources and when each was opened. A week later you try a new topic. The list is there, and one source has no date, so you tighten the wording.

## Where it comes from

- [Atomic Habits](../books/32-atomic-habits.md): when a habit will not change, fix the system; make the right behavior obvious and easy.
- [Radical Candor](../books/03-radical-candor.md): say plainly what is wrong; ask for criticism first.
- [Switch](../books/28-switch.md): shape the path.
- [Thinking in Systems](../books/31-thinking-in-systems.md): watch what a new check changes elsewhere.
- [The Design of Everyday Things](../books/12-the-design-of-everyday-things.md): errors often mean the design gave no signal.

## How to tell it is working

On new tasks of the same kind, watch whether the mistake recurs, whether the check gives false alarms, and how much effort the rules take to keep up. Look again after changing model or tools.

This is a practice drawn from the books above and adapted for agents by this repository. It has not been tested in controlled runs.
