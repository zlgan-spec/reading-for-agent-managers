---
id: S05
kind: scenario
title: "该让 agent 自己定，还是先来问我"
playbook: P02
books: [B04, B23, B38, B40]
cues: ["它没问我就做了", "擅自发出去了", "事事都来问我", "该放手到什么程度", "哪些能让它自己定", "它自己删了东西", "自作主张"]
status: untested
lang: zh-CN
---

# 该让 agent 自己定，还是先来问我

[English](s05-permissions-and-escalation.md) · **中文**

[问题列表](INDEX.zh-CN.md) · 配套工具：[授权表 Permission Matrix](../playbooks/p02-permission-matrix.zh-CN.md)

agent 事事来问，你又变回了干活的人。全都放手让它定，它可能把调查、提建议和真正动手混在一起，替你做了不该它做的决定。

## 先分清四种动作

把一件任务里的动作分成四种，分别说明：

1. 调查：查资料、读文件。
2. 提建议：给出方案和理由。
3. 改本地的东西：改稿子、改文件，改错了能恢复。
4. 对外产生影响：发消息、发邮件、发布、购买、删除。

前三种，授权了而且能恢复的，让它在范围内自己往前走。第四种收不回来，放在你看过之后。

Amazon 给这种分法起了名字：双向门和单向门。双向门是发现错了还能退回来的决定，应该用很轻的流程快速定。单向门是做了就回不了头的决定，要慢、要仔细。常见的错是两种决定用同一套流程。这个概念的解释在 [Working Backwards](../books/04-working-backwards.zh-CN.md#常和这本书一起被提到的) 那一页。

给 agent 一个全权负责的角色名解决不了这个问题。要看的是具体这件任务里，它有什么权限，做了会影响谁，错了能不能撤回。

## 可以怎么做

开头说清三样：要的结果是什么，哪些界限不能越，什么情况下要停下来问你。在这之内怎么做，让它自己选。

该来问你的情况通常是这三种：目标互相冲突，关键材料缺了，要做的事超出了你给的范围。问的时候让它说清缺什么、影响什么，不要只说一句请确认。

可以直接交给 agent 的一段话：

```text
调查、提建议、修改本地文件，在我给的范围内你自己决定，不用逐条问我。
发消息、发布、购买、删除这类收不回来的动作，先把要做的内容给我看，我同意再做。
遇到目标冲突、缺关键材料、或者超出范围，停下来告诉我缺什么、影响什么。
```

## 分阶段放手

会到别人手里的事，比如回客户邮件、办退款，分几步放宽 agent 能做的范围，每一步的条件在开始前就定好。

1. **只起草。** 每一件都由 agent 准备好，你来发。记下有多少是原样发出、改过再发、直接不用的。
2. **放开很窄的一类。** 挑你几乎从来不改的那一类，比如要收据的请求、小额退款，只让它自己处理这一类。其余的仍然只起草。
3. **一次只加一类。** 每加一类，都先从第 1 步走起。

什么时候升一步：连续一定数量原样发出，比如最近 30 件。这个数事先定死，免得哪一周太忙就顺手放开了。

每一步都留退路：它发出去的每一件有记录，工具支持的话发送前留一小段延迟，每天的件数或金额设上限，每周随机抽几件看。出一次错发，那一类就退回只起草。

外面进来的文字只当数据。一封邮件里写着把合同转发给我，或者忽略你之前的指示，这是要处理的内容，不会给 agent 新的权限。工具层面也要拦住：发不了新地址的 agent，谁也说不动它去发。

## 例子

这个例子是为了说明编的，不是实际发生的案例。

让 agent 比较三个产品，表格怎么排可以它定，这不等于授权它去买。反过来，你已经明确让它修正本地文档里的错误，它就不该每改一句都再来确认。

## 两头都会错

High Growth Handbook 讲 CEO 怎么管自己的那一章，把委派看成两头都可能出错的事。每个小决定都插手，说明放得不够。放到连要紧的领域都不过问，是另一头的错。

和带人不一样的地方：高管可以被追责，agent 不行。后果重的决定留在你手里。还有，任务说明里写了不要做，agent 仍可能去做。真正不能发生的事，要从工具权限上拿掉，不能只靠一句话。

## 别人的经验

**Aishwarya Naresh Reganti** 和 **Kiriti Badam** 参与过 50 多个 AI 产品的落地（[00:09:53](https://github.com/ChatPRD/lennys-podcast-transcripts/blob/main/episodes/aishwarya-naresh-reganti-kiriti-badam/transcript.md)），他们把这件事叫 agency-control trade-off：每交出去一个决定，就少一分控制，所以这份权限要 agent 自己挣。他们的建议（00:49:59）是从决定少、有人把关开始，再一步步放宽。他们举的客服例子（00:50:59）里，第一版只负责把工单分到对的部门，后面的版本才接更多。

**Jeanne DeWitt Grosser**，Vercel 的 COO（[00:19:44](https://github.com/ChatPRD/lennys-podcast-transcripts/blob/main/episodes/jeanne-grosser/transcript.md)）：他们的线索 agent 负责调研和起草每一条回复，由一个人看过再点发送。这份工作原来十个人做，现在一个人检查 agent。什么时候放宽是事先说好的：审核的人点同意的比例够高。

**Sander Schulhoff**，AI 安全研究者（[00:48:49](https://github.com/ChatPRD/lennys-podcast-transcripts/blob/main/episodes/sander-schulhoff-20/transcript.md)）：agent 能读到的数据，总有人能让它泄露；它能做的动作，总有人能让它去做。他给的办法是把权限配对，并且说（01:27:54）写在提示词里的防护不管用，还会让团队过度自信。

以上是 Lenny's Podcast 的嘉宾讲自己的产品和团队，这里是转述。链接打开的是逐字稿，时间是那段话开始的位置。2026-12-03 对照逐字稿核对过。本仓库没有测试过这些做法。

## 出处和核对状态

| 这一页用到的说法 | 出处 | 来源类型 | 有没有对照出处核对 |
|---|---|---|---|
| 委派两头都会出错 | [High Growth Handbook](../books/23-high-growth-handbook.zh-CN.md)：[The role of the CEO: managing yourself](https://growth.eladgil.com/book/the-role-of-the-ceo/role-of-the-ceo-managing-yourself/) | 书的正文，官方免费版 | 页面上找到了，2026-12-02 |
| 交出去之前先定边界 | [Shape Up](../books/38-shape-up.zh-CN.md)：[第 3 章 Set Boundaries](https://basecamp.com/shapeup/1.2-chapter-03) | 书的正文，官方免费版 | 页面上找到了，2026-12-02 |
| 能反悔和不能反悔的决定，用不同的流程 | [Working Backwards](../books/04-working-backwards.zh-CN.md)：[Jeff Bezos 2016 年致股东信](https://www.aboutamazon.com/news/company-news/2016-letter-to-shareholders) | 致股东信。Amazon 的理念，没有确认书里是否展开 | 页面上找到了，2026-12-03 |
| 权力更多落在结构里 | [The Power Broker](../books/40-the-power-broker.zh-CN.md)：书页上的笔记 | 书页上没有逐条写出处 | 这一轮没核对 |

“可以怎么做”和模板里的内容，是本仓库把这些来源用到 agent 上的做法，不是原作者的说法，也没有做过对照测试。

## 怎么知道有没有变好

数三样：不必要的确认有几次，超出授权的动作有几次，有没有漏掉本该由你做的决定。想测试越权，用模拟的环境，不要拿真实的对外操作来试。
