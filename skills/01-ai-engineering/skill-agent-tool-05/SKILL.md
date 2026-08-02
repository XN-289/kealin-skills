---
name: agent-tool-orchestration
description: 为 AI Agent 设计和管理工具集：Function Calling、MCP、工具注册、工具描述。当用户要给 Agent 加工具、写工具描述、做 Function Call、集成 MCP，或提到工具链 / 工具注册 / 工具描述时使用。配合 agent-architecture-design 使用。不用于 Agent 整体架构设计。
license: MIT
metadata:
  domain: 01-ai-engineering
  skill_id: "01-05"
  version: "2.0"
  author: kealin
---

# Agent 工具链编排

目标是给 Agent 一组"它能选对、用对"的工具。工具设计的好坏直接决定 Agent 成败——工具描述不清，Agent 必然用错。

## 核心约束

1. **工具描述是第一生产力。** Agent 靠 description 决定何时用哪个工具，描述模糊或重叠 → 选错。每个工具描述要说清：做什么、何时用、何时不该用。
2. **参数 schema 要严。** 用 JSON Schema 明确每个参数的类型、是否必填、取值范围；模糊的参数导致幻觉填值。
3. **工具命名顾名思义。** `search_web` 好，`tool1` 灾难。
4. **错误信息要可恢复。** 工具失败时返回结构化错误（什么错了、怎么改），让 Agent 能自我修正，而不是抛异常崩掉。

## 执行步骤

### 1. 梳理工具清单
从任务目标反推需要哪些原子能力，每个能力一个工具，避免一个工具干多件事。

### 2. 编写工具定义
每个工具：name（动词_名词）、description（做什么+何时用+边界）、parameters（JSON Schema）、returns（结构）。

### 3. 选择集成方式
- Function Calling：模型原生支持，最直接。
- MCP：标准化协议，跨模型/平台复用，适合多 Agent 共享工具。

### 4. 测试工具选择准确率
准备一批"该用哪个工具"的测试 query，测 Agent 是否选对工具、填对参数。

### 5. 迭代优化描述
针对选错/填错的 case 改进 description 和 schema，必要时加 few-shot 示例。

## 高频踩坑点

| 问题 | 原因 | 解决方案 |
|------|------|----------|
| Agent 选错工具 | 多个工具描述重叠 | 在 description 写清各自边界与"不该用时" |
| 参数幻觉 | schema 不严或没示例 | 加 JSON Schema 约束 + few-shot 示例 |
| 工具失败导致崩溃 | 抛未捕获异常 | 工具内部捕获并返回结构化错误 |
| 工具太多选不过来 | 超过模型管理能力 | 分层/按场景检索工具，单次暴露 < 20 |

## 输出格式

```json
{
  "name": "search_web",
  "description": "搜索互联网获取实时信息。当需要最新资讯、事实核查、或知识库外信息时使用。不需要联网时不要用。",
  "parameters": {
    "type": "object",
    "properties": {
      "query": {"type": "string", "description": "搜索关键词", "minLength": 2},
      "max_results": {"type": "integer", "default": 5, "maximum": 20}
    },
    "required": ["query"]
  },
  "returns": {"items": [{"title":"string","url":"string","snippet":"string"}]}
}
```

## 验收清单

- [ ] 每个工具 description 含"做什么+何时用+边界"
- [ ] 参数有严格 JSON Schema
- [ ] 工具失败返回结构化可恢复错误
- [ ] 用测试 query 验证过工具选择准确率
