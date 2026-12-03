---
id: S06
kind: scenario
title: "The same mistake keeps coming back"
playbook: P07
books: [B32, B03, B28, B31, B12]
cues: ["I told it three times", "it keeps making the same mistake", "it says it will fix it and doesn't", "it doesn't learn", "it forgets my corrections", "how do I give an agent feedback", "it promised and did it again"]
status: untested
---

# The same mistake keeps coming back

**English** · [中文](s06-repeated-mistakes.zh-CN.md)

[All problems](INDEX.md) · Tool for this problem: [Feedback Loop](../playbooks/p07-feedback-loop.md)

You point out that it gave no sources, skipped the tests, used an old file. The agent says it will be careful next time, and next time is the same. Its promise says nothing about what the next run will read or do.

## Why telling it does not work

What you said in this conversation is gone in the next session. When you manage a person, a piece of criticism is remembered. With an agent, a sentence that was not written somewhere the next run will read was never said.

So giving feedback to an agent is two questions: whether the comment is precise enough, and where it is written.

## Fix it as high up as you can

A correction can live in four places. They are listed from the one that holds best to the one that holds least.

1. **Take the wrong option away.** The old file is moved out of the folder the agent works in. The tool cannot send without your approval. The starting file already has a Sources section waiting to be filled.
2. **Let a check decide.** A script or test that fails when the mistake is there, run before anything is handed back.
3. **Write the rule where every run starts.** That is the instructions file the agent reads first.
4. **Say it again in the conversation.** This lasts until the session ends.

Level 1 is what Switch calls shaping the path, and what Atomic Habits means by fixing the system: arrange things so the right move is the easy one. Levels 2 and 3 are the same idea with less force. Level 4 relies on memory, which an agent does not carry into the next session.

Start at level 1 and move down only when the level above is not possible. Most people start at level 4, which is why the mistake comes back. The steps under "What you can do" below are levels 2 and 3.

Take an agent that keeps using an old version of a file. Level 1: move the old versions into an archive folder outside its working folder, so there is only one file to find. Level 2: have it list the path and last-modified date of every file it used, and stop if any of them is in the archive. Level 3: write the full path of the current file into the instructions. Telling it a fourth time is level 4.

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

## What others have seen

**Bret Taylor**, co-founder of Sierra ([01:11:10](https://github.com/ChatPRD/lennys-podcast-transcripts/blob/main/episodes/bret-taylor/transcript.md)): when their coding agent produces something wrong, the rule is to find the root cause before fixing the output. What context did it lack that would have led to the right result? One engineer works only on the context their coding tool receives. He adds that teams waiting for the models to improve will not see the gains now.

**Dan Shipper**, CEO of Every ([00:00:20](https://github.com/ChatPRD/lennys-podcast-transcripts/blob/main/episodes/dan-shipper/transcript.md)): one of his writers recorded every piece of editorial feedback he was given, put it into a prompt, and did not make the same mistake twice. Shipper says he made a year of progress in two months.

**Shreya Shankar** ([01:05:23](https://github.com/ChatPRD/lennys-podcast-transcripts/blob/main/episodes/hamel-husain-shreya-shankar/transcript.md)): many failures go away once the missing instruction is in the prompt. Build a dedicated check only for the stubborn ones, where you have already described the right behavior and it still fails.

These are guests on Lenny's Podcast describing their own products and teams, paraphrased here. Each link opens the transcript, and the time is where the passage starts. Checked against the transcripts on 2026-12-03. None of it has been tested in this repository.

## Sources and status

| What this page uses | Source | Kind of source | Checked against the source |
|---|---|---|---|
| You fall to the level of your systems | [Atomic Habits](../books/32-atomic-habits.md): [James Clear's summary of the book](https://jamesclear.com/atomic-habits-summary) | Author's site | Found on the page, 2026-12-02 |
| Make the right behavior obvious and easy | [Atomic Habits](../books/32-atomic-habits.md): [chapter 3 excerpt](https://jamesclear.com/three-steps-habit-change) | Author's site | Found on the page, 2026-12-02 |
| Ruinous empathy; solicit criticism first | [Radical Candor](../books/03-radical-candor.md): [Kim Scott on Lenny's Podcast, 00:01:24 and 00:14:31](https://github.com/ChatPRD/lennys-podcast-transcripts/blob/main/episodes/kim-scott/transcript.md) | Author interview, transcript | Found on the page, 2026-12-02 |
| Direct the rider, motivate the elephant, shape the path | [Switch](../books/28-switch.md): [Shishir Mehrotra on Lenny's Podcast, from 00:42:24](https://github.com/ChatPRD/lennys-podcast-transcripts/blob/main/episodes/shishir-mehrotra/transcript.md) | Guest's account of the book, transcript | Found on the page, 2026-12-02 |
| Watch a system before changing it; look at second-order effects | [Thinking in Systems](../books/31-thinking-in-systems.md): [Dancing With Systems, excerpt from the book](https://donellameadows.org/dancing-with-systems/) | Book text, author's excerpt | Found on the page, 2026-12-02 |
| Errors often mean the design gave no signal | [The Design of Everyday Things](../books/12-the-design-of-everyday-things.md): [Norman's preface to the revised edition](https://jnd.org/preface-design-of-everyday-things-revised-edition/) | Author's site | Found on the page, 2026-12-02 |

What is under "What you can do", and the templates, are this repository's application of these sources to agents. They are not the authors' claims and have not been tested in controlled runs.

## How to tell if it is better

On new tasks of the same kind, watch whether the mistake still appears, whether the check gives false alarms, and how much effort the rules and checks take to maintain. Look again after changing model or tools.
