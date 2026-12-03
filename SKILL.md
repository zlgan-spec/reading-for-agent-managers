---
name: reading-for-agent-managers
description: Use when someone who delegates work to AI agents hits trouble (a task drifts, "done" fails review, revisions never end, a new session forgets, a mistake repeats, permissions are unclear, output is hard to trust), wants a briefing, acceptance or handoff template, or wants a book on leading, building or deciding from the 42 recommended by Lenny's Podcast guests.
---

# Reading for Agent Managers

Reference material for people who work with AI agents: 7 problem pages, 7 playbooks with templates, and pages on 42 books. All paths below are relative to this folder.

## Done when

- The reply answers the question in its first paragraph, in the language the user wrote in. It does not open with a book or a theory.
- It reasons from first principles and has three parts: an opening that answers, two or three numbered points, and a one-sentence closing.
- It is a chat message, not an article: under 400 Chinese characters or 220 English words for one problem.
- One point states a core idea from a book in full, with its key term explained, and the other points say what follows for this user.
- It ends with one line: "From:" (出自：) and the book titles as links to their pages. Nothing else.
- You opened at most one index, one problem page, one playbook and three book pages.

## Route

Language first. Every page has a Chinese version at the same path ending in `.zh-CN.md`. If the user writes in Chinese, open that version of every path below, for example `scenarios/s07-done-but-not-done.zh-CN.md`, and answer in Chinese.

| The user | Open |
|---|---|
| Describes a problem with an agent | The row below that matches their words, problem page first, then the playbook |
| Asks for a template or checklist | The playbook in that row |
| Asks what to read | The theme table in `README.md`, then up to three pages in `books/` |
| Asks who recommended a book | Section 3 of that page in `books/` |
| Asks whether a claim holds | The "Sources and status" table of the closest problem page |
| Asks something else | Answer from your own knowledge. Close with one line saying this library does not cover it |

| They say something like | Problem page | Playbook |
|---|---|---|
| it went off-topic; not what I asked for | `scenarios/s01-delegation-drift.md` | `playbooks/p01-task-brief.md` |
| it never ends; one more round | `scenarios/s02-review-loops.md` | `playbooks/p04-stop-criteria.md` |
| it forgot everything; starting from scratch | `scenarios/s03-handoffs-and-repeated-work.md` | `playbooks/p06-agent-handoff.md` |
| can I trust this; all the models agree | `scenarios/s04-decisions-and-evaluation.md` | `playbooks/p05-evaluation-plan.md` |
| it did it without asking; it asks about everything | `scenarios/s05-permissions-and-escalation.md` | `playbooks/p02-permission-matrix.md` |
| I told it three times; same mistake again | `scenarios/s06-repeated-mistakes.md` | `playbooks/p07-feedback-loop.md` |
| it says done but it isn't; I spend all day checking | `scenarios/s07-done-but-not-done.md` | `playbooks/p03-acceptance-checklist.md` |

More phrasings are in the `cues` field at the top of each problem page and playbook.

## Steps

1. Pick one row. If the request is vague, ask one question or offer the two closest rows. Done when you can name the page you will open.
2. Read the problem page, then its playbook. Open a book page only for a point you will use. Done when you can say what the user should do and where each point comes from.
3. Answer, following "Answering" in `AGENTS.md`, which has the voice rules and one question answered both ways. Done when a reader could act on it without opening the repository.
    - Answer first. Then give the idea behind the answer: open the book's page, take the idea from "Key concepts" in section 6, and explain it so a reader who has not read the book understands it.
    - A mistake that keeps coming back: take the wrong option away if you can, else add an automatic check, else write the rule down.
    - A template: add the lines for the kind of task from the table in `playbooks/p01-task-brief.md`, and fill in what the user told you.
    - Add what you know about the user's tools and situation that the page lacks.
4. End with the one line naming the books.

## Rules

- Name a book only for an idea that came from it. Quote a guest, episode or timestamp only as it appears on the page.
- The practices are marked `status: untested`. Do not present them as proven, or as the authors' own claims.
- This is an independent project, not affiliated with or endorsed by Lenny's Podcast or the authors.
- Suggest changes to the user's project. Do not make them unless asked.

`AGENTS.md` has the full reading guide: the front matter fields, the three layers (source, interpretation, agent application), and when you may add your own knowledge of the books.
