---
name: agent-architecture-design
description: 设计 AI Agent（智能体）的整体架构：规划、记忆、工具调用、反思循环。当用户要设计 Agent / 智能体 / 多智能体系统，或提到 ReAct / Planning / Tool Use / 自主决策 / 多 Agent 协作时使用。覆盖单 Agent 架构与多 Agent 编排。不用于具体工具实现（见 agent-tool-orchestration）或纯 Prompt 设计（见 prompt-engineering-foundation）。
license: MIT
metadata:
  domain: 01-ai-engineering
  skill_id: "01-04"
  version: "2.0"
  author: kealin
---

# AI Agent 架构设计

目标是设计一个能"自主规划 + 调用工具 + 根据反馈调整"的智能体，而不是一个被 Prompt 钉死的单轮问答。

## 核心约束

1. **能不用 Agent 就不用。** 单轮 LLM 调用或固定 Pipeline 能解决的，别上 Agent；Agent 的不确定性（走错路、死循环）是真实成本。
2. **工具是 Agent 的手，规划是 Agent 的脑。** 工具描述写不清楚，Agent 永远用不对；规划没有终止条件，Agent 会无限徘徊。
3. **必须有反思与终止。** 每步要有"是否达成目标"的判断，否则容易死循环或空转。
4. **多 Agent 谨慎。** 多 Agent 协作的通信成本和失控风险远高于单 Agent，除非有明确分工理由。

## 执行步骤

### 1. 判断是否需要 Agent
判断标准：任务是否需要动态决策（下一步做什么依赖上一步结果）？工具组合是否无法预先确定？都是 → Agent；否则用 Pipeline。

### 2. 定义能力边界
- Agent 能做什么、不能做什么（明确禁止域）。
- 成功与失败的判定标准。

### 3. 设计工具集（见 agent-tool-orchestration 技能）
- 每个工具有清晰的 name、description、input/output schema。
- 工具数量控制在 Agent 能理解的范围内（通常 < 20，多了用分层/检索）。

### 4. 设计控制循环
- ReAct 模式：思考 → 行动 → 观察 → 再思考。
- 设最大步数、最大 token、超时等硬约束防止失控。
- 设计错误恢复：工具失败时 Agent 如何处理。

### 5. 多 Agent 编排（如需要）
- 明确每个 Agent 的职责、通信协议、共享状态。
- 优先用 supervisor-worker 模式，少用对等网状。

## 高频踩坑点

| 问题 | 原因 | 解决方案 |
|------|------|----------|
| Agent 反复调用同一工具 | 缺乏进度感知或终止判断 | 在状态里记录已做步骤，每步判断是否完成 |
| 工具用错参数 | 工具描述/schema 不清 | 写清 description + JSON schema + few-shot |
| 死循环烧钱 | 没设最大步数 | 硬性 max_steps / max_tokens / timeout |
| 多 Agent 互相扯皮 | 职责重叠或通信协议模糊 | 严格切分职责，supervisor 统筹 |

## 输出格式

```yaml
agent:
  goal: <一句话目标>
  boundaries: [<禁止域>]
  tools: [<引用工具集>]
  loop: react  # react / plan-execute / reflexion
  control:
    max_steps: 15
    max_tokens_per_step: 2000
    timeout: 120s
  termination: <达成条件>
multi_agent:  # 如有
  topology: supervisor-worker
  roles: [...]
```

## 验收清单

- [ ] 已论证"必须用 Agent"而非 Pipeline
- [ ] 工具集描述清晰且数量合理
- [ ] 有最大步数/超时等硬约束
- [ ] 有明确的终止与失败判定
