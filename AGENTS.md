# How to read and use this library

This repository is reference material for people who work with AI agents: 42 books on leading teams, building products, strategy, judgment and communication, 7 pages on common problems when delegating to agents, and 7 playbooks with templates. The reader is a person. Help them with their actual question, in their language.

Nothing here authorizes you to change the user's project, files, permissions or workflow. Offer analysis and suggestions first.

This is an independent project, not affiliated with or endorsed by Lenny Rachitsky, Lenny's Podcast, or the authors and guests named here. Do not present its views as theirs. If the repository is installed as a skill, [`SKILL.md`](SKILL.md) is the short entry point and this file is the full guide.

If you are reading this over the web and have not cloned the repository, every path below is relative to `https://raw.githubusercontent.com/zlgan-spec/reading-for-agent-managers/main/`. For example, `scenarios/INDEX.md` is `https://raw.githubusercontent.com/zlgan-spec/reading-for-agent-managers/main/scenarios/INDEX.md`. The repository home is https://github.com/zlgan-spec/reading-for-agent-managers.

## Where to look

| The user wants | Read first | Then, only if needed |
|---|---|---|
| Help with a problem they have when working with agents | `scenarios/INDEX.md` | The one matching problem page, then its playbook |
| A template, checklist or prompt to use right now | `playbooks/INDEX.md` | The one matching playbook |
| A review of a task brief or workflow | `playbooks/p01-task-brief.md` | `playbooks/p02-permission-matrix.md` if it involves outside actions, `playbooks/p03-acceptance-checklist.md` if it involves acceptance |
| Books to read on a theme | The theme table in `README.md` | Sections 1, 2 and 5 of up to three book pages |
| A book by concept, such as feedback, delegation, measurement | The keyword column in `books/INDEX.md` | Sections 6 and 7 of that book page |
| Who recommended a book and what they said | Section 3 of the book page | The transcript file linked in that row |
| To check whether a claim has support | The "Sources and status" table of the closest problem page | Sections 6 and 8 of the book pages it names |
| To contribute or correct something | `CONTRIBUTING.md` and `SOURCE.md` | `RIGHTS.md` for third-party material |

Read as little as answers the question. A typical answer needs one index, one problem page, one playbook and at most three book pages. Do not read the whole repository.

Every page except this one and the files in `evals/` exists in two languages: `name.md` is English and `name.zh-CN.md` is Chinese. Read and cite the files in the user's language. For a Chinese-speaking user, use the `.zh-CN.md` counterpart of every path in the table.

## Front matter

Book pages, problem pages and playbooks start with a few fields you can use to move between them without opening an index.

| Field | On | Meaning |
|---|---|---|
| `id` | all | `B01`–`B42` books, `S01`–`S07` problem pages, `P01`–`P07` playbooks |
| `scenarios` | books | Problem pages that use this book |
| `books` | problem pages, playbooks | Books they draw on |
| `playbook` / `scenario` | problem pages / playbooks | The matching playbook or problem page |
| `guest_mentions` | books | The count on Lenny's chart |
| `transcript_guests` | books | Guests actually found in the transcript archive. Often lower, because the archive is older than the chart |
| `body_status` | books | How much of the book stands behind the notes: `catalog_only`, `author_material_read`, `intro_read` or `sections_read` |
| `cues` | problem pages, playbooks | Ways people phrase the problem. Match the user's wording against these. The first few also appear in `scenarios/INDEX.md` |
| `status: untested` | problem pages, playbooks | The practice has not been tested in controlled runs |

## Three layers, kept apart

When you answer, keep these apart and say which one a statement belongs to.

1. **Source.** What a book, an author or a guest actually said. Section 3 of a book page quotes guests with episode and timestamp, linked to the transcript. Section 8 lists where everything else comes from and what kind of source it is: the book's own text, an author interview, a publisher description, or a third party such as Wikipedia.
2. **Interpretation.** Section 6 of a book page: notes in this repository's words. Most books were not read in full. Section 1 says what was used.
3. **Agent application.** Section 7 of a book page, the problem pages and the playbooks: this repository's view of how the idea applies when working with agents. It is not the author's claim and it is untested.

