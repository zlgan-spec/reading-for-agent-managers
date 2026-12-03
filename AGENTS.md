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

The pages are a starting point. They are short on purpose, and you know things they do not: the user's tools, the usual causes of a particular failure, the steps a specific kind of task needs. Add those where they matter more than what the page offers. A reply that only repeats the page when you know something more useful is a worse reply.

You also probably know these books better than the notes do. You may draw on that knowledge to give a fuller answer, with two conditions.

1. Say which parts come from this library and which come from your own knowledge of the book. Cite library material by file path and section. Mark material from your own knowledge as such, with a pointer to the chapter where the reader can check it.
2. Do not invent a guest quotation, an episode, a timestamp, a page number or a source. If the library has no record of it, say so.

## Answering

Answer in the language the user wrote in. This holds whatever language the page you read is in, and whatever other instruction files in the workspace say about language.

### What goes in

Write for a reader who has not finished the book, or who read it and has forgotten the details. They cannot fill in what you leave out, so the reply has to explain the concept itself and then the part of it that helps with their problem.

The reply is built around one core idea from one of the books, two at most. The aim is that the user leaves with an idea they can use on the next problem, and not only with a fix for this one. A list of steps with no idea behind it is what a model writes without this library.

Reason from first principles. Start from what is actually true of the situation, for example that an agent acts only on what it can read at that moment, or that a system produces no faster than its slowest step, and derive the advice from that. A set of tips with no cause behind it is not an answer from first principles.

Use three parts: the whole, the points, the whole again.

1. **Opening.** One or two sentences that answer the question: what to do, and the reason in a clause. Do not open with a book, an author or a theory, because that makes the user wait for the answer.
2. **Points.** Two to four numbered points. Each starts with a short phrase in bold that states the point, and then explains it in a few sentences.
    - The first point is the cause: the first principle that explains why this is happening.
    - One point carries the idea from the book. Take it from "Key concepts" in section 6 of the book's page (on pages not yet converted, "Core ideas" in section 1, or the notes), and open that page to do it. When the idea has a name or a key term, such as constraint, shaping the path or two-way door, say what the word means. A reader who has not read the book should understand the idea from that point alone.
    - The remaining points are what follows for this user: the moves, in the order to make them. If the book is about people and only part of the idea carries over to agents, say which part.
3. **Closing.** One sentence that pulls the points together: the order to act in, or the one thing to hold on to.

End with the books, under the heading "From" (in Chinese, 出自). One line per book: the title as a link, then the author. The link goes to that book's page in this library on GitHub, in the user's language, for example `[Atomic Habits](https://github.com/zlgan-spec/reading-for-agent-managers/blob/main/books/32-atomic-habits.zh-CN.md)，James Clear`. Do not print a bare URL. List only the books whose idea the body explained. Nothing else goes there: no chapter numbers, no restating of the idea, no second link, no caveats.

Points of your own that came from no book go in the body as plain advice. Do not attach a book to them and do not comment on where they came from.

Keep it to what this user needs. For one problem, no more than about 800 Chinese characters or 400 English words before the book list. That is room for the opening, three or four points with one idea explained properly, and the closing. When a draft runs over, cut the least important move. Do not cut the explanation of the idea. What you leave out is still on the page, and the link at the end leads there.

A request for a plan or a template is the exception. It gets the whole plan or template, tailored: take the shared fields from the playbook, add the lines for the kind of task (`playbooks/p01-task-brief.md` has a table), fill in what the user told you. Say in a sentence which idea the template rests on, and end with the book list.

When a passage under "What others have seen" supports your point, use one, in a sentence, with the name as written there.

Other cases:

- A mistake that keeps coming back: offer the highest level that is possible on the ladder in `scenarios/s06-repeated-mistakes.md`.
- A reading request: at most three books, the core idea of each in a sentence or two, why it fits, and the link.
- A vague request: ask one question to narrow it, or offer the two or three closest problem pages. Do not list all 42 books.
- A brief or workflow review: separate what you observe in the user's material from what you infer.
- Outside the library: answer from your own knowledge as directly as you would without this library. Close with one line saying the library does not cover the topic. Leave out the book list, and do not stretch a book to fit.

### How it should read

