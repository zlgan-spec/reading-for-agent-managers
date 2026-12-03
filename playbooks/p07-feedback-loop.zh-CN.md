---
id: P07
kind: playbook
title: "Feedback Loop"
scenario: S06
books: [B32, B03, B28, B31, B12]
cues: ["纠错机制", "经验沉淀", "给 agent 的规则文件"]
status: untested
lang: zh-CN
---

# 纠错循环 Feedback Loop

[English](p07-feedback-loop.md) · **中文**

[全部 Playbook](INDEX.zh-CN.md) · 对应的问题页：[同样的错误反复出现](../scenarios/s06-repeated-mistakes.zh-CN.md)

把一次纠正变成下一次运行会读到、会检查的东西，让同样的错不再回来。

## 什么时候用

- 同一类错你已经指出过不止一次。
- 这次会话里的纠正，下次会话就没了。
- 你想把带 agent 学到的东西留下来。

## 什么时候不用

- 一个小失误第一次出现。改掉就行。
- 什么都立一条规矩。规则文件太长，要紧的规则反而被淹没。

## 模板

先定改在哪一层。四层的说明在问题页的[能往上改就往上改](../scenarios/s06-repeated-mistakes.zh-CN.md#能往上改就往上改)。错的选项能拿走就直接拿走，模板后面几行可以不填。

```text
错在哪：[发生了什么，附一个例子]
对的是什么样：[..]
改在哪一层：[1 把错的选项拿走 / 2 自动检查 / 3 写成规则]。先试 1，不行再 2，再不行才 3。
规则现在写在哪：[agent 每次开始都会读的那个文件]
交付前的检查：[脚本、测试或清单上的一项]
检查没通过：不交付，报告卡在哪。
用新的输入复测：[日期、结果]
哪天回头看这条规则：[日期]。用不上了就删。

给 agent 的话：
这个错误以前出现过：[描述和例子]。
把对应的检查加到交付前的步骤里，每次都执行，并报告结果。
```

## 例子

这个例子是为了说明用法编的，不是实际发生的案例。

agent 老是引用它没打开过的来源。你把规则写进它的说明文件：报告里的每个来源都必须是这一次运行里打开过的，并写上日期。交付清单加一行：列出来源和各自打开的时间。一周后你换了个题目试，清单有了，但有一个来源没写日期，于是你把措辞收紧。

## 出自哪里

- [Atomic Habits](../books/32-atomic-habits.zh-CN.md)：习惯改不掉就去改系统；让对的做法显而易见、简便易行。
- [Radical Candor](../books/03-radical-candor.zh-CN.md)：直接说哪里不对；先征求批评。
- [Switch](../books/28-switch.zh-CN.md)：修路。
- [Thinking in Systems](../books/31-thinking-in-systems.zh-CN.md)：留意新加的检查在别处带来什么。
- [The Design of Everyday Things](../books/12-the-design-of-everyday-things.zh-CN.md)：出错往往是设计没给提示。

## 怎么知道它有没有用

在同类的新任务上看：这个错还出不出现，检查有没有误报，维护这些规则花了多少工夫。换了模型或工具以后重新看一遍。

这是从上面这些书里提炼、由本仓库改到 agent 上的做法，没有做过对照测试。
