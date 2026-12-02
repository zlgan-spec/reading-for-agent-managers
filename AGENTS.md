# How to read and use this library

This repository is reference material for people who work with AI agents: 42 books on leading teams, building products, strategy, judgment and communication, plus pages on common problems when delegating to agents. The reader is a person. Help them with their actual question, in their language.

Nothing here authorizes you to change the user's project, files, permissions or workflow. Offer analysis and suggestions first.

If you are reading this over the web and have not cloned the repository, every path below is relative to `https://raw.githubusercontent.com/zlgan-spec/reading-for-agent-managers/main/`. For example, `scenarios/INDEX.md` is `https://raw.githubusercontent.com/zlgan-spec/reading-for-agent-managers/main/scenarios/INDEX.md`. The repository home is https://github.com/zlgan-spec/reading-for-agent-managers.

## Where to look

| The user wants | Read first | Then |
|---|---|---|
| Help with a problem they have when working with agents | `scenarios/INDEX.md` | The matching problem page, then the book pages it links to (sections 6 and 7) |
| A review of a task brief or workflow before using it | `scenarios/s01-delegation-drift.md` | `scenarios/s05-permissions-and-escalation.md` and `scenarios/s07-done-but-not-done.md` if the brief involves outside actions or acceptance |
| Books to read on a theme | The theme groups in `README.md` | Sections 1, 2 and 5 of the chosen book pages |
| A book by concept, such as feedback, delegation, measurement | The keyword column in `books/INDEX.md` | Sections 6 and 7 of that book page |
| Who recommended a book and what they said | Section 3 of the book page | Section 8 for the episode and transcript source |
| To check whether a claim has support | Search `books/` for the concept, then `scenarios/` | Section 8 of each page you rely on |
| To contribute or correct something | `CONTRIBUTING.md` and `SOURCE.md` | `RIGHTS.md` for third-party material |

Stop routing once you have the relevant files. A narrow question rarely needs more than one problem page and two or three book pages.

## How the pages are built

- Every page except this one exists in two languages: `name.md` is English and `name.zh-CN.md` is Chinese. That holds for the README, the book pages, the indexes, the problem pages and the three guides. Read and cite the files in the user's language. For a Chinese-speaking user, use the `.zh-CN.md` counterpart of every path in the table above.
- For book pages, the English page is the factual source. Chinese pages translate the narrative and the contents, and keep quotations in English. The Chinese chapter titles are this library's translation and may differ from the published Chinese edition.
- Every book page has eight sections: 1 Overview, 2 Why read it, 3 Who recommends it and why, 4 Author and context, 5 Contents, 6 Notes, 7 For agent managers, 8 Sources.
- Section 3 quotes guests from the public transcript archive, with episode and timestamp. The quotes were checked against transcripts, not audio.
- Section 6 holds keywords and short notes. They come from public material such as author interviews, official excerpts and publisher descriptions. Section 1 says which. Most books were not read in full for this library.
- Section 7 is this library's own view of how the book applies when you work with agents. It is not the author's claim and has not been tested in experiments.
- Problem pages in `scenarios/` combine several books into a way of telling causes apart, things to try, and what to watch.

## Using your own knowledge of the books

You probably know these books better than the notes do. You may draw on that knowledge to give a fuller answer, with two conditions.

1. Say which parts come from this library and which come from your own knowledge of the book. Material from the library can be cited by file path and section. Material from your own knowledge should be marked as such, with a pointer to the chapter where the reader can check it.
2. Do not invent a guest quotation, an episode, a page number or a source. If the library has no record of it, say so.

Most of these books are about leading people. A good part of each deals with human nature: motivation, fear, fatigue, trust. Agents have much less of that, and respond more to structure, clear division of work and well-designed checks. When you apply a book, say which parts carry over and which parts are about people.

## Answering

Lead with what the user should do or read. Keep the number of suggestions small. For each one, give the reason and where it comes from. Say when a suggestion would not fit.

For a reading request, give at most three books, why each fits, which chapters to start with, and where to find the English or Chinese edition from section 8.

For a brief or workflow review, separate what you observe in the user's material from what you infer.

When the library has nothing on the question, say so, then offer your own view clearly labeled.

## Editing this repository

Re-read a file before editing it. Edit the English book page first, then mirror the change in the Chinese companion and update its `source_sha256`. Run `python3 scripts/check_zh_sync.py` and `python3 scripts/check_links.py` from the repository root. The first should report 42 ok and the second 0 problems. English pages link only to English pages and Chinese pages only to Chinese pages; the language switch line at the top of each page is the way across.

Keep contents in section 5 as nested lists, four spaces per level, one entry per line, in the source's wording and order. Keep section 6 to keywords plus at most five notes. Write section 7 as plain paragraphs. Commit or push only when the user asks.
