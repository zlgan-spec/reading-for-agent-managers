# Evals

Test questions for this repository and records of real runs.

- [`cases.md`](cases.md): twelve questions, each with the files a good run should open, what the answer must include, what it must cite, and what makes it fail.
- `results-YYYY-MM-DD.md`: what happened when the cases were actually run on that date, with the model used, the files each run opened, and a pass, partial or fail for each case. A case that was not run is listed as not run.

- [`results-2026-12-03-round-2.md`](results-2026-12-03-round-2.md): the comparison repeated after changes, plus twelve new questions. The two judges disagree on the new questions.
- `results-YYYY-MM-DD-comparison.md`: the same questions answered with and without the repository, judged blind, including the cases where the repository made the answer worse.

## Checking the form of a reply

`scripts/check_reply.py` checks one or more saved replies against the answering rules in `AGENTS.md`:

```sh
python3 scripts/check_reply.py reply.md
python3 scripts/check_reply.py --template reply.md   # the user asked for a template or a prompt
```

It fails a reply that:

- does not end with one line, `From:` or `出自：`, followed by book titles linked to their pages in the reply's language and separated by `, `;
- opens with a numbered point, or names a book in its opening paragraph;
- has fewer than two or more than three numbered points, or a point that does not open with a bold phrase;
- has bold text anywhere else, a heading, or a block to paste when no template was asked for;
- has no closing sentence after the points, or more than one;
- runs over 400 Chinese characters or 220 English words before the last line;
- says the practice is untested or the library's own, offers further help, or uses a Chinese dash, corner quotes or a not-this-but-that contrast.

Each of these began as a correction the owner made while reading sample replies on 2026-12-03. The script checks form only. It cannot tell whether the advice is right or whether the idea is explained well, so a reply that passes still needs reading.

These files are in English only.

## How to run

Give an agent access to the repository and one user message from `cases.md`. Tell it to start from `AGENTS.md`, answer the user, and then list the files it opened in order. Use a fresh session for each case. Grade the answer against the case by hand, and write the results to a new dated file. Do not copy expected results into a results file.

Rerun the cases after changing `AGENTS.md`, an index, a problem page or a playbook.
