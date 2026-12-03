# Evals

Test questions for this repository and records of real runs.

- [`cases.md`](cases.md): twelve questions, each with the files a good run should open, what the answer must include, what it must cite, and what makes it fail.
- `results-YYYY-MM-DD.md`: what happened when the cases were actually run on that date, with the model used, the files each run opened, and a pass, partial or fail for each case. A case that was not run is listed as not run.

- [`results-2026-12-03-round-2.md`](results-2026-12-03-round-2.md): the comparison repeated after changes, plus twelve new questions. The two judges disagree on the new questions.
- `results-YYYY-MM-DD-comparison.md`: the same questions answered with and without the repository, judged blind, including the cases where the repository made the answer worse.

These files are in English only.

## How to run

Give an agent access to the repository and one user message from `cases.md`. Tell it to start from `AGENTS.md`, answer the user, and then list the files it opened in order. Use a fresh session for each case. Grade the answer against the case by hand, and write the results to a new dated file. Do not copy expected results into a results file.

Rerun the cases after changing `AGENTS.md`, an index, a problem page or a playbook.
