---
id: S03
kind: scenario
title: "A new session means explaining everything again"
playbook: P06
books: [B10, B12, B32]
cues: ["it forgot everything", "starting from scratch every session", "it redid the research", "it brought back an idea we rejected", "lost context", "how do I hand over between sessions", "the context ran out"]
status: untested
---

# A new session means explaining everything again

**English** · [中文](s03-handoffs-and-repeated-work.zh-CN.md)

[All problems](INDEX.md) · Tool for this problem: [Agent Handoff](../playbooks/p06-agent-handoff.md)

A piece of work runs across several sessions. The agent picking it up looks everything up again, brings back decisions that were already rejected, or treats an old check as if it still passed. More than a summary is missing: whether it can read the material, whether the state is out of date, and whether the record points at the real thing.

## What you can do

At a handoff, make sure the receiving side can find four things:

1. Where the current result is. Give the file or the link, not a description.
2. The goal and the limits.
3. What was checked, and how it came out.
4. What is unresolved, and what is needed next.

After picking up, look at the actual files first and the record second. The record is an index. Once a file has been changed, an old check result no longer speaks for the current version.

When you run several agents, give them one handoff format. The author of Scaling People says shared goals, metrics and operating rhythms let her manage across many teams without rebuilding the context each time she looks at a different one.

A block you can give an agent as it is:

```text
At handoff, write down: where the current result is, the checks done and their results,
the open problems, and what is needed to continue.
When picking up, read the current files first and confirm that what the record says still holds, then continue.
```

## Do not overdo it

- Pasting the whole conversation into every handoff brings abandoned decisions back.
- If the handoff record is longer than the task, or disagrees with the source files, cut the repeated narrative and let it go back to being an entry point.
- A one-off small task does not need a template.
- For sensitive content, leave an entry that only people with permission can open. Do not copy it into the record.

## What others have seen

[LangChain's benchmark of multi-agent architectures](https://www.langchain.com/blog/benchmarking-multi-agent-architectures) reports that a supervisor agent introduced errors when paraphrasing sub-agents' answers, and that forwarding the original message was one of their improvements. [Anthropic's engineering write-up on its multi-agent research system](https://www.anthropic.com/research/multi-agent-research-system) describes using checkpoints to resume long tasks, and the cost of coordination and keeping state consistent. These are observations from their own systems. They are useful reference points and should not be read as general conclusions.

**Alexander Embiricos**, product lead for Codex at OpenAI ([00:23:02](https://github.com/ChatPRD/lennys-podcast-transcripts/blob/main/episodes/alexander-embiricos/transcript.md)): a run that lasts many hours will exceed the context window. Codex handles this with what the team calls compaction, where the model is told it is about to continue in a fresh context window and prepares for that. A handoff note is the same move done by hand, and it is easier to write before the context runs out than to rebuild afterwards.

**Scott Wu**, CEO of Cognition ([01:14:05](https://github.com/ChatPRD/lennys-podcast-transcripts/blob/main/episodes/scott-wu/transcript.md)): for a person, context and thread of work are tied together. One person follows one line of work and carries one set of context. An agent can run several lines of exploration that share what each one finds. He calls this very early.

**Dan Shipper**, CEO of Every ([00:23:43](https://github.com/ChatPRD/lennys-podcast-transcripts/blob/main/episodes/dan-shipper/transcript.md)): getting the right context to a model is a hard problem, and a very large context window does not solve it.

These are guests on Lenny's Podcast describing their own products and teams, paraphrased here. Each link opens the transcript, and the time is where the passage starts. Checked against the transcripts on 2026-12-03. None of it has been tested in this repository.

## Sources and status

| What this page uses | Source | Kind of source | Checked against the source |
|---|---|---|---|
| A shared operating system lets one person follow many teams | [Scaling People](../books/10-scaling-people.md): [chapter 1, Come back to your operating system](https://assets.ctfassets.net/fzn2n1nzq965/6Jmmhpe7UAdv5iunTOzeVz/26ca95ad6c5e44e41daf578fefe196a4/Scaling-People-Chapter-1.pdf) | Book text, official sample | Found on the page, 2026-12-02 |
| A thing should signal how to use it | [The Design of Everyday Things](../books/12-the-design-of-everyday-things.md): [Norman's preface to the revised edition](https://jnd.org/preface-design-of-everyday-things-revised-edition/) | Author's site | Found on the page, 2026-12-02 |
| Change the cue and lower the friction | [Atomic Habits](../books/32-atomic-habits.md): [chapter 3 excerpt](https://jamesclear.com/three-steps-habit-change) | Author's site | Found on the page, 2026-12-02 |
| Paraphrasing between agents adds errors; checkpoints for long tasks | LangChain and Anthropic write-ups linked above | Engineering write-up, third party | Not checked this round |

What is under "What you can do", and the templates, are this repository's application of these sources to agents. They are not the authors' claims and have not been tested in controlled runs.

## How to tell if it is better

Watch how long it takes after pickup to start doing useful work, how many times material was looked up again, whether out-of-date information was used, and whether any limits were missed.
