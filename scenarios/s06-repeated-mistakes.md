# The same mistake keeps coming back

**English** · [中文](s06-repeated-mistakes.zh-CN.md)

[All problems](INDEX.md)

You point out that it gave no sources, skipped the tests, used an old file. The agent says it will be careful next time, and next time is the same. Its promise says nothing about what the next run will read or do.

## Why telling it does not work

What you said in this conversation is gone in the next session. When you manage a person, a piece of criticism is remembered. With an agent, a sentence that was not written somewhere the next run will read was never said.

So giving feedback to an agent is two questions: whether the comment is precise enough, and where it is written.

## What you can do

**Make the comment precise.** Radical Candor says most people's mistakes come from leaving the needed thing unsaid. With an agent, "polish this a bit" leaves the problem in place. Say which part, what is wrong, and why it does not work.

**Write the correction into a file it reads every time.** Atomic Habits says that when a habit will not change, look at the system. Put the rule where the agent reads at the start, where it cannot miss it.

**Automate what can be automated.** Date formats, whether links open, whether a file is the latest version: conditions that can be decided for certain go to a script. For things that need understanding, give it the material and the criteria to check against.

**Put the check before delivery.** The task cannot be handed back until the check has run.

**Keep a minimal failing example.** Record what went wrong and what right looks like. Next time, try again with new input, to see whether it really changed or only memorized that example.

Switch calls this shaping the path: set things up so the right behavior is the easy way to go. A starting file with the sections laid out, a checklist before hand-off, or a tool that can only do the allowed thing usually works better than ever longer instructions.

A block you can give an agent as it is:

```text
This mistake has happened before: [describe it specifically, with one example].
Add the matching check to the steps before delivery, run it every time, and report the result.
Where a script can decide it, write the script. If the check does not pass, do not deliver. Tell me where it is stuck.
```

## Do not overdo it

Adding a paragraph to the rules after every mistake makes the rules longer and the important ones harder to find. Clear them out now and then, and delete what is no longer useful.

Before adding a check, think about what it will bring. Thinking in Systems reminds you to look at second-order effects: add an agent whose job is to catch errors, and the one doing the writing may get careless.

A passing check only shows that one thing passed. This repository compares hashes to detect whether a Chinese page has kept up with changes to the English page. A matching hash shows the versions line up. It says nothing about whether the translation is right.

## Where this comes from

- [Atomic Habits](../books/32-atomic-habits.md): systems matter more than goals. Make the right behavior obvious and easy. The author's site has an excerpt from chapter 3.
- [Radical Candor](../books/03-radical-candor.md): challenge directly, and solicit criticism first.
- [Switch](../books/28-switch.md): direct the rider, motivate the elephant, shape the path.
- [Thinking in Systems](../books/31-thinking-in-systems.md): look at the whole system and at what follows a change.
- [The Design of Everyday Things](../books/12-the-design-of-everyday-things.md): most errors mean the design did not signal the right action.

## How to tell if it is better

On new tasks of the same kind, watch whether the mistake still appears, whether the check gives false alarms, and how much effort the rules and checks take to maintain. Look again after changing model or tools.
