---
name: ai-workflow-automation
description: 设计 AI 工作流自动化：Pipeline、DAG、节点编排、任务调度。当用户要搭 AI 工作流、做 Pipeline 编排、定时任务、用 n8n/Dify/扣子/Airflow/Prefect，或提到工作流 / 自动化 / Pipeline / DAG / 定时任务时使用。覆盖确定性编排、断点续跑、节点重试。不用于需要动态决策的 Agent（见 agent-architecture-design）。
license: MIT
metadata:
  domain: 01-ai-engineering
  skill_id: "01-19"
  version: "2.0"
  author: kealin
---

# AI 工作流自动化

目标是用确定性 Pipeline 把多步骤 AI 任务串起来自动执行，而非每步人工触发。

## 核心约束

1. **确定性优先于智能。** 步骤可预定义、顺序固定就走工作流（DAG），需要动态决策（「下一步该干啥不确定」）才上 Agent；别把确定流程硬塞进 Agent。
2. **每步可独立测试与重试。** 节点失败只重跑该节点，不波及全链路；落地中间产物支持断点续跑。
3. **可观测可回放。** 记录每步输入输出，能从中间断点续跑，能定位哪步出错。
4. **节点间数据 schema 明确。** 节点 IO 的数据结构显式定义，避免隐式依赖导致「上游改了下游崩」。
5. **失败有兜底。** 重试次数耗尽进死信处理（告警/人工介入），不让失败任务静默丢失。

## 执行步骤

### 1. 拆步骤画 DAG
把流程拆成原子节点，明确依赖关系与可并行点。确认每步是确定的（不需要动态决策），否则该环节该用 Agent。

### 2. 选平台
- n8n：可视化，集成多，适合轻量。
- Dify/扣子：AI 应用导向，自带 LLM 节点。
- Airflow/Prefect：复杂定制与大规模，代码定义 DAG。

### 3. 定义节点与数据 schema
每个节点：输入 schema、处理逻辑、输出 schema、失败处理（重试次数/超时）。节点间数据结构显式声明。

### 4. 调度与重试
触发方式：定时（cron）/事件/Webhook。节点失败重试（次数+退避），重试耗尽进死信；中间产物落地支持断点续跑。

### 5. 监控
每步耗时、失败率、数据量监控；异常告警。

## 高频踩坑点

| 问题 | 原因 | 解决方案 |
|------|------|----------|
| 一步失败全链重来 | 无中间产物 | 落地中间产物，支持断点续跑 |
| 数据流转错乱 | 节点间 schema 不明 | 显式定义节点 IO schema |
| 难排查 | 无步骤日志 | 每步记录输入输出与耗时 |
| 失败任务静默丢失 | 无死信处理 | 重试耗尽进死信 + 告警 |
| 确定流程却用 Agent | 没分清工作流与 Agent | 固定步骤用工作流，动态决策才用 Agent |
| 上游改下游崩 | 隐式数据依赖 | 节点 IO schema 显式契约化 |

## 输出格式

```yaml
platform: dify
nodes:
  - {id: fetch, type: source, output_schema: raw_data, retry: 3}
  - {id: clean, type: transform, input: raw_data, output: clean_data, retry: 3}
  - {id: summarize, type: llm, input: clean_data, output: summary, timeout: 60s, retry: 2}
schedule: "0 9 * * *"
on_failure: {dead_letter: true, alert: ops}
checkpoint: 每节点产物落地，支持断点续跑
```

## 验收清单

- [ ] 流程是确定性的（否则该环节用 Agent）
- [ ] 每节点有输入/输出 schema
- [ ] 中间产物落地，支持断点续跑
- [ ] 节点失败有重试 + 死信兜底
- [ ] 每步有日志，异常可定位/告警