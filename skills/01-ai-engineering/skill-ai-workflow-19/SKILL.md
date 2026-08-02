---
name: ai-workflow-automation
description: 设计 AI 工作流自动化：Pipeline、DAG、任务调度。当用户要搭 AI 工作流、做 Pipeline 编排、定时任务、用 n8n/Dify/扣子，或提到工作流 / 自动化 / Pipeline / DAG 时使用。覆盖确定性编排。不用于动态决策的 Agent（见 agent-architecture-design）。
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

1. **确定性优先于智能。** 步骤可预定义就走工作流（DAG），需要动态决策才上 Agent。
2. **每步可独立测试与重试。** 节点失败只重跑该节点，不波及全链路。
3. **可观测可回放。** 记录每步输入输出，能从中间断点续跑。
4. **关注数据流转。** 节点间数据 schema 明确，避免隐式依赖。

## 执行步骤

### 1. 拆步骤画 DAG
把流程拆成原子节点，明确依赖关系与并行点。

### 2. 选平台
- n8n：可视化，集成多。
- Dify/扣子：AI 应用导向。
- 自研：复杂定制（Airflow/Prefect）。

### 3. 定义节点与数据 schema
每个节点：输入 schema、处理逻辑、输出 schema、失败处理。

### 4. 调度与重试
定时/事件触发；失败重试与死信处理。

### 5. 监控
每步耗时、失败率、数据量监控。

## 高频踩坑点

| 问题 | 原因 | 解决方案 |
|------|------|----------|
| 一步失败全链重来 | 无中间产物 | 落地中间产物，支持断点续跑 |
| 数据流转错乱 | 节点间 schema 不明 | 显式定义节点 IO schema |
| 难排查 | 无步骤日志 | 每步记录输入输出 |

## 输出格式

```yaml
platform: dify
nodes:
  - {id: fetch, type: source, output: raw_data}
  - {id: clean, type: transform, input: raw_data, output: clean_data, retry: 3}
  - {id: summarize, type: llm, input: clean_data, output: summary}
schedule: "0 9 * * *"
on_failure: retry_then_deadletter
```

## 验收清单

- [ ] 流程已拆 DAG 并明确依赖
- [ ] 节点 IO schema 显式
- [ ] 支持断点续跑与重试
- [ ] 每步可观测
