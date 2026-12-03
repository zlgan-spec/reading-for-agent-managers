---
id: S01
kind: scenario
title: "交出去的任务跑偏了"
playbook: P01
books: [B38, B04, B07, B06, B16]
cues: ["跑偏了", "不是我要的", "答非所问", "它自己加戏", "没按我说的做", "老要我重新解释", "不知道怎么交代任务", "越做越多"]
status: untested
lang: zh-CN
---

# 交出去的任务跑偏了

[English](s01-delegation-drift.md) · **中文**

[问题列表](INDEX.zh-CN.md) · 配套工具：[任务说明 Task Brief](../playbooks/p01-task-brief.zh-CN.md)

任务交出去，agent 做了很多，但不是你要的。你重新解释目标，把范围拉回来，关键的判断最后还是自己做。agent 跑得越多，你验收和沟通的负担越重。

## 先分清是哪一种

- 问题没说清。你和 agent 对到底要改善什么，理解不一样。
- 界限没交代。什么不能动、最多花多少、哪些事它无权做，没有写。
- 材料或能力不够。目标再清楚，它手里也没有做成这件事的条件。
- 你管得太细。已经交给它的小决定，你又一个个改回来。

前两种靠把任务说清楚能解决。第三种换措辞没用，要补材料或换做法。第四种要改的是你自己。

## 可以怎么做

交任务之前，用几句话写下四样东西：要解决的问题、做完是什么样子、不做什么、遇到什么情况要停下来问你。实现方式留给它。

不用每件小事都这样写，改一个错别字不需要任务书。任务也不是越详细越好。Shape Up 说交出去的工作要粗一点，留出执行的人自己判断的空间，同时说明到哪里为止。

可以直接交给 agent 的一段话：

```text
开始之前，先用你自己的话复述：要解决的问题、做完的样子、不在范围内的事。
信息够就自己选怎么做。遇到目标互相冲突、超出我给的权限、或者缺关键材料，
停下来告诉我缺什么、影响什么，不要猜。
```

## 例子

这个例子是为了说明编的，不是实际发生的案例。

含糊的说法：根据这些材料，帮团队选一个合适的产品，做成比较表。

清楚的说法：帮一个 5 人团队，在每月 30 美元以内，筛选支持 CSV 导出的产品。只用给的材料，材料里没有的标未知。做一张对照表，给出有条件的建议，不购买、不联系厂商。表怎么排你定。有会影响结论的未知信息，告诉我需要确认什么。

两种说法给的材料完全一样，差别只在任务怎么讲。第二种说了给谁用、限制是什么、哪些事不做、不知道的怎么办。

## 别人的经验

**Bret Taylor**，Sierra 联合创始人（[01:13:41](https://github.com/ChatPRD/lennys-podcast-transcripts/blob/main/episodes/bret-taylor/transcript.md)）：一个好模型做了差的决定，原因几乎总是缺上下文。他团队的规矩是从根上修：找出 coding agent 当时缺了什么，把它补上。

**Scott Wu**，Cognition 的 CEO，Devin 是这家公司做的（[00:17:44](https://github.com/ChatPRD/lennys-podcast-transcripts/blob/main/episodes/scott-wu/transcript.md)）：新用户常常一上来就让它重构整个代码库。后来行得通的顺序和带一位新来的初级工程师一样：先把仓库配好，让 agent 能跑测试和 linter，交几个小任务让它熟悉代码，再交大的。他还说（00:15:26），产品从交出任务等成品，变成了一起划定任务范围、对计划提意见。

**Julie Zhuo**，曾长期负责 Facebook 应用的设计（[00:10:07](https://github.com/ChatPRD/lennys-podcast-transcripts/blob/main/episodes/julie-zhuo-20/transcript.md)）：管理的基本功在 agent 这里照样用得上。还是要有目标，要想清楚结果长什么样，要了解每个模型擅长什么，还要决定给它哪些工具。

以上是 Lenny's Podcast 的嘉宾讲自己的产品和团队，这里是转述。链接打开的是逐字稿，时间是那段话开始的位置。2026-12-03 对照逐字稿核对过。本仓库没有测试过这些做法。

## 出处和核对状态

| 这一页用到的说法 | 出处 | 来源类型 | 有没有对照出处核对 |
|---|---|---|---|
| 交出去之前先把问题收窄、定下值得投入多少 | [Shape Up](../books/38-shape-up.zh-CN.md)：[第 3 章 Set Boundaries](https://basecamp.com/shapeup/1.2-chapter-03) | 书的正文，官方免费版 | 页面上找到了，2026-12-02 |
| 交出去的工作要粗一点、有边界 | [Shape Up](../books/38-shape-up.zh-CN.md)：[第 2 章 Principles of Shaping](https://basecamp.com/shapeup/1.1-chapter-02) | 书的正文，官方免费版 | 页面上找到了，2026-12-02 |
| 先把做完的结果描述出来 | [Working Backwards](../books/04-working-backwards.zh-CN.md)：[Concepts 页，PR/FAQ](https://workingbackwards.com/concepts/) | 作者网站 | 页面上找到了，2026-12-02 |
| 宽泛的目标里没有诊断 | [Good Strategy Bad Strategy](../books/07-good-strategy-bad-strategy.zh-CN.md)：[引言，未校订的校样](https://www.richardrumelt.com/books_excerpts/GSBS_excerpt.pdf) | 书的正文，作者提供的节选 | 页面上找到了，2026-12-02 |
| 交给对方问题，不是功能清单 | [Inspired](../books/06-inspired.zh-CN.md)：[Marty Cagan 在 Lenny's Podcast，00:00:31 起](https://github.com/ChatPRD/lennys-podcast-transcripts/blob/main/episodes/marty-cagan/transcript.md) | 作者访谈，逐字稿 | 页面上找到了，2026-12-02 |
| 问反不反对，让对方复述 | [Never Split the Difference](../books/16-never-split-the-difference.zh-CN.md)：[Evan LaPointe，01:02:49；Bob Moesta，00:27:37](https://github.com/ChatPRD/lennys-podcast-transcripts/blob/main/episodes/evan-lapointe/transcript.md) | 嘉宾对这本书的转述，逐字稿 | 页面上找到了，2026-12-02 |

“可以怎么做”和模板里的内容，是本仓库把这些来源用到 agent 上的做法，不是原作者的说法，也没有做过对照测试。

## 怎么知道有没有变好

看四样：范围之外的内容有多少，关键的东西漏了没有，你重新解释目标的次数，总共花的时间。不要用产出的字数或 agent 自己说的做完了来判断。

说清楚以后它反而漏掉你在意的东西，或者你花了更多时间解释，就把要求放粗一点。写了不要做的事它还是做了，光靠任务说明不够，要从工具权限上把那件事拿掉。
