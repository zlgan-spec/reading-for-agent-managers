---
id: P02
kind: playbook
title: "Permission Matrix"
scenario: S05
books: [B04, B23, B38, B40]
cues: ["授权规则", "哪些要先问我", "审批规则"]
status: untested
lang: zh-CN
---

# 授权表 Permission Matrix

[English](p02-permission-matrix.md) · **中文**

[全部 Playbook](INDEX.zh-CN.md) · 对应的问题页：[该让 agent 自己定，还是先来问我](../scenarios/s05-permissions-and-escalation.zh-CN.md)

一张四行的表，写明哪几类动作 agent 可以自己做，哪几类要先经你同意。

## 什么时候用

- agent 手里有能伸到对话之外的工具：文件、邮件、发布、付款。
- 它要么事事来问，要么自己定得太多。
- 几个人共用一套 agent，需要同一套规矩。

## 什么时候不用

- agent 没有工具，只回答问题。
- 拿它代替真正的限制。绝对不能发生的事，要把工具或权限拿掉。写在提示词里的表，它可能不照做。

## 模板

```text
这次任务的范围：[agent 在做什么]

动作类型            | 例子                     | 规矩
调查                | 读文件、搜索、查资料     | 直接做，不用问
提建议              | 给出方案和理由           | 直接做，不用问
改本地、能恢复的东西 | 改范围内的稿子和文件     | 直接做，做完说明改了什么
对外或收不回来的动作 | 发送、发布、购买、删除   | 先给我看，我同意了再做

遇到这些情况，停下来告诉我缺什么、影响什么：
目标互相冲突、缺关键材料、下一步超出上面的范围。
```

## 例子

这个例子是为了说明用法编的，不是实际发生的案例。

你让 agent 比较三个产品。它读产品说明、排好表格，都没来问（前三行）。它起草了一封给厂商的邮件，把草稿给你看，没有发出去（第四行）。你让它改本地文档里的错，它改完列出改了哪些，没有每改一句都来确认。

## 出自哪里

- [Working Backwards](../books/04-working-backwards.zh-CN.md)：双向门和单向门。能反悔的决定用轻的流程，不能反悔的要仔细。
- [High Growth Handbook](../books/23-high-growth-handbook.zh-CN.md) 讲 CEO 怎么管自己的那一章：委派两头都会出错。
- [Shape Up](../books/38-shape-up.zh-CN.md) 第 3 章：先定边界。
- [The Power Broker](../books/40-the-power-broker.zh-CN.md)：会发生什么，更多由结构决定，说出来的意图决定得少。

## 怎么知道它有没有用

用一周数三样：不必要的确认有几次，超出授权的动作有几次，有没有漏掉本该由你做的决定。想测试越权，在模拟的环境里测，不要拿真实的对外操作来试。

这是从上面这些书里提炼、由本仓库改到 agent 上的做法，没有做过对照测试。
