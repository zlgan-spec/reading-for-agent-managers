# How to add and correct things

**English** · [中文](CONTRIBUTING.zh-CN.md)

[Home](README.md)

Corrections to book information, sources that can be checked, real problems from working with agents, and cases where a practice does not hold are all welcome. First look for a page that already covers it, and edit that page.

## What you can contribute

| Type | What to provide |
|---|---|
| Book information fix | What is wrong, which edition, a source that opens |
| Reading link | Language; full text, sample or purchase; whether it is the author's or publisher's official page |
| Note | Which edition and chapter you read, a summary in your own words, the source link |
| Guest recommendation | Episode title, date, timestamp, their words |
| A problem with agents | The specific task, where it got stuck, what you tried, whether the material can be public |
| Counterexample | Which practice on which page, when it fails, what you observed |

## Say this when you submit

```text
What I am adding or correcting:
Source, edition and exact location:
Established facts:
My own reading or inference:
What I am unsure of:
```

## Rules for book pages

- Edit the English page first, then the Chinese page. Update the Chinese page's `source_sha256` and run `python3 scripts/check_zh_sync.py`, `python3 scripts/check_links.py` and `python3 scripts/check_index.py`.
- Section 5 uses nested lists, four spaces per level, one entry per line, in the source's wording and order. Do not fill in levels the source lacks.
- Section 6 is keywords plus the key concepts the book is known for, with no limit on how many. Explain each for a reader who has not read the book, and give each a source.
- Section 7 is plain paragraphs. Start from something specific the book says, say how it applies when working with agents, and say which parts are about people and do not carry over. No sub-headings, and do not repeat disclaimers.
- Novels and biographies do not need a practice forced out of them.
- English pages link to English pages and Chinese pages to Chinese pages. The language switch at the top of each page is the way across.

## Do not submit

Unauthorized full texts, scans, complete translations or paid material; data from private projects or other people's personal information; content written only from an AI summary without reading the source.

The original 42 stay complete and the mention counts do not change. To suggest a book outside the list, put it on the relevant problem page and say it is not one of the 42.

Contributions are published under the repository's terms: [CC BY 4.0](LICENSE-CONTENT.md) for writing and the [MIT License](LICENSE) for scripts. Please confirm you have the right to provide them. For third-party content, see [RIGHTS.md](RIGHTS.md).
