---
name: ai-agent-memory-state-management
description: AI Agent 的记忆与状态管理。当用户需要设计长期对话记忆、管理对话历史、做上下文压缩、向量检索记忆、MemGPT 分层记忆、会话恢复、用户画像学习，或提到 Agent记忆、状态管理、对话历史、向量存储、MemGPT、工作记忆时使用。覆盖短期/长期/情景记忆分层、token 裁剪、持久化。不负责多 Agent 间共享状态（属 17-07）或 RAG 知识库（属 17-14）。
license: MIT
metadata:
  domain: 17-ai-multimodal
  category: agent-memory
  skill_id: "17-06"
  version: "2.0"
  author: kealin
---

# AI Agent 记忆与状态管理

目标是让 Agent 跨多轮/多会话保持连贯记忆，而不是把所有历史塞进上下文。核心是分层管理：不同生命周期的数据用不同存储策略，按需检索而非全量入上下文。（三层记忆架构、core_memory 模板、裁剪策略见 `assets/agent-memory-architecture-template.md`）

## 核心约束

1. **分层管理**：短期记忆放上下文窗口，长期记忆走向量库/摘要，情景记忆存成功失败案例做 few-shot。
2. **按需检索**：不把全部记忆塞入 prompt，按当前任务语义检索相关片段，控制 token 开销。
3. **主动遗忘**：定期清理过时低价值记忆，避免记忆膨胀拖慢检索、推高成本。
4. **记忆可验证**：重要记忆多源验证，错误信息一旦存储会持续污染 Agent 行为。
5. **用户可控**：用户能查看、修改、删除 Agent 关于自己的记忆，满足隐私合规。

## 执行步骤

### 1. 三层记忆架构

- **短期记忆（Working）**：当前对话历史、活跃任务状态，生命周期=单次会话，容量=context window。
- **长期记忆（Long-term）**：向量库做语义检索、摘要压缩历史、用户画像学偏好。
- **情景记忆（Episodic）**：具体交互片段、成功/失败案例、决策上下文，做 few-shot 示例和错误避免。

### 2. 对话历史 token 裁剪

`python
import tiktoken

class ConversationManager:
    def __init__(self, model, max_tokens=128000, reserve=4000):
        self.enc = tiktoken.encoding_for_model(model)
        self.max_tokens = max_tokens
        self.reserve = reserve

    def trim(self, messages, keep_system=True):
        available = self.max_tokens - self.reserve
        sys = [m for m in messages if m["role"] == "system"] if keep_system else []
        others = [m for m in messages if m["role"] != "system"]
        used = sum(len(self.enc.encode(m["content"])) + 4 for m in sys)
        kept = []
        for m in reversed(others):
            cost = len(self.enc.encode(m["content"])) + 4
            if used + cost > available: break
            kept.insert(0, m); used += cost
        return sys + kept
`

### 3. 历史摘要压缩

超出窗口的旧对话用 LLM 生成滚动摘要（每 N 轮摘要一次），摘要 + 近期原文一起送模型，兼顾连贯与 token 预算。

### 4. 向量记忆检索（MemGPT 式）

核心记忆（persona、user_profile）常驻上下文；归档记忆（archival）存向量库，Agent 通过 archival_memory_search 按需召回。让模型用函数调用决定何时检索、检索什么。

### 5. 持久化与会话恢复

checkpoint 存 core_memory、working_memory、conversation_summary，带时间戳保留历史版本。崩溃重启后 load_state 恢复到最近检查点。

## 高频踩坑点

| 问题 | 原因 | 解决方案 |
|------|------|----------|
| 上下文超限报错 | 历史无脑全塞 | trim 裁剪加滚动摘要，预留输出 token |
| Agent 忘记关键信息 | 全量摘要丢失细节 | 关键事实写 core_memory 常驻，细节走向量检索 |
| 向量检索漏召回 | 纯语义检索漏关键词 | 混合检索（向量加关键词 BM25），关键属性做元数据过滤 |
| 记忆互相矛盾 | 多次更新未冲突解决 | 写入前比对旧记忆，冲突时取最新并标注来源 |
| 记忆污染持续犯错 | 错误信息被存储 | 重要记忆多源验证，提供记忆编辑入口 |
| 存储成本上涨 | 记忆只增不减 | 定期清理低价值/过时记忆，设保留上限 |

## 输出格式

> 完整可复用模板见 `assets/agent-memory-architecture-template.md`，复制后按项目场景填充。

`json
{
  "memory_state": {
    "core_memory": {"persona": "金融分析师助手", "user_profile": "偏好价值投资，关注科技板块", "current_goal": "分析特斯拉Q4财报"},
    "working_memory": {"current_step": 3, "variables": {"stock_code": "TSLA"}, "decisions_count": 5},
    "archival_memory_size": 150,
    "conversation_length": 45
  },
  "memory_operations": {"recalled_memories": 3, "stored_memories": 2, "summarized_messages": 20},
  "token_usage": {"context_tokens": 8500, "memory_overhead_tokens": 1200, "available_for_output": 3000}
}
`

## 验收清单

- [ ] 短期/长期/情景三层记忆边界清晰
- [ ] 对话历史有 token 裁剪加摘要压缩
- [ ] 长期记忆按需检索而非全量入上下文
- [ ] 有记忆持久化和会话恢复机制
- [ ] 提供用户查看/修改/删除记忆的入口