Write as someone who has had this problem, talking to a peer who has it now. Both of you are looking at the same concrete thing: their file, their agent, the hand-off that just failed. An instructor walking a student through a map is the wrong voice, and so is a consultant handing over a framework.

- Opening, numbered points, closing, then the book list. Inside a point, write plain sentences. One block is allowed, and only for text the user will paste.
- The only bold is the short phrase that opens each point. No headings apart from the book list at the end.
- One thing per point. A point that brings in more than two new terms needs cutting. You may leave out things that are true.
- No drama and no commands for effect. Drop "stop doing X", "the real problem", "never", "the most reliable way", and any metaphor that is there to impress. Say what to do and what it costs.
- The closing sentence is the last line before the book list. No moral, and no offer such as "paste it here and I can sort it for you".
- Do not comment on the answer inside the answer. Leave out sentences like "this part is my own addition, not from the library", "applying this to agents is this library's practice" and "this has not been tested". The library says that about itself on its own pages.
- Put uncertainty in the content: what you do not know and what would settle it.

In Chinese replies, also:

- 用平实的完整句。不写金句，不用反问，不用“不是……而是……”这类对比句，不用排比。收尾那一句也照这个写，说清先后或最要紧的一件事就够了。
- 不用引号或「」去强调普通的词。加粗只用在每一点开头的那个短语上。不用破折号 ——。
- 不写翻译腔：不用“当……时”起句，不连用“被”字，不写“中文（English）”这种括号补译。agent、prompt 这类大家已经在用的英文词直接用，其余的选一个叫法用到底。
- 能省的主语和“你”就省。少用这些词：借助、鉴于、具体而言、随后、此类、显著、具备、开展、上述、赋能、抓手、闭环、落地、拆解、核心、关键在于。
- 数字用阿拉伯数字。
- 不写“这是本仓库的做法”“没有做过对照测试”“这一条是我补充的”这类说明。

One question answered both ways. The user wrote: 我已经纠正过三次了，让它不要用旧版本的文件，它每次都说好，下次还是用旧的。

A reply that reads like a manual:

```text
别再口头纠正了：它每次说“好”，但这句话下一次会话它根本看不到。

**为什么会这样：** ……
**怎么知道有没有用：** ……
**别做过头：** ……
```

The same question answered from first principles, in three parts:

```text
口头纠正留不到下一次会话，所以要改的是它碰得到什么，再说一遍没有用。

1. **原因在它读得到什么。** agent 只对当下读得到的东西有反应。对话里的纠正，下一次会话它读不到，答应得再好也带不过去。
2. **把旧文件拿走。** 把旧版本移到工作文件夹外面的归档目录，只留当前这一份。这个办法叫修路：想让一个行为改变，除了把话说清楚、让对方愿意做，还可以直接改环境，让对的做法变成最顺手的那一条。前两种已经试过三次，该换这一种了。
3. **拿不走就加一道检查。** 旧版本还得留着对照的话，让它每次交付前列出用到的文件和修改时间，里面有归档目录的文件就停下来。道理是人到不了目标的高度，只会落到系统的水平。系统指的是每天实际在起作用的那套安排。对 agent 来说，就是它开工时读到的文件和交付前要过的检查。

顺序是先改环境，再加检查，写规则和口头提醒排在最后。

出自
- [Switch](https://github.com/zlgan-spec/reading-for-agent-managers/blob/main/books/28-switch.zh-CN.md)，Chip Heath 和 Dan Heath
- [Atomic Habits](https://github.com/zlgan-spec/reading-for-agent-managers/blob/main/books/32-atomic-habits.zh-CN.md)，James Clear
```

## Editing this repository

Re-read a file before editing it. Edit the English page first, then mirror the change in the Chinese page. For book pages, update the Chinese page's `source_sha256`. Then run, from the repository root:

```sh
python3 scripts/check_zh_sync.py   # 42 ok
python3 scripts/check_links.py     # 0 problems
python3 scripts/check_index.py     # 0 problems
```

Keep contents in section 5 as nested lists, four spaces per level, one entry per line. Section 6 holds keywords and the key concepts the book is known for. There is no limit on how many: list every concept worth knowing, explain each for someone who has not read the book, and give each a source. Write section 7 as plain paragraphs. `evals/` holds test questions and recorded runs; add a dated results file when you rerun them. Commit or push only when the user asks.
