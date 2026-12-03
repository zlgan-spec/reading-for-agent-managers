---
id: S03
kind: scenario
title: "换个会话就要从头讲一遍"
playbook: P06
books: [B10, B12, B32]
cues: ["它全忘了", "每次都要从头讲", "又重新查了一遍", "把否掉的方案又提出来", "上下文丢了", "换个会话怎么接上", "怎么交接"]
status: untested
lang: zh-CN
---

# 换个会话就要从头讲一遍

[English](s03-handoffs-and-repeated-work.md) · **中文**

[问题列表](INDEX.zh-CN.md) · 配套工具：[交接单 Agent Handoff](../playbooks/p06-agent-handoff.zh-CN.md)

一件事跨了几个会话，新接手的 agent 重新查一遍资料，把已经否掉的决定又搬出来，或者把以前检查过当成现在还通过。缺的不只是一份摘要：材料它读不读得到，状态是不是已经过期，记录能不能指到实际的东西。

## 可以怎么做

交接时让接手的一方找得到四样东西：

1. 现在的结果在哪。给出文件或链接，不靠描述。
2. 目标和限制是什么。
3. 已经检查过什么，结果如何。
4. 还有什么没解决，接下来需要什么。

接手以后先看实际的文件，再看记录。记录只是索引。文件被人改过以后，旧的检查结果不能代表现在的版本。

同时带几个 agent 的时候，给它们用同一个交接格式。Scaling People 的作者说，共同的目标、指标和工作节奏让她能同时管很多团队，换一个团队看的时候不用重搭一遍上下文。

可以直接交给 agent 的一段话：

```text
交接时写明：当前结果的位置、已经完成的检查和结果、没解决的问题、继续做需要什么。
接手时先读当前的文件，核对记录里的说法是否仍然成立，再继续。
```

## 别做过头

- 每次交接都把完整对话贴过去，会把已经废弃的决定重新带回来。
- 交接记录比任务本身还长，或者和源文件说法不一样，就删掉重复的叙述，让它回到入口的作用。
- 一次性的小任务不需要模板。
- 敏感内容只留一个有权限的人才打得开的入口，不往记录里复制。

## 别人的经验

[LangChain 的多 agent 架构评测](https://www.langchain.com/blog/benchmarking-multi-agent-architectures)提到，负责汇总的 agent 转述子 agent 的回答时会带进错误，改成直接转发原话是他们的改进之一。[Anthropic 的多 agent 研究系统工程记录](https://www.anthropic.com/research/multi-agent-research-system)写了用检查点恢复长任务，以及协调和状态一致带来的成本。这些是各自系统里的观察，可以参考，不能直接当成通用结论。

**Alexander Embiricos**，OpenAI 的 Codex 产品负责人（[00:23:02](https://github.com/ChatPRD/lennys-podcast-transcripts/blob/main/episodes/alexander-embiricos/transcript.md)）：一次运行持续很多个小时，一定会超出 context window。Codex 的办法团队叫 compaction，模型被告知马上要换到一个新的 context window 里继续，并为此做准备。交接说明是同一件事的手工版，趁上下文还在的时候写，比用完之后再重建省事。

**Scott Wu**，Cognition 的 CEO（[01:14:05](https://github.com/ChatPRD/lennys-podcast-transcripts/blob/main/episodes/scott-wu/transcript.md)）：对人来说，上下文和手上那条工作线是绑在一起的，一个人跟一条线、带一份上下文。agent 可以同时开几条探索的线，并共享每条线找到的东西。他说这还很早期。

**Dan Shipper**，Every 的 CEO（[00:23:43](https://github.com/ChatPRD/lennys-podcast-transcripts/blob/main/episodes/dan-shipper/transcript.md)）：把对的上下文交给模型是个难题，context window 再大也解决不了。

以上是 Lenny's Podcast 的嘉宾讲自己的产品和团队，这里是转述。链接打开的是逐字稿，时间是那段话开始的位置。2026-12-03 对照逐字稿核对过。本仓库没有测试过这些做法。

## 出处和核对状态

| 这一页用到的说法 | 出处 | 来源类型 | 有没有对照出处核对 |
|---|---|---|---|
| 共同的运作系统让一个人跟得上很多团队 | [Scaling People](../books/10-scaling-people.zh-CN.md)：[第 1 章 Come back to your operating system](https://assets.ctfassets.net/fzn2n1nzq965/6Jmmhpe7UAdv5iunTOzeVz/26ca95ad6c5e44e41daf578fefe196a4/Scaling-People-Chapter-1.pdf) | 书的正文，官方样章 | 页面上找到了，2026-12-02 |
| 东西要提示使用者怎么用 | [The Design of Everyday Things](../books/12-the-design-of-everyday-things.zh-CN.md)：[Norman 的修订版前言](https://jnd.org/preface-design-of-everyday-things-revised-edition/) | 作者网站 | 页面上找到了，2026-12-02 |
| 调整提示、降低阻力 | [Atomic Habits](../books/32-atomic-habits.zh-CN.md)：[第 3 章节选](https://jamesclear.com/three-steps-habit-change) | 作者网站 | 页面上找到了，2026-12-02 |
| agent 之间转述会带进错误；长任务用检查点 | 上文链接的 LangChain 和 Anthropic 文章 | 第三方工程记录 | 这一轮没核对 |

“可以怎么做”和模板里的内容，是本仓库把这些来源用到 agent 上的做法，不是原作者的说法，也没有做过对照测试。

## 怎么知道有没有变好

看接手以后多久能开始做有效的事，重复查了几次资料，有没有用到过期的信息，有没有漏掉限制。
