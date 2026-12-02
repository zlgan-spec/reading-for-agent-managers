# Playbook

[English](INDEX.md) · **中文**

[返回首页](../README.zh-CN.md) · [按问题查](../scenarios/INDEX.zh-CN.md) · [全部 42 本书](../books/INDEX.zh-CN.md)

七个可以直接复制、单独使用的小工具。每个都把一个问题页变成一份模板，带一个例子，以及怎么判断它有没有用。

| Playbook | 什么时候用 | 对应的问题页 |
|---|---|---|
| [任务说明 Task Brief](p01-task-brief.zh-CN.md) | 准备把任务交出去 | [交出去的任务跑偏了](../scenarios/s01-delegation-drift.zh-CN.md) |
| [授权表 Permission Matrix](p02-permission-matrix.zh-CN.md) | 要说清 agent 哪些事可以不问就做 | [该让 agent 自己定，还是先来问我](../scenarios/s05-permissions-and-escalation.zh-CN.md) |
| [验收清单 Acceptance Checklist](p03-acceptance-checklist.zh-CN.md) | 交回来的活说做完了 | [说做完了，但不达标](../scenarios/s07-done-but-not-done.zh-CN.md) |
| [停止条件 Stop Criteria](p04-stop-criteria.zh-CN.md) | 审个没完，要决定什么时候停 | [改了很多轮还收不了尾](../scenarios/s02-review-loops.zh-CN.md) |
| [评估计划 Evaluation Plan](p05-evaluation-plan.zh-CN.md) | 要判断一个 agent、一段提示词或一套做法行不行 | [几个模型都说对，但不知道到底对不对](../scenarios/s04-decisions-and-evaluation.zh-CN.md) |
| [交接单 Agent Handoff](p06-agent-handoff.zh-CN.md) | 活要交给另一个会话或 agent | [换个会话就要从头讲一遍](../scenarios/s03-handoffs-and-repeated-work.zh-CN.md) |
| [纠错循环 Feedback Loop](p07-feedback-loop.zh-CN.md) | 同样的错又出现了 | [同样的错误反复出现](../scenarios/s06-repeated-mistakes.zh-CN.md) |

一件事从头到尾常见的用法：开始前用任务说明和授权表；交回来时用验收清单和停止条件；要接着做就留交接单；同一个错出现第二次时用纠错循环；决定以后还这样做不做时用评估计划。

这些是从书里提炼、由本仓库改到 agent 上的做法，没有做过对照测试。例子都是为说明用法编的。
