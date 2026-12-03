---
id: B04
kind: book
title: "Working Backwards"
topics: ["startup"]
guest_mentions: 9
transcript_guests: 6
body_status: author_material_read
scenarios: [S01, S05, S07]
checked: 2026-12-03
lang: zh-CN
source: 04-working-backwards.md
source_sha256: 9742e9c353ea61f29d6da943ea3a5d7137b975fe6f8f65875f36a74834404712
---

# Working Backwards

[English](04-working-backwards.md) · **中文**

Colin Bryar & Bill Carr · 创业 · 9 位嘉宾提及 · 中文版：《亚马逊逆向工作法》

读这本书：[中文版，豆瓣](https://book.douban.com/subject/35771946/) · [英文版，Macmillan](https://us.macmillan.com/books/9781250267603/workingbackwards/)

## 1. 概览

两位长期任职的 Amazon 高管讲 Amazon 怎么做事：用书面叙事代替幻灯片，从客户出发写 PR/FAQ，看投入指标，以及单线程团队。

写给想要 Amazon 的机制、而不只是口号的团队。

本页依据：作者公开的 PR/FAQ 和 input metrics 材料、嘉宾逐字稿。

## 2. 为什么读

它回答 Amazon 如何把客户至上变成可重复的流程，从招聘到写作再到指标。

## 3. 谁推荐，为什么

Lenny 的配图记了 9 次提及。逐字稿档案比配图早，这里能查到出处的少一些。逐字稿里有 6 位嘉宾提到这本书：3 位在闪电轮，回答最推荐哪本书；3 位在节目中间。

| 嘉宾 | 节目，时间 | 场景 | 给出的理由 |
|---|---|---|---|
| Ravi Mehta | [How to build your product strategy stack](https://github.com/ChatPRD/lennys-podcast-transcripts/blob/main/episodes/ravi-mehta/transcript.md), 2023-01-19, 01:15:42 | 闪电轮，排在 Hooked 之后的第二本 | "a really detailed window"，看 Amazon 如何做产品 |
| Anuj Rathi | [The full-stack PM](https://github.com/ChatPRD/lennys-podcast-transcripts/blob/main/episodes/anuj-rathi/transcript.md), 2023-12-07, 01:05:12 | 闪电轮，第一本；节目中间也讨论过 | "We covered that" |
| Alisa Cohn | [Scripts for navigating difficult…](https://github.com/ChatPRD/lennys-podcast-transcripts/blob/main/episodes/alisa-cohn/transcript.md), 2025-01-05, 01:17:33 | 闪电轮，排在 Radical Candor 之后的第二本 | "Super geeky and tactical. I love it. I slurp it up like Harry Potter." |
| Lane Shackleton | [What sets great teams apart](https://github.com/ChatPRD/lennys-podcast-transcripts/blob/main/episodes/lane-shackleton/transcript.md), 2023-10-01, 01:14:35 | 节目中间，讲 Amazon 的六页纸惯例 | "It's a really good book." |
| Tamar Yehoshua | [Lessons in product leadership and AI…](https://github.com/ChatPRD/lennys-podcast-transcripts/blob/main/episodes/tamar-yehoshua/transcript.md), 2024-09-26, 00:26:37 | 节目中间，讲向 Bezos 学习 | 要读它，连同 Bezos 的股东信 |
| Ethan Evans | Taking control of your career, 2024-01-14, 00:29:13 | 节目中间，讲他从前的上司 Bill Carr | 说 Carr 希望书名改成 "The Invention Machine" |

Bill Carr 自己的那一期（2023-11-02）不计。

引文对照逐字稿核对，未对照音频。

## 4. 作者与背景

Bryar 1998 年加入 Amazon，做过两年 Jeff Bezos 的幕僚长，这个职位又被叫作 Jeff 的影子。Carr 1999 年加入，在那里待了十五年以上，推出了数字音乐和视频业务。

## 5. 目录

英文版，依据一家书商的目录列表。

章名由本仓库按英文版翻译，和中文版的章名不一定一致。英文原文见[英文页](04-working-backwards.md#5-contents)。

- 引言
- 第一部分 做 Amazon 人
    - 1 基石：领导力原则与机制
    - 2 招聘：Amazon 独有的 Bar Raiser 流程
    - 3 组织：可拆分的单线程领导
    - 4 沟通：叙述文与六页纸
    - 5 逆向工作：从想要的客户体验出发
    - 6 指标：管理投入，而非产出
- 第二部分 运转中的发明机器
    - 7 Kindle
    - 8 Prime
    - 9 Prime Video
    - 10 AWS
- 结语：在 Amazon 之外做 Amazon 人
- 附录 A：面试反馈示例
- 附录 B：叙述文的原则与常见问题示例
- 附录 C：书中事件时间线

## 6. 笔记

关键词：机制、Bar Raiser、single-threaded leader、六页纸叙述文、PR/FAQ、投入指标、飞轮、双向门

### 关键概念

这本书被人常引用的概念，按没读过这本书的人能看懂来写。出处是作者网站上的免费文章，2026-12-03 打开核对过。“用到 agent 上”是本仓库的看法，没有做过测试。

1. **好的意愿不管用，机制才管用。** Amazon 有一套写下来的领导力原则。书里的意思是，光写下来改变不了什么。这些原则之所以立得住，是因为被做进了人人都要走的流程里：怎么招人，怎么审计划，怎么把决定写成文字。机制指的就是这样一种流程，不管有没有人记得要努力，想要的行为都会发生。
    - 出处：[作者网站，Amazon 的领导力原则](https://workingbackwards.com/concepts/leadership-principles/)。页面上找到了。
    - 用到 agent 上：完全成立。提示词里的一句话是意愿。交付前必须跑的检查，或者一个做不了禁止动作的工具，才是机制。
2. **Bar Raiser。** 每一轮面试里都有一位受过训练、来自用人团队之外的面试官，叫 Bar Raiser。每位面试官各自对照几条原则评估候选人，先独立写完评估，再一起讨论。Bar Raiser 的职责是在团队急着填坑的时候守住标准，必要时可以否决这次录用。
    - 出处：[Bar Raiser 流程](https://workingbackwards.com/concepts/bar-raiser-hiring/)。页面上找到了。
    - 用到 agent 上：可以用在审查上。负责审查的 agent 要站在这件事之外，按事先定好的标准判断，在看到别人的意见之前先写下自己的结论，并且有权拦住交付。
3. **Single-threaded leadership，单线程负责。** 一件要紧的事，由一位负责人全职只做这一件，需要的团队和资源都归他管。目的是减少对别的团队的依赖，因为等别人是做事变慢的主要原因。为此 Amazon 接受团队之间有一些重复劳动。
    - 出处：[Single-threaded leadership](https://workingbackwards.com/concepts/amazon-single-threaded-teams/)。页面上找到了。
    - 用到 agent 上：成立。一个 agent 或一次会话只负责一件事，这件事要用的文件和工具一并给它。减少 agent 之间的交接，比把它们协调得更好要紧。
4. **用叙述文代替幻灯片：六页纸。** Amazon 的高层会议不用 PowerPoint。开会先由所有人安静地读一份不超过六页的叙述文，读完再讨论。写成完整的句子，作者就得把事实连起来、把推理摆出来，要点式的写法可以把这一步跳过去。页数有上限，逼着人挑出要紧的内容。
    - 出处：[叙述文与决策](https://workingbackwards.com/concepts/narratives-decision-making/)。页面上找到了。
    - 用到 agent 上：两个方向都成立。写成连贯文字的任务说明，比一串零散的要点漏得少。让 agent 用完整的句子写出推理，也更容易看出哪里没想清楚。
5. **逆向工作和 PR/FAQ。** 从想要的客户体验出发，倒推要做什么。工具是 PR/FAQ：动手之前，先写出产品做成那天要发的新闻稿，再列出别人会问的难题和回答。新闻稿读着不让人兴奋，或者问题答不上来，说明这个想法还没准备好。
    - 出处：[Working Backwards PR/FAQ 流程](https://workingbackwards.com/concepts/working-backwards-pr-faq-process/)。页面上找到了。
    - 用到 agent 上：成立。交出任务之前，先把做完的样子和怎么检查写出来。
6. **投入指标和每周业务回顾。** 订单、营收、利润这类产出指标很重要，但没法直接去推。投入指标是团队自己控制得了、又能带出这些结果的东西，比如品类、价格、送货速度，它们变好的时候客户的体验通常也跟着变好。Amazon 每周回顾投入指标，会上的时间花在哪些数变了、为什么变。
    - 出处：[投入指标与 Weekly Business Review](https://workingbackwards.com/concepts/input-metrics/)。页面上找到了。
    - 用到 agent 上：成立。除了看结果好不好，还要看自己控制得了的部分，比如任务说明清不清楚、哪些检查跑了。
7. **飞轮。** 这个概念出自 Jim Collins 的 [Good to Great](22-good-to-great.zh-CN.md)，两位作者说这本书对 Amazon 影响很大。飞轮是一个环，环上的每一部分都在推下一部分，所以在任何一处用的力，都会变成整体的势能。Amazon 拿自己的飞轮来定该盯哪些投入指标：环上的每一部分都是要衡量、要改进的东西。
    - 出处：上面那篇投入指标的文章里讲飞轮方法的一节。页面上找到了。
    - 用到 agent 上：只能算沾边。最接近的是写进说明文件的一条纠正，它让之后每一次运行都变好，下一条纠正也就更省事。
8. **规划和运营节奏。** 每年的规划流程给投入指标和产出指标定目标，给要做的事排先后，再按这个分配人和钱。之后靠每周、每月、每季度的回顾，对照计划看进展。
    - 出处：[Amazon 的运营节奏](https://workingbackwards.com/concepts/amazon-operating-cadence/)。页面上找到了。
    - 用到 agent 上：能用上的不多，只有按固定节奏回顾这个习惯。

### 常和这本书一起被提到的

这几条是 Amazon 的理念，常被人算在这本书头上。它们出自 Jeff Bezos 的致股东信。书里有没有展开讲，没有核对。

1. **单向门和双向门。** 有些决定做了就回不了头，这是单向门，值得慢慢想、仔细想。多数决定发现错了还能改回来，这是双向门，应该让离这件事最近的人用很轻的流程快速定下来。Bezos 提醒的错误是不分情况，一律用重的那套流程。
    - 出处：[Jeff Bezos 2016 年致股东信](https://www.aboutamazon.com/news/company-news/2016-letter-to-shareholders)，信里说很多决定是可以反悔的双向门，细节见前一年的信。页面上找到了。2015 年那封信没能打开。
    - 用到 agent 上：直接成立，也是[该让 agent 自己决定，还是先问我](../scenarios/s05-permissions-and-escalation.zh-CN.md)那一页的底子。改本地草稿是双向门。发送、发布、购买、删除是单向门。
2. **Disagree and commit，以及有七成信息就做决定。** 意见不一致的时候，一个人可以说明自己不同意，同时全力执行这个决定，这比等所有人同意快。多数决定在掌握大约 70% 想要的信息时就该做，等到 90% 通常太慢。
    - 出处：同一封 2016 年的信。页面上找到了。
    - 用到 agent 上：后半句可以当作调研类任务的停止规则。前半句讲的是人。

## 7. 给管理 agent 的人

Amazon 在做产品之前先写新闻稿。把最后一步提到最前面，是逼团队先说清客户是谁、能得到什么，然后才去忙怎么做。写任务说明可以用同一招。把任务交给 agent 之前，先用几句话把做完的结果当成已经存在来描述：谁会用、他现在能做什么、它不管什么。这几句写不出来，agent 也做不到位。

FAQ 那一半是用来找漏洞的。把一个认真的读者看到结果会问的问题列出来，逐条回答；也可以让 agent 先替你把问题列一遍。

input metrics 对验收有帮助。报告好不好这类结果来得晚，也没法直接推动。挑几个你管得了、又会带来好结果的东西来看，比如每个结论有没有出处，agent 有没有列出它没能核实的地方。

相关问题：[交出去的任务跑偏了](../scenarios/s01-delegation-drift.zh-CN.md)

## 8. 来源

1. [Lenny 的 42 本书帖子](https://x.com/lennysan/status/2127506882172731486)：9 位嘉宾提及。
2. [逐字稿档案](https://github.com/ChatPRD/lennys-podcast-transcripts)，截至 2026-01-11：第 3 节的引文和时间。
3. 英文版：[Macmillan](https://us.macmillan.com/books/9781250267603/workingbackwards/)。
4. [Schweitzer](https://www.schweitzer-online.de/buch/Bryar/Working-Backwards/9781250267597/A56409986/)：第 5 节的目录。未与纸质书核对。
5. [Working Backwards 网站，PR/FAQ 资料](https://workingbackwards.com/resources/working-backwards-pr-faq/)：已读的作者材料。
6. [Working Backwards 官网，About](https://workingbackwards.com/about/)：第 1、4 节的作者背景。[Concepts](https://workingbackwards.com/concepts/)：第 1、2 节提到的几种做法。
7. 中文版：[豆瓣](https://book.douban.com/subject/35771946/)。
8. [Working Backwards 官网，Single-Threaded Leadership](https://workingbackwards.com/concepts/amazon-single-threaded-teams/)：第 6 节里 single-threaded leader 这条笔记。
9. 第 6 节的关键概念：作者网站上的免费文章和 Jeff Bezos 2016 年致股东信，链接写在各条概念后面。2026-12-03 打开核对。
