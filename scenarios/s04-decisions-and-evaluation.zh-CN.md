---
id: S04
kind: scenario
title: "几个模型都说对，但不知道到底对不对"
playbook: P05
books: [B30, B20, B35, B18, B39]
cues: ["能信吗", "几个模型都说对", "它说得很有把握", "做得不错要不要推广", "做砸了一次", "怎么知道对不对", "哪个提示词更好", "心里没底"]
status: untested
lang: zh-CN
---

# 几个模型都说对，但不知道到底对不对

[English](s04-decisions-and-evaluation.md) · **中文**

[问题列表](INDEX.zh-CN.md) · 配套工具：[评估计划 Evaluation Plan](../playbooks/p05-evaluation-plan.zh-CN.md)

agent 这次做得很漂亮，你想把整套做法推广开。或者它做砸了一次，你想全盘放弃。又或者你让三个模型分别看，它们都说没问题，可你心里还是没底。

## 三个容易上当的地方

**一次结果。** Thinking in Bets 的意思是，评价一个决定要看做决定时知道些什么。好决定有时会输，坏决定有时会赢。agent 一次做对，不能说明这套做法有效；一次做错，也不能说明它没用。

**看着很完整。** Thinking, Fast and Slow 里的 WYSIATI：人凭眼前看到的下判断，不去问缺了什么。一份通顺、有条理的报告，会让人在读之前就先点头。

**大家都同意。** Influence 讲过，人拿不准的时候会看别人怎么做。三个模型意见一致，感觉像三个证人。如果它们学的是同一批材料，或者你给它们的是同一份错的文档，那只是一个证人说了三遍。agent 笃定的口气也一样，猜的时候语气并不会变。

## 可以怎么做

开始之前先写下来：你预期的结果是什么，怎样算通过，现在知道什么、不知道什么。结果出来再对照，不要事后找理由。

想比较两种做法，就只变一样东西。模型、材料、工具、任务说明同时都换了，结果变好了也不知道是哪一样起的作用。两种做法给一样的材料，用事先定好的标准，各跑几次。

看过程，不只看最后的答案。答案对了，中间有没有编造事实，有没有做超出权限的事，花了多少。失败的例子留着。

要紧的事，自己先写下大致的答案，再看 agent 的。它先开口的话，它的数字会成为你调整的起点。

可以直接交给 agent 的一段话：

```text
先写下现在知道什么、不知道什么、有哪些可选的做法，以及什么证据会改变结论。
评估时用相同的材料和事先定好的标准，保留失败的例子和反例。
分开报告：实际结果、过程里的问题、还不确定的地方。不要从一次成功推出普遍有效。
```

## 别用过头

事实错了就是错了。报告里金额算错，直接改，不用等跑很多次，也不能说成运气不好。几件任务之间没有可比性，就不要硬凑一个成功率。样本很少的时候，只说观察到了什么，不算提升了多少。

agent 说自己有 90% 的把握，这个数没人测量过，不能当概率用。

## 别人的经验

[Anthropic 关于 agent 评测的文章](https://www.anthropic.com/research/demystifying-evals-for-ai-agents)讲了任务、重复运行、过程记录和实际结果要分开看。这是一家公司的工程做法，可以参考。

**Shreya Shankar**，和 Hamel Husain 一起教 AI evals 课（[00:24:04](https://github.com/ChatPRD/lennys-podcast-transcripts/blob/main/episodes/hamel-husain-shreya-shankar/transcript.md)）：团队让 LLM 在产品的运行记录里找错，它通常回答一切正常，因为它没有上下文，不知道对这个产品来说什么算坏。她举的例子是一个助手在预约看房这件事上出现了幻觉。

**Hamel Husain**（[00:25:41](https://github.com/ChatPRD/lennys-podcast-transcripts/blob/main/episodes/hamel-husain-shreya-shankar/transcript.md)）：第一遍读产出、记下哪里不对，指定一个你信得过品味的人来做，通常是懂业务的那位。不要开成委员会。一个贵到做不起的流程，最后就没人做。

**Bret Taylor**，Sierra 联合创始人（[01:10:10](https://github.com/ChatPRD/lennys-podcast-transcripts/blob/main/episodes/bret-taylor/transcript.md)）讲的是加第二个 agent 的理由：一个 agent 九成时候是对的，再做一个专门挑它错的，两个加起来能到 99% 左右。这笔账成立有个前提，第二个 agent 漏掉的和第一个出错的互不相关。同一个模型、同一份材料、同样的盲区去复核，就是上面说的一个证人说了三遍。

**Kiriti Badam**，在 OpenAI 做 Codex（[00:37:20](https://github.com/ChatPRD/lennys-podcast-transcripts/blob/main/episodes/aishwarya-naresh-reganti-kiriti-badam/transcript.md)）：针对一个已知问题建的评估集通过了，不说明只有这一个问题。真实使用里发生了什么还是要盯。

以上是 Lenny's Podcast 的嘉宾讲自己的产品和团队，这里是转述。链接打开的是逐字稿，时间是那段话开始的位置。2026-12-03 对照逐字稿核对过。本仓库没有测试过这些做法。

## 出处和核对状态

| 这一页用到的说法 | 出处 | 来源类型 | 有没有对照出处核对 |
|---|---|---|---|
| 决定的好坏和结果的好坏分开看 | [Thinking in Bets](../books/30-thinking-in-bets.zh-CN.md)：[书的节选 Redefining Wrong](https://behavioralscientist.org/annie-duke-redefining-wrong-poker-politics-decisions/) | 书的正文，作者提供的节选 | 页面上找到了，2026-12-02 |
| 眼前看到的就是全部；锚定；换成更容易的问题 | [Thinking, Fast and Slow](../books/20-thinking-fast-and-slow.zh-CN.md)：[维基百科对这本书的概述](https://en.wikipedia.org/wiki/Thinking,_Fast_and_Slow) | 维基百科，二手来源 | 页面上找到了，2026-12-02 |
| 权威和社会认同让人点头 | [Influence](../books/35-influence.zh-CN.md)：[Cialdini 自己对这些原则的概述](https://www.influenceatwork.com/7-principles-of-persuasion/) | 作者网站 | 页面上找到了，2026-12-02 |
| 一次实验下不了结论 | [The Lean Startup](../books/18-the-lean-startup.zh-CN.md)：[Eric Ries 在 Lenny's Podcast，00:43:02 起](https://github.com/ChatPRD/lennys-podcast-transcripts/blob/main/episodes/eric-ries/transcript.md) | 作者访谈，逐字稿 | 页面上找到了，2026-12-02 |
| 找团队以外的真人来试 | [Sprint](../books/39-sprint.zh-CN.md)：[作者的 Design Sprint 指南](https://www.character.vc/guide/design-sprint) | 作者网站 | 页面上找到了，2026-12-02 |

“可以怎么做”和模板里的内容，是本仓库把这些来源用到 agent 上的做法，不是原作者的说法，也没有做过对照测试。

## 怎么知道有没有变好

看这几样：事实对不对，有没有越权，重复跑的结果差多少，总共花了多少，有没有把失败的例子漏报。
