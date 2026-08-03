---
name: agent-architecture-design
description: 设计 AI Agent（智能体）的整体架构：规划、记忆、工具调用、反思循环、终止条件。当用户要设计 Agent / 智能体 / 多智能体系统，或提到 ReAct / Planning / Tool Use / 自主决策 / 多 Agent 协作 / 反思循环时使用。覆盖单 Agent 架构与多 Agent 编排的选型决策。不用于具体工具实现（见 agent-tool-orchestration）、纯 Prompt 设计（见 prompt-engineering-foundation）或确定性 Pipeline 编排（见 ai-workflow-automation）。
license: MIT
metadata:
  domain: 01-ai-engineering
  skill_id: "01-04"
  version: "2.0"
  author: kealin
---

# AI Agent 架构设计

目标是设计一个能「自主规划 + 调用工具 + 根据反馈调整」的智能体，而不是一个被 Prompt 钉死的单轮问答。

## 核心约束

1. **能不用 Agent 就不用。** 单轮 LLM 调用或固定 Pipeline 能解决的，别上 Agent；Agent 的不确定性（走错路、死循环、烧 token）是真实成本。先用最简方案，不够再升级。
2. **工具是手，规划是脑，终止是刹车。** 工具描述写不清，Agent 永远用不对；规划没有终止条件，Agent 会无限徘徊或空转。三者缺一不可。
3. **必须有反思与终止。** 每步要有「是否达成目标 / 是否陷入循环」的判断，否则容易死循环或空转烧钱。
4. **多 Agent 谨慎。** 多 Agent 协作的通信成本和失控风险远高于单 Agent，除非有明确职责边界和编排者，否则优先单 Agent 多工具。
5. **记忆要分级。** 短期记忆（本轮上下文）、长期记忆（跨会话持久化）要分开设计；无限堆短期记忆会撑爆上下文窗口。

## 执行步骤

### 1. 论证是否真需要 Agent
列出任务，问：固定步骤能否解决？能否用一次 LLM 调用 + Few-shot？只有当任务需要「根据中间结果动态决定下一步」时才上 Agent。

### 2. 设计规划循环
采用 ReAct（Reason + Act）模式：每轮 = 观察当前状态 → 推理下一步 → 调用工具 → 观察结果 → 再推理。明确每轮的输入输出结构。

### 3. 定义工具集（见 agent-tool-orchestration）
从任务目标反推原子能力，每个能力一个工具。工具总数控制在模型管理能力内（通常 < 20，太多需分层检索）。

### 4. 设计终止条件（最易遗漏）
- 成功条件：什么算任务完成（如生成了最终答案 / 达到目标状态）。
- 失败条件：最大轮次上限、重复动作检测、连续错误次数阈值——触发即停止，避免死循环。
- 把最大轮次硬编码在编排层，不能只靠模型自觉。

### 5. 记忆设计
- 短期：本轮对话 + 工具返回，注意上下文长度，必要时摘要压缩。
- 长期：跨会话的关键信息持久化到外部存储（向量库/数据库），按需检索。

### 6. 评估
准备一组测试任务，测：是否选对工具、是否在合理轮次内完成、是否触发终止兜底、总 token 成本。

## 高频踩坑点

| 问题 | 原因 | 解决方案 |
|------|------|----------|
| 死循环烧 token | 没有最大轮次上限 | 编排层硬编码轮次上限和重复动作检测 |
| 选错工具/不调工具 | 工具描述不清或工具过多 | 完善 description（见 agent-tool-orchestration），分层减少暴露数 |
| 规划跑偏后无法纠正 | 缺反思环节 | 每轮加「是否接近目标」自检，偏了就重来 |
| 多 Agent 通信混乱 | 没有明确编排者 | 设一个 orchestrator 分派，子 Agent 只回结果 |
| 上下文爆掉 | 短期记忆无限累积 | 对历史摘要压缩，超长就截断旧消息 |
| 任务"完成"但结果错 | 成功条件定义太模糊 | 成功条件可验证（如「输出含 X 字段且通过校验」） |

## 输出格式

```yaml
need_agent: true
reason: "任务需根据中间检索结果动态决定是否追问"
pattern: react
tools: [search_kb, query_db, ask_user]
loop:
  max_steps: 10
  stop_on: [goal_reached, repeated_action, error_threshold]
  reflection: "每轮判断是否接近目标"
memory:
  short_term: summarize_when_over_2000_tokens
  long_term: vector_store_on_user_profile
eval: agent_testset.jsonl
```

## 验收清单

- [ ] 已论证固定方案无法解决，确需 Agent
- [ ] 有硬编码的最大轮次/重复检测/错误阈值
- [ ] 成功与失败条件都可验证
- [ ] 工具描述清晰且数量合理
- [ ] 准备测试集测过完成率、平均轮次、token 成本