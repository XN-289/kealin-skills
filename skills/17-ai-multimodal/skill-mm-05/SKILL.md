---
name: ai-agent-platform-selection
description: AI Agent 开发框架选型与对比。当用户需要为新项目选择 Agent 框架、对比 CrewAI / AutoGen / LangGraph / OpenAI Swarm、做架构迁移决策、评估自研 vs 开源 ROI，或提到 Agent框架对比、CrewAI、AutoGen、LangGraph、Swarm、Agent平台选型时使用。覆盖四框架能力矩阵、选型决策树、迁移成本评估。不负责具体 Agent 编码实现（属 17-06/07）或市场分析（属 17-12）。
license: MIT
metadata:
  domain: 17-ai-multimodal
  category: agent-platform
  skill_id: "17-05"
  version: "2.0"
  author: kealin
---

# AI Agent 平台选型

目标是为项目选最匹配的 Agent 框架，而非追新。所有框架都在快速迭代，API 频繁变化，选型必须基于真实场景 POC，而非仅看文档和 demo。

## 核心约束

1. **生产优先看 LangGraph**：目标生产部署、复杂状态管理时优先 LangGraph；它能做检查点和会话恢复。
2. **角色协作用 CrewAI**：明确流水线加角色分工的场景，角色定义直观、编排简洁。
3. **代码执行/群聊用 AutoGen**：需要原生代码执行、多专家群聊讨论时选 AutoGen。
4. **避免过度设计**：简单任务单 Agent 加工具调用就够，不要为了用多 Agent 而拆。
5. **POC 驱动**：在真实数据上做 POC，公开 benchmark 仅供参考，框架 API 随时变。

## 执行步骤

### 1. 四框架能力对比

| 维度 | CrewAI | AutoGen | LangGraph | Swarm |
|------|--------|---------|-----------|-------|
| 核心范式 | 角色扮演 | 对话式协作 | 状态图编排 | 轻量编排 |
| 学习曲线 | 低 | 中 | 高 | 极低 |
| 灵活性 | 中 | 高 | 极高 | 低 |
| 多 Agent | 优秀 | 优秀 | 好 | 基础 |
| 状态管理 | 基础 | 中 | 优秀 | 无 |
| 代码执行 | 有限 | 优秀 | 中 | 无 |
| 检查点/恢复 | 无 | 基础 | 原生 | 无 |
| 生产就绪 | 中 | 好 | 优秀 | 实验性 |

### 2. 选型决策树

按关键决策因素依次判断：（完整能力矩阵、决策树、迁移成本评估见 `assets/agent-platform-comparison-matrix.md`）

1. 是否生产部署且需复杂状态 -> 是 -> LangGraph
2. 是否多 Agent 协作 -> 是 -> 需代码执行 -> AutoGen；否则 -> CrewAI
3. 是否简单任务编排 -> 是 -> Swarm
4. 默认 -> LangGraph（最通用）

### 3. CrewAI 适用：内容创作流水线

研究 -> 大纲 -> 写作 -> 审核 -> 发布，角色定义直观，顺序或并行编排。用 Process.sequential 串联 Task，expected_output 明确产出。

### 4. AutoGen 适用：代码审查系统

多专家（代码审查、安全、架构）群聊讨论，AssistantAgent 加 UserProxyAgent，GroupChat 配 round_robin 或 auto 发言选择，code_execution_config 用 Docker 隔离。

### 5. LangGraph 适用：客服系统

状态图管理多轮对话流，条件分支处理订单查询/退款/转人工，检查点支持会话恢复，流式输出降低首字延迟。

## 高频踩坑点

| 问题 | 原因 | 解决方案 |
|------|------|----------|
| 多 Agent 成本爆炸 | N 个 Agent 对话 token 指数增长 | 设 token 预算上限，能用单 Agent 不用多 Agent |
| 调试极困难 | 多 Agent 调用链长 | 全链路日志加轨迹追踪（LangSmith/langfuse） |
| 框架升级后 API 全崩 | 框架迭代快 | Agent 逻辑与框架解耦，降低迁移成本 |
| Agent 间死锁 | 循环依赖或互相等待 | 设最大轮次和超时，明确终止条件 |
| 代码执行 Agent 安全风险 | 任意代码执行 | Docker 沙箱隔离，禁止网络，限制资源 |
| 选了实验性框架上不了生产 | Swarm 等尚不成熟 | 生产场景只选 LangGraph/AutoGen/CrewAI |

## 输出格式

> 完整可复用模板见 `assets/agent-platform-comparison-matrix.md`，复制后按项目场景填充。

`json
{
  "recommendation": {
    "primary_framework": "LangGraph",
    "reason": "生产就绪度高，状态管理能力强，社区活跃",
    "alternatives": ["CrewAI", "AutoGen"]
  },
  "comparison_matrix": {
    "learning_curve": {"crewai": "low", "autogen": "medium", "langgraph": "high"},
    "production_readiness": {"crewai": "medium", "autogen": "good", "langgraph": "excellent"},
    "flexibility": {"crewai": "medium", "autogen": "high", "langgraph": "very_high"}
  },
  "migration_guide": {"from": "CrewAI", "to": "LangGraph", "estimated_effort": "2-3 weeks",
    "key_changes": ["状态图替代角色定义", "检查点替代简单记忆"]}
}
`

## 验收清单

- [ ] 选型基于真实场景 POC，而非仅文档 demo
- [ ] 已评估学习曲线与团队能力匹配度
- [ ] 给出主推荐加备选加迁移成本
- [ ] Agent 逻辑与框架解耦，降低锁定风险
- [ ] 生产场景未选实验性框架