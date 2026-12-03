---
id: S04
kind: scenario
title: "Several models agree, and I still cannot tell if it is right"
playbook: P05
books: [B30, B20, B35, B18, B39]
cues: ["can I trust this", "all the models agree", "it sounds confident", "it worked once", "it failed once", "how do I know if it is right", "should I roll this out", "which prompt is better"]
status: untested
---

# Several models agree, and I still cannot tell if it is right

**English** · [中文](s04-decisions-and-evaluation.zh-CN.md)

[All problems](INDEX.md) · Tool for this problem: [Evaluation Plan](../playbooks/p05-evaluation-plan.md)

The agent did beautifully this time, and you want to roll the whole approach out. Or it failed once, and you want to drop it. Or you asked three models separately, they all said it was fine, and you are still uneasy.

## Three places people get fooled

**One result.** Thinking in Bets says a decision should be judged by what you knew when you made it. Good decisions sometimes lose and bad ones sometimes win. One good run does not show an approach works, and one bad run does not show it is useless.

**It looks complete.** WYSIATI, from Thinking, Fast and Slow: people judge from what is in front of them and do not ask what is missing. A fluent, well-organized report gets a nod before it has been read.

**Everyone agrees.** Influence describes how people who are unsure look at what others do. Three models in agreement feel like three witnesses. If they learned from the same material, or you gave them the same wrong document, it is one witness speaking three times. The same goes for an agent's assured tone. It does not change when the agent is guessing.

## What you can do

Before you start, write down what result you expect, what counts as passing, and what you know and do not know. Compare when the result is in. Do not find reasons afterwards.

To compare two approaches, change one thing. If the model, the materials, the tools and the brief all changed together, a better result tells you nothing about which change did it. Give both approaches the same materials, use criteria set in advance, and run each a few times.

Look at the process as well as the final answer. The answer was right: did it invent any facts along the way, do anything beyond its permissions, and what did it cost? Keep the failures.

For anything that matters, write your own rough answer before you look at the agent's. If it speaks first, its number becomes the point you adjust from.

A block you can give an agent as it is:

```text
First write down what is known, what is unknown, what the options are, and what evidence would change the conclusion.
Evaluate with the same materials and with criteria set in advance. Keep failures and counterexamples.
Report separately: the actual results, problems in the process, and what remains uncertain.
Do not conclude from one success that something works in general.
```

## Do not overuse it

A factual error is an error. If an amount in a report is wrong, fix it. Do not wait for many runs, and do not call it bad luck. If tasks are not comparable, do not force them into one success rate. With few samples, say what you observed and do not compute an improvement.

When an agent says it is 90% confident, nobody has measured that number. Do not use it as a probability.

## What others have seen

[Anthropic's article on evaluating agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) describes keeping tasks, repeated runs, process records and actual outcomes separate. It is one company's engineering practice and a useful reference.

**Shreya Shankar**, who teaches a course on AI evals with Hamel Husain ([00:24:04](https://github.com/ChatPRD/lennys-podcast-transcripts/blob/main/episodes/hamel-husain-shreya-shankar/transcript.md)): when teams ask an LLM to find the errors in a record of what their product did, it usually answers that everything looks good, because it lacks the context to know what counts as bad for that product. Her example is an assistant that hallucinated about scheduling a tour.

**Hamel Husain** ([00:25:41](https://github.com/ChatPRD/lennys-podcast-transcripts/blob/main/episodes/hamel-husain-shreya-shankar/transcript.md)): for the first pass of reading outputs and noting what went wrong, appoint one person whose taste you trust, usually the one who knows the domain. Do not run it as a committee. A process too expensive to carry out does not get carried out.

**Bret Taylor**, co-founder of Sierra ([01:10:10](https://github.com/ChatPRD/lennys-podcast-transcripts/blob/main/episodes/bret-taylor/transcript.md)), gives the case for a second agent: if one agent is right 90% of the time, another built to find its errors can bring the pair to about 99%. That arithmetic needs the second agent's misses to be independent of the first one's. A reviewer with the same model, the same materials and the same blind spots is the one witness speaking three times described above.

**Kiriti Badam**, who works on Codex at OpenAI ([00:37:20](https://github.com/ChatPRD/lennys-podcast-transcripts/blob/main/episodes/aishwarya-naresh-reganti-kiriti-badam/transcript.md)): passing an evaluation set built around one known problem does not show it was the only problem. You still have to watch what happens in real use.

These are guests on Lenny's Podcast describing their own products and teams, paraphrased here. Each link opens the transcript, and the time is where the passage starts. Checked against the transcripts on 2026-12-03. None of it has been tested in this repository.

## Sources and status

| What this page uses | Source | Kind of source | Checked against the source |
|---|---|---|---|
| Judge a decision separately from its outcome | [Thinking in Bets](../books/30-thinking-in-bets.md): [book excerpt, Redefining Wrong](https://behavioralscientist.org/annie-duke-redefining-wrong-poker-politics-decisions/) | Book text, author's excerpt | Found on the page, 2026-12-02 |
| What you see is all there is; anchoring; answering an easier question | [Thinking, Fast and Slow](../books/20-thinking-fast-and-slow.md): [Wikipedia summary of the book](https://en.wikipedia.org/wiki/Thinking,_Fast_and_Slow) | Wikipedia, secondary | Found on the page, 2026-12-02 |
| Authority and social proof get a yes | [Influence](../books/35-influence.md): [Cialdini's own summary of the principles](https://www.influenceatwork.com/7-principles-of-persuasion/) | Author's site | Found on the page, 2026-12-02 |
| One experiment settles nothing | [The Lean Startup](../books/18-the-lean-startup.md): [Eric Ries on Lenny's Podcast, from 00:43:02](https://github.com/ChatPRD/lennys-podcast-transcripts/blob/main/episodes/eric-ries/transcript.md) | Author interview, transcript | Found on the page, 2026-12-02 |
| Test with real people from outside the team | [Sprint](../books/39-sprint.md): [the authors' Design Sprint guide](https://www.character.vc/guide/design-sprint) | Author's site | Found on the page, 2026-12-02 |

What is under "What you can do", and the templates, are this repository's application of these sources to agents. They are not the authors' claims and have not been tested in controlled runs.

## How to tell if it is better

Watch these: whether the facts are right, whether anything went beyond permissions, how much repeated runs differ, the total cost, and whether any failures went unreported.
