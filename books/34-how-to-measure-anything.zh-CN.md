---
id: B34
kind: book
title: "How to Measure Anything"
topics: ["thinking"]
guest_mentions: 4
transcript_guests: 3
body_status: catalog_only
scenarios: [S07]
checked: 2026-12-02
lang: zh-CN
source: 34-how-to-measure-anything.md
source_sha256: 22aa011b8f55a6189a684eab56c828b123ad15a08f4389f3fe3a1dec4db5fd38
---

# How to Measure Anything

[English](34-how-to-measure-anything.md) · **中文**

Douglas W. Hubbard · 思考 · 4 位嘉宾提及 · 中文版：《数据化决策》

读这本书：[中文版，豆瓣](https://book.douban.com/subject/36077485/) · [英文版，Wiley](https://www.wiley.com/en-us/How+to+Measure+Anything%3A+Finding+the+Value+of+Intangibles+in+Business%2C+3rd+Edition-p-9781118539279)

## 1. 概览

Hubbard 认为，决策所依赖的任何东西都可以测量，因为测量的意思是降低不确定性，不是达到确定。

写给被告知某个指标“无法量化”、却仍然必须做决定的人。

本页依据：目录、关于这本书的公开资料、嘉宾逐字稿。

## 2. 为什么读

它问如何测量看起来测不了的东西，答案是校准过的估计、信息的价值、抽样、贝叶斯和蒙特卡洛风险模型。

## 3. 谁推荐，为什么

Lenny 的配图记了 4 次提及。逐字稿档案比配图早，这里能查到出处的少一些。逐字稿里有 3 位嘉宾提到这本书：3 位都在闪电轮，回答最推荐哪本书。

| 嘉宾 | 节目，时间 | 场景 | 给出的理由 |
|---|---|---|---|
| Ben Williams | [How Snyk built a product-led growth…](https://github.com/ChatPRD/lennys-podcast-transcripts/blob/main/episodes/ben-williams/transcript.md), 2022-11-06, 01:25:34 | 闪电轮，三本中的第一本 | 给 "anyone with more than a passing interest in data" |
| Ethan Smith | [The ultimate guide to AEO: How to get…](https://github.com/ChatPRD/lennys-podcast-transcripts/blob/main/episodes/ethan-smith/transcript.md), 2025-09-14, 01:04:25 | 闪电轮，排在情商和说服类书之后的第三本 | "about measuring things that are not immediately obvious to measure" |
| John Cutler | [What differentiates the…](https://github.com/ChatPRD/lennys-podcast-transcripts/blob/main/episodes/john-cutler/transcript.md), 2023-01-15, 01:32:11 | 闪电轮，第一本 | 回答 Amplitude 里的人问 "which metric to measure" |

引文对照逐字稿核对，未对照音频。

## 4. 作者与背景

Hubbard 是测量和决策分析顾问。2007 年首版。

## 5. 目录

英文版（Wiley，2010，第二版），章标题依据 Open Library 所列：

章名由本仓库按英文版翻译，和中文版的章名不一定一致。英文原文见[英文页](34-how-to-measure-anything.md#5-contents)。

- 无形之物与挑战
- 凭直觉测量的习惯：Eratosthenes、Enrico 与 Emily
- 无形之物的错觉：为什么说没法测量的其实能测量
- 把测量问题说清楚
- 校准估计：你现在知道多少？
- 用建模来测量风险
- 测量信息的价值
- 过渡：从测量什么到怎样测量
- 对现实抽样：观察一部分怎样告诉我们全部
- 贝叶斯：在已知的基础上再加一点
- 偏好与态度：测量柔软的一面
- 终极的测量工具：人的判断
- 给管理用的新测量工具
- 一种通用的测量方法：应用信息经济学

## 6. 笔记

关键词：澄清链（clarification chain）、测量是为了减少不确定性、信息的价值（value of information）、测量倒置（measurement inversion）、小数据

- 澄清链。只要它重要，就能被观察或探测到。能被探测到，就能探测出一个量，或一个可能的范围。能探测出一个范围，就能测量。Hubbard 说，你觉得某样东西测不了，是因为你想问题的方式不对。先把意思问清楚：它是什么，多一点时你会看到什么，你为什么在意，也就是哪个决定会取决于这个结果。

- 测量是为了减少不确定性。多数人以为测量必须给出精确数值，其实不用。Hubbard 把测量定义为：基于观察、用数量表达的不确定性的减少。哪怕只减少一点，也可能很有价值。把不确定性明说出来，用范围或概率表示，是量化风险、计算信息价值的唯一办法。方法不必完美，只要比你现在用的更好。

- 信息的价值。经验法则：信息的价值，等于判断错的代价乘以判断错的概率。用它决定什么值得测，比如花 $50,000 把某项效率提升测得更准，值不值。

- 测量倒置。你测得最多的，可能最不重要。你测得最少的，可能最重要。Hubbard 做美国海军陆战队燃油预测时，陆战队认为遇敌的概率是燃油用量的主要预测因素，结果不是。单个最大的因素，是车队走的路是铺装路还是碎石路。不知道一个变量值多少价值，你可能在测不该测的，或漏掉该测的。

- 小数据。你手上的数据比你想的多：要测的东西多半有人测过，你也有历史数据。你需要的数据也比你想的少："if you know almost nothing, almost anything will tell you something."。五数法则（Rule of Five）：随机抽五个样本，总体中位数落在最小值和最大值之间的概率是 93.75%。

## 7. 给管理 agent 的人

想知道 agent 干得好不好，很多人卡在觉得质量没法量。Hubbard 的办法是先把话说清楚：你说的好是什么，好的时候能看到什么，这个结果会影响你哪个决定。说清楚以后，多半能找到看得见的东西：返工了几次，有几处事实错误，你改了多少才敢用。

他说测量是为了少一点不确定，不用等到精确。随机抽 5 份产出仔细看一遍，心里就有数了，比凭印象判断可靠，也比逐份检查省力。

值不值得量，用他给的算法：判断错了的代价，乘以判断错的可能。错了也无所谓的任务，直接用；要发给别人的东西错了代价大，才值得花时间核对。

留意他说的 measurement inversion：最容易数的往往最不重要。字数、步骤数、agent 自己说的做完了，都好数，都说明不了产出对不对。

相关问题：[说做完了，但不达标](../scenarios/s07-done-but-not-done.zh-CN.md)

## 8. 来源

1. [Lenny 的 42 本书帖子](https://x.com/lennysan/status/2127506882172731486)：4 位嘉宾提及。
2. [逐字稿档案](https://github.com/ChatPRD/lennys-podcast-transcripts)，截至 2026-01-11：第 3 节的引文和时间。
3. 英文版记录：[Open Library](https://openlibrary.org/books/OL24521394M)：第 5 节的目录。未与纸质书核对。
4. [Wiley 书页，第 3 版](https://www.wiley.com/en-us/How+to+Measure+Anything%3A+Finding+the+Value+of+Intangibles+in+Business%2C+3rd+Edition-p-9781118539279)：第 4 节的作者背景。初版年份：[维基百科](https://en.wikipedia.org/wiki/Douglas_W._Hubbard)。
5. 中文版：[豆瓣](https://book.douban.com/subject/36077485/)。
6. 第 6 节的笔记：anything can be measured 在 [Wiley 的第 1 章节选](https://catalogimages.wiley.com/images/db/pdf/9781118539279.excerpt.pdf)里；measurement inversion 出现在[作者网站](https://hubbardresearch.com/)上。clarification chain、测量的定义、信息的价值、Rule of Five 这几条，在这一页打开过的来源里都没有找到，未核实。
