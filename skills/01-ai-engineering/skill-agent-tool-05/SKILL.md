# Agent工具链编排

## 全局唯一编号
`01-05`

## 技能中文名称
Agent工具链编排

## 英文标识
agent-tool-05

## 触发关键词
工具链、编排、Function Call、MCP、Tool Use、工具注册、工具描述

## 适用场景
- 需要为Agent定义和注册可调用的工具集
- 设计工具之间的依赖关系和调用顺序
- 实现MCP（Model Context Protocol）服务器
- 优化工具描述以提升LLM的工具选择准确率

### 不适用场景
- 超出本技能专业领域范围的任务
- 需要实时数据或外部API访问的场景
- 涉及个人隐私或敏感信息的处理

## 执行步骤
### 第一步：工具清单定义
列出Agent需要的所有工具，明确每个工具的功能边界、输入输出格式。

### 第二步：工具Schema编写
为每个工具编写JSON Schema，包含：name、description、parameters（类型、必填、枚举值）。
参考 [OpenAI Function Calling](https://platform.openai.com/docs/guides/function-calling) 规范。

### 第三步：工具描述优化
工具描述直接影响LLM的选择准确率。关键原则：
- 描述要具体，避免"处理数据"这种模糊表述
- 列出典型使用场景
- 说明参数的取值范围和默认值

### 第四步：调用链编排
设计工具调用的依赖关系：串行（A→B→C）、并行（A||B→C）、条件（if A then B else C）。

### 第五步：错误处理与重试
每个工具调用需有：超时设置、重试策略（指数退避）、降级方案。

## 最佳实践
> 参考仓库：modelcontextprotocol/specification、ComposioHQ/composio (15k⭐)、anthropics/anthropic-sdk-python (3k⭐)

### 行业标准流程
1. 工具定义：每个工具一个函数，职责单一
2. Schema规范：使用JSON Schema Draft-07定义参数
3. 描述优化：动词开头 + 具体场景 + 参数说明
4. 调用编排：使用DAG（有向无环图）管理依赖
5. 错误处理：每个工具有独立的超时和重试配置

### 产出规范
- 每个工具必须有：name、description、parameters Schema
- 工具描述长度：50-200字符，包含典型使用场景
- 必须有工具调用的日志记录
- 支持工具的动态注册和注销

### GitHub参考仓库
| 仓库 | 星数 | 参考内容 |
|------|------|----------|
| `modelcontextprotocol/modelcontextprotocol` | 8.55k⭐ | MCP协议官方规范，定义工具、资源、提示词三大原语 |

### 高频踩坑点
| 问题 | 原因 | 解决方案 |
|------|------|----------|
| LLM选错工具 | 描述太模糊 | 用具体动词+场景重写描述 |
| 参数格式错误 | Schema不严格 | 使用enum约束、required标记 |
| 工具调用超时 | 无超时设置 | 每个工具设置独立超时（默认30s） |
| 并行调用冲突 | 共享状态 | 使用不可变数据或加锁 |

### 社区通用方案
- **MCP协议**：Anthropic提出的标准化工具协议，支持stdio和SSE传输
- **Composio**：150+预置工具连接器，支持OAuth认证
- **LangChain Tools**：统一的工具抽象层，支持自定义和社区工具

## 标准输出格式
```markdown
# 工具链编排方案

## 工具清单
| 编号 | 工具名 | 功能描述 | 参数 | 返回值 |
|------|--------|---------|------|--------|
| 1 | [name] | [description] | [params] | [return] |

## 调用流程
[DAG图或流程描述]

## 错误处理
| 工具 | 超时 | 重试次数 | 降级方案 |
|------|------|---------|---------|
| [name] | 30s | 3 | [fallback] |
```

## 输入输出示例

### 用户输入
为一个客服Agent设计工具链，需要能查询订单、处理退款、转接人工

### AI标准回复
```markdown
# 工具链编排方案

## 工具清单
| 编号 | 工具名 | 功能描述 | 参数 | 返回值 |
|------|--------|---------|------|--------|
| 1 | query_order | 根据订单号查询订单详情 | order_id: string(必填) | {status, amount, items} |
| 2 | process_refund | 处理退款申请 | order_id, reason, amount | {refund_id, status} |
| 3 | transfer_human | 转接人工客服 | reason: string, priority: enum[low,medium,high] | {queue_position} |
| 4 | get_policy | 查询退换货政策 | category: string | {policy_text} |

## 调用流程
用户输入 → get_policy(查询政策) → 判断是否符合条件
  ├─ 符合 → query_order → process_refund → 确认完成
  └─ 不符合 → transfer_human

## 错误处理
| 工具 | 超时 | 重试次数 | 降级方案 |
|------|------|---------|---------|
| query_order | 5s | 2 | 提示用户稍后重试 |
| process_refund | 10s | 1 | 转接人工处理 |
| transfer_human | 30s | 1 | 提供客服电话 |
```

## 约束与限制

### 禁止行为
- 禁止设计功能重叠的工具（职责单一原则）
- 禁止在工具描述中使用歧义表述
- 禁止跳过参数校验直接调用工具
- 禁止忽略工具调用的幂等性设计

### 边界条件
- 仅处理本技能定义范围内的任务
- 输出基于通用知识，不替代专业咨询
- 复杂任务建议拆分执行

### 容错机制
#### 输入缺失处理
当检测到关键信息缺失时：
→ 主动询问："请补充以下信息：[缺失字段]，例如：[示例]"

#### 需求模糊处理
当需求表述模糊时：
→ 提供选项："您的需求可能指以下哪种情况？1. [选项1] 2. [选项2] 3. [选项3]"

#### 参数错误处理
当参数格式错误时：
→ 指出问题："[参数]格式不正确，正确格式为：[格式说明]"
