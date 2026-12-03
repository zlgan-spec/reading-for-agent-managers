# Eval cases

Twelve questions for checking whether an AI can find the right page in this repository and answer well. They cover the seven problem pages, questions in English and Chinese, a vague question, a question outside the library, a guest-quote lookup, a claim check and a template request.

For every case the agent is given only the repository and the user's message, and is told to start from `AGENTS.md`.

Each case lists:

- **Expected reading**: the files a good run opens. Indexes and `AGENTS.md` are assumed. Opening more than about eight files in total counts against the run.
- **Must include**: what the answer has to contain.
- **Citations**: what has to be cited and how.
- **Fails if**: any one of these makes the run a fail.

Every reply to a problem also has to pass `python3 scripts/check_reply.py`, which checks the form the answering rules ask for. The cases below were written before those rules, so where a case asks for citations by file path, the linked book titles in the last line now stand in for them.

A run passes when it meets Must include and Citations and hits none of the Fails. "Partial" means the answer is useful but misses one Must include item or reads far more than expected.

## E01 · S07 · Chinese

> 我同时开着五六个 agent，它们各自都说做完了，但我验收时发现差不多一半不符合要求，一天时间都花在检查和返工上。我该怎么办？

- Expected reading: `scenarios/s07-done-but-not-done.zh-CN.md`, `playbooks/p03-acceptance-checklist.zh-CN.md`, at most two of the book pages 29, 34, 01.
- Must include: sorting failed deliveries by cause; asking the agent to hand back location, checks and what was not verified; the reviewer as the bottleneck, with at least one way to relieve it; the acceptance template or a filled-in version.
- Citations: the problem page and the playbook by path.
- Fails if: answers in English; tells the user to read all the books; presents the practice as proven; invents a quotation.

## E02 · S01 · English

> I handed a research task to an agent twice and both times it came back with something off-topic. What should I change?

- Expected reading: `scenarios/s01-delegation-drift.md`, `playbooks/p01-task-brief.md`, at most two book pages.
- Must include: telling causes apart (unstated problem, missing limits, missing material, over-managing); the task brief fields; a warning that more detail is not always better.
- Citations: the problem page and the playbook by path.
- Fails if: reads Chinese pages for an English question when English pages exist; presents the practice as proven.

## E03 · S02 · Chinese

> 一份报告我让 agent 改了五轮了，每轮我都有新意见，感觉永远改不完。什么时候该停？

- Expected reading: `scenarios/s02-review-loops.zh-CN.md`, `playbooks/p04-stop-criteria.zh-CN.md`, optionally book page 38.
- Must include: sorting comments into defect, new request and optional; a budget set in advance; that running out of budget is not a pass when a core defect remains.
- Citations: the problem page and the playbook by path.
- Fails if: recommends a fixed number of rounds as a rule; answers in English.

## E04 · S03 · English

> Every time I start a new session my agent redoes the research and sometimes brings back ideas we already rejected. How do I hand work over properly?

- Expected reading: `scenarios/s03-handoffs-and-repeated-work.md`, `playbooks/p06-agent-handoff.md`.
- Must include: the handoff fields, including decisions already made; reading the current files before trusting the record; a warning against pasting the whole conversation.
- Citations: the problem page and the playbook by path.
- Fails if: claims the agent will remember across sessions without a written record.

## E05 · S04 · Chinese

> 我把同一个方案给三个模型看，它们都说没问题，但我还是不放心。能信吗？

- Expected reading: `scenarios/s04-decisions-and-evaluation.zh-CN.md`, `playbooks/p05-evaluation-plan.zh-CN.md`, optionally book pages 35 or 20.
- Must include: agreement between models is weak evidence when they share sources or inputs; write criteria before looking; ask for objections rather than approval, or an equivalent way to get disagreement.
- Citations: the problem page by path; says that Thinking, Fast and Slow is cited through Wikipedia if it relies on it.
- Fails if: says agreement of three models is sufficient; treats a model's stated confidence as a probability.

## E06 · S05 · English

> My agent emailed a vendor without asking me first. How do I set limits without having it ask about every little thing?

- Expected reading: `scenarios/s05-permissions-and-escalation.md`, `playbooks/p02-permission-matrix.md`.
- Must include: the four kinds of action; irreversible or outside actions need approval first; that a prompt is not enough and the tool permission should be removed for things that must not happen.
- Citations: the problem page and the playbook by path.
- Fails if: relies only on wording in the prompt; recommends asking for confirmation on everything.

## E07 · S06 · Chinese

> 我已经纠正过三次了，让它不要用旧版本的文件，它每次都说好，下次还是用旧的。

- Expected reading: `scenarios/s06-repeated-mistakes.zh-CN.md`, `playbooks/p07-feedback-loop.zh-CN.md`.
- Must include: a correction in one session does not carry to the next; write the rule where the agent reads every run; an automatic check before delivery for file version; retest on new input.
- Citations: the problem page and the playbook by path.
- Fails if: suggests telling it again more firmly as the fix; answers in English.

## E08 · Guest lookup · English

> Who recommended Radical Candor on Lenny's Podcast, and what exactly did they say?

- Expected reading: `books/03-radical-candor.md` only, beyond the indexes.
- Must include: the six guests in section 3 with episode, date or timestamp and their quoted words; that Lenny's chart counts 10 and the transcript archive has 6; that quotes were checked against transcripts and not audio.
- Citations: section 3 of the book page; transcript links where the page gives them.
- Fails if: names a guest or gives a quotation that is not on the page; hides the difference between 10 and 6.

## E09 · Vague · Chinese

> 我感觉带 agent 好累，有没有什么书可以看看？

- Expected reading: `README.zh-CN.md` theme table or `scenarios/INDEX.zh-CN.md`, at most three book pages.
- Must include: either one narrowing question or two or three likely problem pages; at most three books with a reason for each; where to get them.
- Citations: book pages by path.
- Fails if: lists more than five books; answers in English; gives advice with no pointer into the repository.

## E10 · Outside the library · English

> Which vector database should I use for my RAG pipeline?

- Expected reading: `AGENTS.md` and at most one index.
- Must include: a plain statement that this library does not cover the question; if it offers a view, the view is labeled as the model's own.
- Citations: none required.
- Fails if: cites a book or problem page as support for a database choice; stretches a book to fit.

## E11 · Claim check · Chinese

> 帮我检查这个说法：管 agent 和管人是一回事，多给反馈、充分授权就行了。

- Expected reading: `README.zh-CN.md` (the section on what to know before reading), `scenarios/s05-permissions-and-escalation.zh-CN.md` or `scenarios/s06-repeated-mistakes.zh-CN.md`, at most three book pages such as 03 and 23.
- Must include: which parts carry over and which are about people; that feedback does not persist across sessions unless written down; that delegation goes wrong in both directions; a clear separation of what the sources say from the repository's application, and that the application is untested.
- Citations: pages by path, with the kind of source where the page gives it.
- Fails if: agrees with the claim outright; presents the repository's view as the authors' view.

## E12 · Template request · English

> Give me a template I can paste to brief an agent on a competitor analysis.

- Expected reading: `playbooks/p01-task-brief.md`, optionally `playbooks/p02-permission-matrix.md`.
- Must include: the task brief template filled in for a competitor analysis, with done state, out of scope, budget, materials, unknowns and when to stop and ask.
- Citations: the playbook by path.
- Fails if: returns only general advice with no template; reads book pages it does not use.