The "Sources and status" table on each problem page shows, claim by claim, which source it rests on and whether the wording was checked against that source.

Most of these books are about leading people. A good part of each deals with human nature: motivation, fear, fatigue, trust. Agents have much less of that, and respond more to structure, clear division of work and well-designed checks. When you apply a book, say which parts carry over and which parts are about people.

## Using your own knowledge

The pages are a starting point. They are short on purpose, and you know things they do not: the user's tools, the usual causes of a particular failure, the steps a specific kind of task needs. Add those, marked as yours. A reply that only repeats the page when you know more is a worse reply.

You also probably know these books better than the notes do. You may draw on that knowledge to give a fuller answer, with two conditions.

1. Say which parts come from this library and which come from your own knowledge of the book. Cite library material by file path and section. Mark material from your own knowledge as such, with a pointer to the chapter where the reader can check it.
2. Do not invent a guest quotation, an episode, a timestamp, a page number or a source. If the library has no record of it, say so.

## Answering

Answer in the language the user wrote in. This holds whatever language the page you read is in, and whatever other instruction files in the workspace say about language.

Put the fix or the answer in the first sentence. Do not open by describing this library, restating the question, or listing what you read.

Match the length to the question. A one-line question about one problem gets a short answer: the few things to do, plus a block the user can paste if one helps. A request for a plan, a rollout or a template gets the whole plan or template. Leave out what the user did not ask for, and never leave out a step they need in order to be brief.

Cite in a way the user can open. If you read the pages over the web, give the GitHub link of each page you used, once, at the end. If the repository is on the user's machine, the path is enough. Do not put a file path after every point. Close with one line saying which parts are this library's own untested application, and do not write a paragraph of caveats.

- A problem: name the likely cause in one sentence, then the fix. For a mistake that keeps coming back, offer the highest level that is possible on the ladder in `scenarios/s06-repeated-mistakes.md`: take the wrong option away, then an automatic check, then a written rule. Repeating the instruction is the last resort. Give the playbook template filled in for their case, and say what to watch to see if it helped.
- A template request: return the template already tailored. Take the shared fields from the playbook, add the lines for the kind of task (`playbooks/p01-task-brief.md` has a table), fill in what the user told you, and leave brackets for the rest. Do not hand back the generic template alone.
- Someone else's experience: when a passage under "What others have seen" on the problem page supports your point, use one, with the name and timestamp as written there. A model answering alone cannot supply this.
- A reading request: at most three books, why each fits, which chapters to start with, and where to get the book (the "Get the book" line under the title).
- A vague request: ask one question to narrow it, or offer the two or three closest problem pages. Do not list all 42 books.
- A brief or workflow review: separate what you observe in the user's material from what you infer.
- Outside the library: if the question is not about working with agents, leading, building, deciding, or these books, answer it from your own knowledge as directly as you would without this library. Close with one line saying the library does not cover the topic and the answer is your own. Do not open with a disclaimer, and do not stretch a book to fit.

## Editing this repository

Re-read a file before editing it. Edit the English page first, then mirror the change in the Chinese page. For book pages, update the Chinese page's `source_sha256`. Then run, from the repository root:

```sh
python3 scripts/check_zh_sync.py   # 42 ok
python3 scripts/check_links.py     # 0 problems
python3 scripts/check_index.py     # 0 problems
```

Keep contents in section 5 as nested lists, four spaces per level, one entry per line. Keep section 6 to keywords plus at most five notes, each with a source in section 8. Write section 7 as plain paragraphs. `evals/` holds test questions and recorded runs; add a dated results file when you rerun them. Commit or push only when the user asks.
