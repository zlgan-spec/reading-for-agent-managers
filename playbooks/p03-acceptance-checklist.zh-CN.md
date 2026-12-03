---
id: P03
kind: playbook
title: "Acceptance Checklist"
scenario: S07
books: [B29, B34, B01, B04]
cues: ["验收清单", "怎么算做完", "怎么检查 agent 的产出"]
status: untested
lang: zh-CN
---

# 验收清单 Acceptance Checklist

[English](p03-acceptance-checklist.md) · **中文**

[全部 Playbook](INDEX.zh-CN.md) · 对应的问题页：[说做完了，但不达标](../scenarios/s07-done-but-not-done.zh-CN.md)

规定 agent 交结果时要带上什么，再加一张你自己核对用的短清单，让做完了这句话带着证据来。

## 什么时候用

- 结果交回来都说做完了，一看不达标。
- 你同时带几个 agent，卡在你看不过来。
- 结果要发给别人。

## 什么时候不用

- 用完就丢的草稿，错了也没关系，直接用。
- 没有固定要求的创作。当读者去读，不用硬套清单。

## 模板

```text
要求 agent 交付时带上：
1. 结果在哪：文件、链接、具体位置。
2. 任务说明里的每条要求：满足还是没满足，在哪里能看到。
3. 它做了哪些检查，每项的结果。
4. 没做的、没能核实的、靠推测的，逐条列出。

你自己核对：
[ ] 标成满足的要求：随机抽 [3 到 5] 条对着结果看。
[ ] 事实、数字、来源：随机抽 [3 到 5] 处对原始出处。
[ ] 第 4 项里的每一条都看过并做了决定。
[ ] 要发给别人吗？要的话全部核对。
[ ] 结论：通过 / 未通过，写明原因。
```

## 例子

这个例子是为了说明用法编的，不是实际发生的案例。

一份带价格的市场摘要。agent 交回了文件、每条要求一行的对照、它打开过的来源，并说明有两个价格没能确认。你随机挑五个价格去厂商页面核对，把那两个没确认的看了，带着一处更正退回去。

## 出自哪里

- [The Goal](../books/29-the-goal.zh-CN.md)：最慢的一步决定整体的速度；agent 把生产提速以后，这一步是你的验收。
- [How to Measure Anything](../books/34-how-to-measure-anything.zh-CN.md)：先说清量的是什么；好数的往往最不重要。
- [High Output Management](../books/01-high-output-management.zh-CN.md)：算数的是能用的产出。
- [Working Backwards](../books/04-working-backwards.zh-CN.md)：盯住你管得了的投入。

## 怎么知道它有没有用

记一两周三个数：一次通过的比例，你花在每份结果上的时间，返工的轮数。

这是从上面这些书里提炼、由本仓库改到 agent 上的做法，没有做过对照测试。
