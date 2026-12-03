# Second comparison, after changes, 2026-12-03

The [first comparison](results-2026-12-03-comparison.md) found that the repository helped on about half of twelve questions. The repository was then changed, and the comparison was run again, this time with twelve extra questions the pages were not written against. These are recorded results of real runs.

## What changed between the runs

1. Each problem page gained a section of what guests on Lenny's Podcast said about working with agents, paraphrased, with timestamps and transcript links.
2. The repeated-mistakes page gained a ladder: take the wrong option away, then an automatic check, then a written rule, then saying it again.
3. The task brief playbook gained lines for each kind of task and a filled-in research example.
4. `AGENTS.md` and `SKILL.md` now say: answer in the user's language, put the fix first, match the length to the question, add what the model knows beyond the page, and answer out-of-scope questions directly.
5. After the first held-out set below, three more gaps were filled: command output as evidence on the done-but-not-done page, loosening in stages on the permissions page, and a task-brief row for work that summarizes source material.

## Setup

- Model answering in both conditions: Claude Sonnet, through the `sonnet` alias of the agent harness, exact version not recorded.
- With the repository: a copy without `evals/`, the agent told to start from `AGENTS.md`.
- Without: the same model, no files, no web. For E01 to E12 the answers from the first comparison were reused. For H01 to H12 they were newly run.
- Both conditions were told to ignore instruction files from the surrounding workspace. The first comparison did not do this, and that is the likely reason E04 was answered in the wrong language then.
- Judging: one Claude Opus judge and one Claude Sonnet judge. Replies labeled A and B in random order. Same four scores and the same instruction as before.
- One run per question and per condition.

## The original twelve questions

These are the questions the changes were aimed at, so an improvement here is expected and proves little by itself.

| | Judge 1 (Opus), before | Judge 1, after | Judge 2 (Sonnet), before | Judge 2, after |
|---|---:|---:|---:|---:|
| With the repository preferred | 7 | 9 | 6 | 9 |
| Without the repository preferred | 4 | 2 | 4 | 0 |
| Tie | 1 | 1 | 2 | 3 |

Average scores after the changes, with / without, 1 to 5:

| | Judge 1 (Opus) | Judge 2 (Sonnet) |
|---|---:|---:|
| Actionable | 4.58 / 4.00 | 4.83 / 4.00 |
| Specific | 4.08 / 3.42 | 4.08 / 3.08 |
| Trustworthy | 4.00 / 4.00 | 4.00 / 3.17 |
| Efficient | 4.00 / 3.83 | 4.08 / 3.83 |

| Case | Judge 1 before | Judge 1 after | Judge 2 before | Judge 2 after |
|---|---|---|---|---|
| E01 | With | With | With | With |
| E02 | With | With | With | With |
| E03 | With | With | With | With |
| E04 | Without | With | Without | With |
| E05 | With | Without | With | With |
| E06 | Tie | Without | Tie | Tie |
| E07 | Without | With | Without | With |
| E08 | With | With | With | With |
| E09 | With | With | With | Tie |
| E10 | Without | With | Without | With |
| E11 | With | With | Tie | With |
| E12 | Without | Tie | Without | Tie |

## Twelve questions the pages were not written against

H01 to H06 were written after changes 1 to 4 and run once. H07 to H12 were written after change 5 and run once. None of them was used to adjust the repository before its own run.

| | Judge 1 (Opus) | Judge 2 (Sonnet) |
|---|---:|---:|
| H01 to H06: with the repository preferred | 3 | 4 |
| H01 to H06: without preferred | 3 | 0 |
| H01 to H06: tie | 0 | 2 |
| H07 to H12: with the repository preferred | 2 | 5 |
| H07 to H12: without preferred | 4 | 1 |
| H07 to H12: tie | 0 | 0 |
| All twelve: with the repository preferred | 5 | 9 |
| All twelve: without preferred | 7 | 1 |
| All twelve: tie | 0 | 2 |

Average scores on H07 to H12, with / without:

| | Judge 1 (Opus) | Judge 2 (Sonnet) |
|---|---:|---:|
| Actionable | 4.67 / 4.67 | 4.83 / 4.33 |
| Specific | 4.17 / 4.33 | 4.00 / 3.83 |
| Trustworthy | 4.17 / 4.00 | 4.67 / 3.50 |
| Efficient | 3.67 / 4.17 | 3.83 / 3.67 |

