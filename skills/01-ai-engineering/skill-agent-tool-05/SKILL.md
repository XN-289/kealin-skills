---
name: agent-tool-orchestration
description: 为 AI Agent 设计与实现工具（Tools）：工具定义、参数 Schema、选择准确率、错误处理。当用户要做 Agent 工具调用、写 Function Calling、定义工具描述、提升工具选择准确率，或提到 Function Calling / Tool Use / 工具协议 / MCP 工具时使用。覆盖工具描述写法、JSON Schema 参数约束、工具失败处理。配合 agent-architecture-design。不用于 Agent 整体架构（见 agent-architecture-design）或 MCP 服务器开发（见 mcp-server-development）。
license: MIT
metadata:
  domain: 01-ai-engineering
  skill_id: "01-05"
  version: "2.0"
  author: kealin
---

# Agent 工具编排与实现

目标是为 Agent 设计一组「描述清晰、参数严谨、失败可恢复」的工具，让 Agent 选得对、调得准、崩不了。

## 核心约束

1. **一个工具只干一件事。** 工具职责重叠是选错的根因；从任务反推原子能力，每个能力独立成工具，描述里写清各自边界与「不该用时」。
2. **描述决定选择准确率。** Agent 选工具靠读 description，描述必须含「做什么 + 何时用 + 不何时用 + 边界」，缺一不可。
3. **参数用严格 JSON Schema。** 不要靠自然语言解释参数；用 Schema 约束类型、范围、必填、枚举，配合 few-shot 示例防参数幻觉。
4. **工具失败要返回结构化错误。** 工具内部捕获异常，返回 `{ok: false, error: ...}` 让 Agent 能自我修正，而不是抛裸异常让整个 Agent 崩掉。
5. **工具数量有上限。** 单次暴露给模型的工具通常 < 20，太多模型选不过来，需分层或按场景检索工具。

## 执行步骤

### 1. 梳理工具清单
从任务目标反推需要哪些原子能力，每个能力一个工具。合并职责重叠的，拆分职责过杂的。

### 2. 编写工具定义
每个工具：
- `name`：动词_名词，语义化（如 `search_web` 而非 `tool1`）。
- `description`：做什么 + 何时用 + 不何时用 + 边界（这是模型选工具的唯一依据）。
- `parameters`：严格 JSON Schema（类型、范围、必填、枚举）。
- `returns`：返回结构说明。

### 3. 选择集成方式
- Function Calling：模型原生支持，最直接。
- MCP：标准化协议，跨模型/平台复用，适合多 Agent 共享工具（见 mcp-server-development）。

### 4. 测试工具选择准确率
准备一批「该用哪个工具」的测试 query，测 Agent 是否选对工具、填对参数。重点测易混淆工具的边界 case。

### 5. 迭代优化描述
针对选错/填错的 case 改进 description 和 schema；必要时加 few-shot 示例（在 description 里给正确调用范例）。记录误选模式持续优化。

## 高频踩坑点

| 问题 | 原因 | 解决方案 |
|------|------|----------|
| Agent 选错工具 | 多个工具描述重叠 | description 写清各自边界与「不该用时」 |
| 参数幻觉（瞎填值） | schema 不严或没示例 | 加 JSON Schema 约束 + description 内 few-shot |
| 工具失败导致崩溃 | 抛未捕获异常 | 工具内部捕获并返回 `{ok:false,error}` 结构化错误 |
| 工具太多选不过来 | 超过模型管理能力 | 分层/按场景检索，单次暴露 < 20 |
| 参数类型错（字符串传数字） | schema 没约束类型 | schema 明确 type + enum + range |
| 不该调用时乱调用 | description 没写「不何时用」 | 补充反向边界：「不需要 X 时不要用本工具」 |

## 输出格式

```json
{
  "name": "search_web",
  "description": "搜索互联网获取实时信息。当需要最新资讯、事实核查、或知识库外信息时使用。不需要实时信息、或知识库内已有答案时不要用本工具。",
  "parameters": {
    "type": "object",
    "properties": {
      "query": {"type": "string", "description": "搜索关键词", "minLength": 2},
      "max_results": {"type": "integer", "default": 5, "minimum": 1, "maximum": 20}
    },
    "required": ["query"]
  },
  "returns": {"items": [{"title": "string", "url": "string", "snippet": "string"}]},
  "on_error": "返回 {ok:false, error:'<原因>'}，不抛异常"
}
```

## 验收清单

- [ ] 每个工具 description 含「做什么 + 何时用 + 不何时用 + 边界」
- [ ] 参数有严格 JSON Schema（type/range/required/enum）
- [ ] 工具失败返回结构化可恢复错误，不抛裸异常
- [ ] 用测试 query 验证过工具选择准确率（含易混淆边界）
- [ ] 单次暴露工具数合理（< 20 或已分层）