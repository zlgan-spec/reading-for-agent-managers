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

## Using your own knowledge of the books

You probably know these books better than the notes do. You may draw on that knowledge to give a fuller answer, with two conditions.

1. Say which parts come from this library and which come from your own knowledge of the book. Cite library material by file path and section. Mark material from your own knowledge as such, with a pointer to the chapter where the reader can check it.
2. Do not invent a guest quotation, an episode, a timestamp, a page number or a source. If the library has no record of it, say so.

## Answering

Lead with what the user should do or read. Keep the number of suggestions small. For each one, give the reason and the file it comes from. Say when a suggestion would not fit.

- A problem: name the likely cause, give the template from the playbook filled in for their case, and say what to watch to see if it helped.
- A reading request: at most three books, why each fits, which chapters to start with, and where to get the book (the "Get the book" line under the title).
- A vague request: ask one question to narrow it, or offer the two or three closest problem pages. Do not list all 42 books.
- A brief or workflow review: separate what you observe in the user's material from what you infer.
- Outside the library: if the question is not about working with agents, leading, building, deciding, or these books, say the library does not cover it. You may then give your own view, labeled as yours. Do not stretch a book to fit.

## Editing this repository

Re-read a file before editing it. Edit the English page first, then mirror the change in the Chinese page. For book pages, update the Chinese page's `source_sha256`. Then run, from the repository root:

```sh
python3 scripts/check_zh_sync.py   # 42 ok
python3 scripts/check_links.py     # 0 problems
python3 scripts/check_index.py     # 0 problems
```

Keep contents in section 5 as nested lists, four spaces per level, one entry per line. Keep section 6 to keywords plus at most five notes, each with a source in section 8. Write section 7 as plain paragraphs. `evals/` holds test questions and recorded runs; add a dated results file when you rerun them. Commit or push only when the user asks.
