# A new session means explaining everything again

**English** · [中文](s03-handoffs-and-repeated-work.zh-CN.md)

[All problems](INDEX.md)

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

## Where this comes from

- [Scaling People](../books/10-scaling-people.md): chapter 1 on a shared operating structure. An official chapter 1 sample is available.
- [The Design of Everyday Things](../books/12-the-design-of-everyday-things.md): a thing should show its user how to use it. The reader of a handoff file is the next agent.
- [Atomic Habits](../books/32-atomic-habits.md): change comes from adjusting the environment and lowering friction.

## How to tell if it is better

Watch how long it takes after pickup to start doing useful work, how many times material was looked up again, whether out-of-date information was used, and whether any limits were missed.
