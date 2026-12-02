# Sources and how things were checked

**English** · [中文](SOURCE.zh-CN.md)

[Home](README.md)

Last checked: 2026-12-02.

## Where each part comes from

| Content | Source | Limits to know about |
|---|---|---|
| The list, authors, mention counts | The chart in [Lenny Rachitsky's post](https://x.com/lennysan/status/2127506882172731486), 2026-11-30 | Counts show where the list comes from. They are not a ranking |
| Who recommends it, in their words (section 3) | The public [episode transcript archive](https://github.com/ChatPRD/lennys-podcast-transcripts), through 2026-01-11 | Checked against transcripts, not audio. The archive is older than the chart, so the number of guests found is often lower than the count on the chart |
| Author and context (section 4) | Publisher pages, author sites, pages of the author's institution, Wikipedia | The specific source is in section 8 of each page |
| Contents (section 5) | Publishers, library catalogs, Open Library and similar records, official online editions | Listed to the depth the source gives. Nothing is filled in |
| Notes (section 6) | Author interviews, official samples and free chapters, publisher descriptions, guests' accounts on the show | Section 1 of each page says what was used. Most books were not read in full. Not every note has its source listed line by line in section 8. Corrections are welcome |
| For agent managers (section 7), problem pages | Written for this repository | A view of what happens when methods for leading people are moved to agents. No controlled experiments were run |

In section 3, a guest's direct recommendation, a passing mention, an author talking about their own book, and the host's own mentions are recorded separately. The last two do not count as guest recommendations.

## English and Chinese pages

The English page `books/NN-slug.md` is the factual source, and `books/NN-slug.zh-CN.md` is its Chinese companion. The Chinese narrative and contents are translations. Guest quotations stay in English. Chapter titles in the Chinese contents are this repository's translation and may differ from the published Chinese edition.

Each Chinese page records the English file it follows and that file's hash. After changing an English page, update the Chinese page and its `source_sha256`, then run:

```sh
python3 scripts/check_zh_sync.py
```

A matching hash shows the two versions line up. It does not show the translation is right.

## Editions

English and Chinese editions of the same book may have been published years apart, and the chart does not say which edition a guest read. Section 8 of each page gives the English edition used here and the Chinese edition record. Where no Chinese edition or free full text was found, that means it was not confirmed, not that none exists.

## Sources not used

No pirated or unattributed full texts. Officially free editions are linked at their original site.
