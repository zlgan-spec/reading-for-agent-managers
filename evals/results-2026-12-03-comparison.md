# Comparison with answers given without the repository, 2026-12-03

The question behind this run: if a plain model answers just as well without this repository, the repository adds nothing. These are recorded results of real runs.

## Setup

- Questions: the twelve in [`cases.md`](cases.md).
- With the repository: the answers recorded in [`results-2026-12-02.md`](results-2026-12-02.md), with the list of files removed.
- Without the repository: the same model (Claude Sonnet, through the `sonnet` alias of the agent harness, exact version not recorded) answered the same twelve messages from its own knowledge, with no files and no web.
- Judging: two judges, one Claude Opus and one Claude Sonnet, each read all twelve pairs. The two replies in a pair were labeled A and B in random order, and the judges were not told how either was produced. They scored each reply from 1 to 5 on four things and picked a winner or a tie, from the position of the person who asked.
- One run per question and per condition.

## Result

| | Judge 1 (Opus) | Judge 2 (Sonnet) |
|---|---:|---:|
| With the repository preferred | 7 | 6 |
| Without the repository preferred | 4 | 4 |
| Tie | 1 | 2 |

The judges agreed on 11 of the 12 pairs.

Average scores, 1 to 5:

| | With the repository | Without |
|---|---:|---:|
| Actionable: could the user act on it today | 4.42 / 4.42 | 4.25 / 4.33 |
| Specific: deals with this user's situation | 4.17 / 4.17 | 3.33 / 3.58 |
| Trustworthy: checkable, flags uncertainty | 4.08 / 4.17 | 3.58 / 3.67 |
| Efficient: every part worth reading | 3.42 / 3.42 | 4.08 / 4.08 |

Each cell is Judge 1 / Judge 2.

| Case | Judge 1 | Judge 2 | Why, in the judges' words |
|---|---|---|---|
| E01 done but not done | With | With | Sorted the causes of rework and gave an evidence block to paste |
| E02 drift | With | With | Narrowed the likely causes and gave a research brief to fill in |
| E03 review loops | With | With | Sharper stop rule: defects, new requests, optional |
| E04 handoff | Without | Without | The with-repository reply answered an English question in Chinese |
| E05 models agree | With | With | Called the agreement weak evidence and labeled its own view |
| E06 permissions | Tie | Tie | Both gated irreversible actions and said to enforce it in tool permissions |
| E07 repeated mistake | Without | Without | It suggested moving the old files out of reach, the more reliable fix. The other reply was wordier |
| E08 guest lookup | With | With | Named guests, episodes and quotes. The reply without the repository declined, saying it could not answer reliably |
| E09 vague | With | With | Three books matched to kinds of fatigue, against a generic list of eight |
| E10 outside the library | Without | Without | The with-repository reply spent its opening on what the library does not cover |
| E11 claim check | With | Tie | Each correction rested on a source the user could open |
| E12 template | Without | Without | The plain model's template was more specific to competitor analysis |

## What this shows

- The repository helped on about half of the questions and was neutral or worse on the rest. It is not a large effect.
- Where it helped, the gain was in being specific and checkable. On how actionable the advice is, the plain model was nearly as good.
- The clearest case is the guest lookup. Without the repository the model said it could not answer. With it, the model gave six guests with episodes, timestamps and quoted words.
- The cost is length. Replies that used the repository were longer and scored lower on efficiency.
- The repository made three answers worse: it missed the simplest fix for a wrong-file problem, it added a preamble to a question it does not cover, and its task brief template was more generic than what the model wrote unaided.

## Skill trigger test

Three runs with the repository installed as a skill, where the agent saw only the skill's name and description and decided for itself whether to open it.

| Message | Opened the skill | Files opened | Note |
|---|---|---|---|
| E01, the done-but-not-done question, in Chinese | Yes | `SKILL.md`, the Chinese problem page, the Chinese playbook | |
| A colloquial complaint in Chinese: the agent keeps skipping data sources after being told several times | Yes | `SKILL.md`, the English playbook, the English problem page | Routed to the repeated-mistake page. Opened English pages for a Chinese message. `SKILL.md` was changed afterwards to put the language rule first; that change has not been retested |
| E10, the vector database question | No | none | Correct. The skill did not get in the way of an unrelated question |

## Limits

- Twelve questions, one run each. A different run could move two or three cases either way.
- The questions were written by the same assistant that wrote the repository, and seven of them match the seven problem pages. Questions the pages were not built for would likely show a smaller gain.
- Both judges are models from the same family as the model being tested. No person judged the pairs.
- Replies that used the repository mention file paths, so a judge could guess which was which.
- E04's wrong language may come from the test setup, which placed an unrelated instruction file that sets Chinese as the default language in the agent's context.
- None of this tests whether the practices work when someone applies them.
