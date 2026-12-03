---
id: S07
kind: scenario
title: "说做完了，但不达标"
playbook: P03
books: [B29, B34, B01, B04]
cues: ["说做完了其实没做好", "一验收一半不合格", "一天都在检查", "比自己做还累", "它糊弄我", "它说成功了其实没有", "agent 太多看不过来", "偷工减料"]
status: untested
lang: zh-CN
---

# 说做完了，但不达标

[English](s07-done-but-not-done.md) · **中文**

[问题列表](INDEX.zh-CN.md) · 配套工具：[验收清单 Acceptance Checklist](../playbooks/p03-acceptance-checklist.zh-CN.md)

你同时开着几个 agent，它们各自都说做完了。一验收，差不多一半不符合要求。一天的时间花在检查和返工上，比自己做还累。

## 先分清是哪一种

把最近不合格的交付逐条归类：

| 情况 | 怎么判断 | 问题在哪 |
|---|---|---|
| 要求没写进任务说明 | 回头看原始的任务说明，找不到这条 | 交代 |
| 写了但没做到，它仍然说做完了 | 任务说明里有，结果里没有 | 验收方式 |
| 验收时才冒出来的新要求 | 你看到结果以后才想到 | 你在加范围，不算它的错 |
| 缺材料或能力不够 | 目标清楚它也做不成 | 换措辞没用，补材料或换做法 |

第一种去看[交出去的任务跑偏了](s01-delegation-drift.zh-CN.md)，第三种去看[改了很多轮还收不了尾](s02-review-loops.zh-CN.md)。这一页讲第二种，以及验收压垮人的情况。

## 做完了不算证据

agent 说做完了，只是它生成的一句话。要它交结果的时候带上三样：

1. 结果在哪。文件、链接、具体位置。
2. 它检查过什么，结果如何。跑了哪些测试，核对了哪些来源。
3. 什么没做、什么没核实、哪里是猜的。

第三样最要紧。它主动说出来的不确定，比你自己去找省事得多。

凡是一条命令就能检查的事，比如测试、构建、链接检查，证据就是那条命令和它的原始输出，完整贴出来。一句测试通过了只是概括，出入往往就出在概括里。更好的办法是不让 agent 自己来说这句话：你自己一步跑一遍，或者把检查放进 hook 或 CI，交付绕不过去。你跑的结果和它跑的不一样时，先比两边的环境：目录、分支、装的依赖、选中了哪些测试。

How to Measure Anything 提醒，最容易数的往往最不重要。字数、步骤数、一句做完了，都好数，都说明不了结果对不对。先说清你说的好是什么、好的时候能看到什么，再定查哪几样。

可以直接交给 agent 的一段话：

```text
交付时不要只说完成了。请给出：
1. 结果的位置；
2. 你做了哪些检查，每项的结果；
3. 没做的、没能核实的、靠推测的部分，逐条列出。
对照任务说明里的每条要求，说明是否满足，不满足的写原因。
```

## 你成了瓶颈的时候

The Goal 讲的是约束理论：一个系统的产出取决于最慢的那一步。agent 做得快了很多倍以后，最慢的一步变成你的验收。再多开几个 agent，只会让排在你面前的队更长。

处理瓶颈的几个办法：

- 同时跑的任务数，以你真正看得过来为限。
- 不需要你亲自判断的检查，交给脚本或测试，或者交给另一个 agent 先过一遍。
- 要每个 agent 交结果时，用你几分钟就能核对完的形式。
- 不用每份都细看。随机抽几份仔细看，心里就有数了。错了代价大的，比如要发给别人的东西，才逐份核对。

High Output Management 说，管理者的产出是团队的产出。你一天审了多少份不算数，算数的是最后有多少能用的东西。

## 别人的经验

**Alexander Embiricos**，OpenAI 的 Codex 产品负责人（[00:42:25](https://github.com/ChatPRD/lennys-podcast-transcripts/blob/main/episodes/alexander-embiricos/transcript.md)）：现在的瓶颈是确认代码能用，以及做代码审查。他的方向（00:35:04）是让 agent 更会验证自己的工作，并且把最省力的证据先给人看，比如先看做出来的效果预览，再看 diff。

**Bret Taylor**，Sierra 联合创始人（[01:10:10](https://github.com/ChatPRD/lennys-podcast-transcripts/blob/main/episodes/bret-taylor/transcript.md)）：coding agent 的产出经常出错的话，修它要花很多注意力，团队可能功能上了很多，产品却变差了。

**Jeanne DeWitt Grosser**，Vercel 的 COO（[00:30:57](https://github.com/ChatPRD/lennys-podcast-transcripts/blob/main/episodes/jeanne-grosser/transcript.md)）：她抽查线索 agent 发出去的回复，发现有些她自己不会发。agent 是照着团队里最好的销售做的，那位有两年经验，她有二十年。验收标准的水平，取决于它是从谁那里来的。

以上是 Lenny's Podcast 的嘉宾讲自己的产品和团队，这里是转述。链接打开的是逐字稿，时间是那段话开始的位置。2026-12-03 对照逐字稿核对过。本仓库没有测试过这些做法。

## 出处和核对状态

| 这一页用到的说法 | 出处 | 来源类型 | 有没有对照出处核对 |
|---|---|---|---|
| 最慢的一步决定速度；去处理约束 | [The Goal](../books/29-the-goal.zh-CN.md)：[维基百科 Theory of constraints 条目](https://en.wikipedia.org/wiki/Theory_of_constraints) | 维基百科，二手来源 | 页面上找到了，2026-12-02 |
| AI 写的代码暴露出新的瓶颈 | [The Goal](../books/29-the-goal.zh-CN.md)：[Mike Krieger 在 Lenny's Podcast，00:13:54](https://github.com/ChatPRD/lennys-podcast-transcripts/blob/main/episodes/mike-krieger/transcript.md) | 嘉宾对这本书的转述，逐字稿 | 页面上找到了，2026-12-02 |
| 先说清量的是什么 | [How to Measure Anything](../books/34-how-to-measure-anything.zh-CN.md)：[Wiley 的第 1 章节选](https://catalogimages.wiley.com/images/db/pdf/9781118539279.excerpt.pdf) | 书的正文，官方样章 | 页面上找到了，2026-12-02 |
| 最好数的往往最不重要 | [How to Measure Anything](../books/34-how-to-measure-anything.zh-CN.md)：[作者网站上的 measurement inversion](https://hubbardresearch.com/) | 作者网站 | 页面上找到了，2026-12-02 |
| 随机抽几份就能知道不少 | [How to Measure Anything](../books/34-how-to-measure-anything.zh-CN.md)：书页上 Rule of Five 那条笔记 | 书页上没有逐条写出处 | 打开过的来源里都没找到 |
| 管理者的产出是团队的产出 | [High Output Management](../books/01-high-output-management.zh-CN.md)：引言，2015 年 Vintage 版 | 书的正文，引言 | 这一轮没核对 |
| 盯住你管得了的投入 | [Working Backwards](../books/04-working-backwards.zh-CN.md)：[Concepts 页，input metrics](https://workingbackwards.com/concepts/) | 作者网站 | 页面上找到了，2026-12-02 |

“可以怎么做”和模板里的内容，是本仓库把这些来源用到 agent 上的做法，不是原作者的说法，也没有做过对照测试。

## 怎么知道有没有变好

记三个数：交回来的结果里一次通过的比例，你花在每份结果上的时间，返工的次数。一两周以后看它们往哪边走。
