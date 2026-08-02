---
name: multi-agent-coding-collaboration
description: 多 Agent 编程协作。当用户用 CrewAI、AutoGen、LangGraph 等编排多个 AI Agent、做任务分解与 Agent 分工、或提到"CrewAI""AutoGen""LangGraph""多 Agent""任务分解""Agent 协作"时使用。覆盖任务可分解性判断、Agent 角色与交接、可控边界、失败兜底。强调能单 Agent/单次完成的别上多 Agent、Agent 间交接要可校验、有人工 checkpoints、不失控。不用于单工具使用（见 cursor-mastery/claude-code-engineering），不用于 CI 自动化（见 ai-workflow-automation）。
license: MIT
metadata:
  domain: 11-ai-coding
  category: multi-agent
  skill_id: "11-17"
  version: "2.0"
  author: kealin
---

# 多 Agent 编程协作

目标是用多 Agent 解决真正需要并行/多角色分工的复杂任务，且整个过程可控、可校验，而不是为了炫技堆 Agent。

## 核心约束

1. **能单 Agent 完成就别上多 Agent。** 多 Agent 带来协调成本与不确定性，只有任务确实可分解、需并行/多角色才用。
2. **任务可分解才分解。** 每个子任务要有清晰输入输出边界；强耦合任务硬拆只会制造交接 bug。
3. **Agent 间交接要可校验。** 上游产出要有结构化 schema，下游做校验，坏数据不往下传。
4. **设人工 checkpoints。** 关键节点（如代码合入、外部执行）需人工确认，不全自动放飞。
5. **有失败兜底。** 单个 Agent 失败要有重试/降级/人工介入路径，不能整链崩溃。

## 执行步骤

1. **判断必要性**：任务是否真的需要多角色/并行？能单 Agent 完成就别上多 Agent。
2. **任务分解**：把任务拆成有清晰边界的子任务，定义每步输入输出 schema。
3. **角色与编排**：用 CrewAI/AutoGen/LangGraph 分配角色与流程（串行/并行/循环）。
4. **交接校验**：每步产出做 schema 校验，失败重试或转人工。
5. **Checkpoints**：在关键节点设人工确认（合入/部署/外部调用）。
6. **兜底与监控**：定义单 Agent 失败的重试/降级/人工介入，全链可观测。

## 判断与边界

- 何时用：任务确实可分解、需多角色/并行编排。
- 何时不用：单工具使用（见 cursor-mastery/claude-code-engineering）；CI 自动化（见 ai-workflow-automation）。
- 边界：多 Agent 框架 API 随版本变，引用时标框架与版本，以本地文档为准。

## 高频踩坑点

| 问题 | 原因 | 解决方案 |
|------|------|----------|
| 为炫技堆 Agent | 不需要多 Agent | 能单 Agent 完成就别上多 Agent |
| 交接处数据坏掉 | 产出无 schema 校验 | 上游结构化产出，下游校验，坏数据不传 |
| 全自动失控 | 无人工 checkpoints | 关键节点人工确认 |
| 单点失败整链崩 | 无兜底 | 单 Agent 失败重试/降级/人工介入 |
| 强耦合任务硬拆 | 制造交接 bug | 任务确实可分解才拆 |

## 输出格式

```markdown
## 必要性判断
- 为何需要多 Agent：<…>（如不需要，建议单 Agent）

## 任务分解（输入/输出 schema）
- 子任务 1：<输入> → <输出 schema>
- 子任务 2：<…>

## 编排（框架/版本）
- 角色 / 流程：<串行/并行/循环>

## 交接校验 & Checkpoints
- 每步 schema 校验
- 人工确认点：<合入/部署/外部调用>

## 兜底
- 单 Agent 失败：重试 / 降级 / 人工介入
```

## 何时该用多 Agent

适用信号：

- 任务有天然多角色分工（调研/编码/审查/测试）。
- 子任务可并行且边界清晰。
- 单 Agent 上下文已超载、质量下降。

不该用的信号：

- 任务本身简单，单 Agent 一次就能做好。
- 子任务强耦合，拆开反而制造交接复杂度。
- 团队没有可观测/兜底能力，多 Agent 失控无法定位。

## 可控性设计

- 每个 Agent 限定工具与权限（最小化）。
- 限定最大迭代/Token，防死循环。
- 全链路结构化日志：谁交给了谁、产出了什么、是否通过校验。
- 关键节点（代码合入、外部执行、资金/数据变更）强制人工确认。

## 验收清单

- [ ] 已确认任务确需多 Agent
- [ ] 子任务边界清晰，有输入输出 schema
- [ ] 交接处有 schema 校验
- [ ] 关键节点有人工 checkpoints
- [ ] 单 Agent 失败有兜底与监控
