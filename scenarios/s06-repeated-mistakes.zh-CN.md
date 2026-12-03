---
id: S06
kind: scenario
title: "同样的错误反复出现"
playbook: P07
books: [B32, B03, B28, B31, B12]
cues: ["说了三遍了", "老犯同一个错", "每次都说好下次还犯", "它不长记性", "纠正了又忘", "怎么给 agent 反馈", "答应了又犯"]
status: untested
lang: zh-CN
---

# 同样的错误反复出现

[English](s06-repeated-mistakes.md) · **中文**

[问题列表](INDEX.zh-CN.md) · 配套工具：[纠错循环 Feedback Loop](../playbooks/p07-feedback-loop.zh-CN.md)

你指出它没给来源、漏了测试、用了旧文件。agent 每次都说下次注意，下次还是一样。它的承诺没有说明下一次运行时会读到什么、会做什么。

## 为什么说了没用

这次对话里说过的话，下一次会话它不记得。带人的时候，一句批评对方会记住；对 agent，这句话如果没有写进它下次会读到的地方，就等于没说。

所以怎么给 agent 反馈，其实是两个问题：意见写得够不够准，以及写在哪里。

## 可以怎么做

**把意见写准。** Radical Candor 说多数人的错出在该说的话没说。对 agent，只回一句再优化一下，问题下次还在。写清哪一处、哪里不对、为什么不行。

**把纠正写进它每次都读的文件。** Atomic Habits 说，习惯改不掉要去看系统。规则放在 agent 一开始就会读的地方，它绕不过去。

**能自动检查的就自动检查。** 日期格式、链接能不能打开、文件是不是最新的，这类能确定判断的条件交给脚本。需要理解语义的，给它核对用的材料和判断标准。

**把检查放在交付之前。** 检查没跑完，任务不能交回来。

**留一个最小的失败例子。** 记下这次错在哪、对的应该是什么样。下次用新的输入再试，看它是真改了，还是只记住了那个例子。

Switch 把这叫修路：把环境安排好，让对的做法成为最好走的那条。给 agent 一份分好章节的起始文件，一张交付前的检查清单，或者一个只能做被允许的事的工具，通常比把说明越写越长管用。

可以直接交给 agent 的一段话：

```text
这个错误以前出现过：[具体描述，附一个例子]。
把对应的检查加到交付前的步骤里，每次交付前执行并报告结果。
能用脚本判断的写成脚本。检查没有通过时不要交付，告诉我卡在哪里。
```

## 别做过头

每次出错就往规则里加一段，规则越来越长，要紧的那几条反而更难被读到。隔一段时间清一次，没用的删掉。

加一道检查之前，想一下它会带来什么。Thinking in Systems 提醒人看二阶效应：加一个专门抓错的 agent，写东西的那个可能反而变马虎。

检查通过只说明那一项通过了。这个仓库用哈希比对来发现中文页有没有跟上英文页的改动，哈希一致只说明版本对上了，说明不了翻译得对不对。

## 出处和核对状态

| 这一页用到的说法 | 出处 | 来源类型 | 有没有对照出处核对 |
|---|---|---|---|
| 人会落到系统的水平 | [Atomic Habits](../books/32-atomic-habits.zh-CN.md)：[James Clear 对这本书的概述](https://jamesclear.com/atomic-habits-summary) | 作者网站 | 页面上找到了，2026-12-02 |
| 让对的做法显而易见、简便易行 | [Atomic Habits](../books/32-atomic-habits.zh-CN.md)：[第 3 章节选](https://jamesclear.com/three-steps-habit-change) | 作者网站 | 页面上找到了，2026-12-02 |
| ruinous empathy；先征求批评 | [Radical Candor](../books/03-radical-candor.zh-CN.md)：[Kim Scott 在 Lenny's Podcast，00:01:24 和 00:14:31](https://github.com/ChatPRD/lennys-podcast-transcripts/blob/main/episodes/kim-scott/transcript.md) | 作者访谈，逐字稿 | 页面上找到了，2026-12-02 |
| 指挥骑象人、打动大象、修路 | [Switch](../books/28-switch.zh-CN.md)：[Shishir Mehrotra 在 Lenny's Podcast，00:42:24 起](https://github.com/ChatPRD/lennys-podcast-transcripts/blob/main/episodes/shishir-mehrotra/transcript.md) | 嘉宾对这本书的转述，逐字稿 | 页面上找到了，2026-12-02 |
| 改之前先看系统怎么运转；看二阶效应 | [Thinking in Systems](../books/31-thinking-in-systems.zh-CN.md)：[书中节选 Dancing With Systems](https://donellameadows.org/dancing-with-systems/) | 书的正文，作者提供的节选 | 页面上找到了，2026-12-02 |
| 出错往往是设计没给提示 | [The Design of Everyday Things](../books/12-the-design-of-everyday-things.zh-CN.md)：[Norman 的修订版前言](https://jnd.org/preface-design-of-everyday-things-revised-edition/) | 作者网站 | 页面上找到了，2026-12-02 |

“可以怎么做”和模板里的内容，是本仓库把这些来源用到 agent 上的做法，不是原作者的说法，也没有做过对照测试。

## 怎么知道有没有变好

在同类的新任务上看：这个错还出不出现，检查有没有误报，维护这些规则和检查花了多少工夫。换了模型或工具以后重新看一遍。