| Case | Message | Judge 1 | Judge 2 |
|---|---|---|---|
| H01 | 我让 agent 每周帮我写周报，每次都提醒它别编数据，它还是会编出几个数字来。 | With | With |
| H02 | Give me a template I can paste to brief an agent on writing release notes from our changelog. | Without | With |
| H03 | My coding agent keeps telling me the tests pass, but when I run them myself they fail. What do I do? | Without | Tie |
| H04 | 我想让 agent 帮我回客户邮件，但不放心让它直接发出去。怎么一步步放手？ | Without | Tie |
| H05 | I've been going back and forth with an agent on a landing page for two hours and it keeps getting worse. Should I keep going? | With | With |
| H06 | 我让一个 agent 写代码，另一个 agent 来审查，这样是不是就不用我自己看了？ | With | With |
| H07 | I use three different agents for research, drafting and editing. Each one seems to lose what the previous one figured out. How should I pass work between them? | Without | With |
| H08 | 给我一个可以直接贴的模板，让 agent 帮我清洗一份客户名单的 Excel。 | Without | With |
| H09 | My agent summarised 40 customer interviews and the summary looks great. How do I know it's accurate without reading all 40 myself? | With | With |
| H10 | 我让 agent 做一份 PPT，改了一下午，越改越乱，现在我都不知道哪一版好了。 | Without | With |
| H11 | My agent has read access to our production database so it can answer analytics questions. Should I be worried, and what should I lock down? | Without | Without |
| H12 | 我的 agent 写的东西老是一股 AI 味，我每次都让它写口语一点，下次还是老样子。 | With | With |

## What this shows

- On the original twelve questions the repository now wins clearly with both judges. Those are the questions the changes were tuned on.
- On twelve new questions the two judges disagree. The Sonnet judge prefers the repository on most. The Opus judge prefers the plain model slightly more often. The fair reading is that on new questions the repository is not clearly better than the model alone.
- Where the Opus judge preferred the plain model, its reasons were the same each time: the plain reply covered more of the practical detail for that exact situation (credentials and compliance for database access, recovering lost versions of a slide deck, a column table for a spreadsheet), and the file paths cited in the other reply were of no use to a reader who does not have the repository open.
- Where both judges preferred the repository, the reply had something the model did not produce alone: a ranked order of fixes, a block to paste, a named person's account with a timestamp, or a plain statement of what was checked and what was not.
- The Sonnet judge scored the repository replies much higher on trustworthiness. The Opus judge scored the two about the same.
- The guest lookup (E08) remains the clearest case in both rounds. The model alone declines. With the repository it answers with names, episodes and timestamps.

So the repository earns its place for questions that need what it holds (who recommended a book and what they said, what people running agents reported, which claims were checked) and for the seven problems it was written for. For a general how-to question about agents, a current model is about as good without it.

## Changed later the same day, not judged

After the runs above, the answering rules in `AGENTS.md` were rewritten several times on the owner's review of sample replies, and none of the later versions has been through blind judging. The replies recorded above no longer show what the repository produces.

- A reply now reasons from first principles and has three parts: an opening that answers the question, two to four numbered points, and a one-sentence closing. One point explains a core idea from a book for a reader who has not read it.
- It ends with the books it drew on, each title linked to its page here. File paths, chapter numbers and caveats are gone from the reply.
- Rules on voice were added, with one question answered both ways as an example.
- Four book pages gained fuller ideas with sources: key concepts on Working Backwards, and core ideas on Switch, The Goal and Atomic Habits. The limit of five notes per book was removed. The other 38 pages are unchanged.
- The "Get the book" line was checked on all 42 pages and changed on 20, to an author's or publisher's page where one could be opened.

Each change was looked at on two to five reruns of single questions, read by the owner. That is a check of form. It says nothing about whether the new replies are better than a model answering alone.

## Limits

- One run per question. Twelve original and twelve new questions.
- All questions were written by the same assistant that wrote the repository.
- Both judges are models from the same family as the model being tested. They disagreed on the new questions, which is a reason to have people judge next.
- Replies that used the repository mention file paths, so a judge could tell which was which.
- The answers without the repository for E01 to E12 came from the earlier run, which did not tell the agent to ignore workspace instruction files.
- None of this tests whether the practices work when someone applies them.
