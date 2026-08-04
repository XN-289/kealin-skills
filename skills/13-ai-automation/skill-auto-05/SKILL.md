---
name: make-integromat-advanced
description: 使用 Make（原 Integromat）构建复杂自动化场景。当用户要用 Make 做批量数据处理、配置 Iterator/Aggregator/Router、设计错误处理与重试、优化操作数成本、或提到 Make/Integromat/场景/Iterator/Aggregator/操作数时使用。覆盖数据流编排、条件路由、幂等设计、操作数经济。不用于 n8n（用 n8n-workflow-design）或平台选型（用 ai-automation-platform-selection）。
license: MIT
metadata:
  domain: 13-ai-automation
  category: workflow-advanced
  skill_id: "13-05"
  version: "2.0"
  author: kealin
---

# Make/Integromat 高级场景

目标是在 Make 按「操作数」计费的模型下，设计数据流清晰、健壮、低成本的场景。Make 的每个模块执行都计操作数，这是与 n8n 最大的差异，也是场景设计的首要约束。

## 核心约束

1. **操作数经济优先。** 始终追问：能否减少模块数？能否尽早过滤？能否批量处理？能否用 Webhook 替代轮询？轮询每次都消耗操作数，是最大的隐形烧钱点。
2. **数据流清晰化。** 每个场景有明确数据流：输入源→转换→输出。用 Router 做条件分支而非嵌套 Filter。
3. **幂等性设计。** 用 Data Store 记录已处理 ID，创建前先检查，确保安全重试不产生重复副作用。
4. **防御性编程。** 始终考虑超时/限流/格式错误，配置重试策略和失败通知。
5. **模块化复用。** 复杂逻辑拆成子场景，通过 Webhook 调用，子场景可被多主场景复用。

## 执行步骤

### 1. 批量处理：Iterator + Aggregator 模式
典型管道：[触发] → [Iterator 拆分] → [处理] → [Aggregator 聚合] → [输出]。配置见 `examples/make-iterator-aggregator.json`。Iterator 超 1000 个 Bundle 可能触发超时，需分页处理。Aggregator 聚合后批量输出能显著省操作数。

### 2. 条件路由：Router + Filter
用 Router 按优先级路由到不同分支，每个分支配 Filter 条件。配置见 `examples/make-router-config.json`。**最后一个路由必须设为 fallback（无条件）兜底**，否则漏处理的数据会静默丢失。Router 比嵌套 Filter 更可视化、更易维护。

### 3. 错误处理与重试
- HTTP 模块开启 handleErrors: true + maxRetries: 3。
- 用 Break 指令处理限流（429）：指定重试间隔（如 60 秒）和最大次数（如 5 次）。
- 关键节点配 Error Handler 路由到通知模块（Slack/邮件）。

### 4. 幂等性保障
用 Data Store 存已处理记录 ID（单条最大 10KB），处理前先查询是否存在。避免重试产生重复数据。**Data Store 只存状态键，大数据必须入数据库**，否则撑爆 10KB 上限。

### 5. 操作数优化
- 尽早用 Filter 过滤，减少后续模块执行（过滤掉的 bundle 不计后续操作数）。
- 用 Webhook 触发替代轮询。
- 批量 API 替代循环内逐条调用。

## 高频踩坑点

| 问题 | 原因 | 解决方案 |
|------|------|----------|
| 操作数超限费用暴涨 | 模块过多/轮询/未过滤 | 尽早 Filter、Webhook 替代轮询、批量处理 |
| Iterator 超 1000 Bundle 超时 | 大数据未分页 | 分页处理，每批 ≤1000 |
| 重试导致重复数据 | 未做幂等 | Data Store 记录已处理 ID，先查后处理 |
| Data Store 超 10KB | 存大量数据 | Data Store 只存状态，大数据入数据库 |
| 场景间数据传递困难 | 无直接传参机制 | 用 Webhook 或 Data Store 中转 |
| 版本变更后场景失效 | 未重新激活 | 生产环境变更后重新激活场景 |

## 限制速查
- 免费版每月 1000 次操作数；单场景执行 30-300 秒。
- Data Store 单条最大 10KB；内置 Python/JS 环境不支持 pip/npm。

## 输出格式
交付：场景蓝图（含模块定义/路由/Filter/错误处理）、操作数估算、Data Store schema。蓝图模板见 `assets/make-scenario-blueprint.yaml`，Iterator/Router 样例见 `examples/make-iterator-aggregator.json`、`examples/make-router-config.json`。

## 验收清单
- [ ] 数据流一句话讲清（输入→转换→输出）
- [ ] 操作数已优化（尽早过滤、Webhook 替代轮询）
- [ ] 关键路径有错误处理 + 重试 + 通知
- [ ] 幂等性保障（Data Store 先查后写）
- [ ] Router 最后分支为 fallback 兜底
