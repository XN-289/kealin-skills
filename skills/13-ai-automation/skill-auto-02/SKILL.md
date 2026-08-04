---
name: n8n-workflow-design
description: 使用 n8n 设计与实现自动化工作流。当用户要搭建 n8n 工作流、配置 Webhook 触发器、编写节点表达式、集成 AI/LLM 节点、做错误处理与子工作流、或提到 n8n/节点/表达式/Webhook/Code 节点时使用。覆盖节点参数配置、表达式语法、AI 节点集成、凭证管理、批量处理。不用于平台选型（用 ai-automation-platform-selection）或 Dify/Make 等其他平台。
license: MIT
metadata:
  domain: 13-ai-automation
  category: workflow-design
  skill_id: "13-02"
  version: "2.0"
  author: kealin
---

# n8n 工作流设计实战

目标是用节点化思维把复杂业务逻辑拆成可调试、可复用、可观测的工作流，而不是堆一个难以维护的巨型流程图。

## 核心约束

1. **节点职责单一。** 每个节点应在 30 秒内能被理解其功能，复杂逻辑拆成多个节点或 Code 节点。
2. **数据流先行。** 先画数据流图（输入→转换→输出），再选节点实现，避免边搭边改。
3. **生产工作流必须有错误处理。** 每条生产路径都要有 Error Trigger / 错误分支 + 重试 + 告警。
4. **大数据用 Split In Batches。** 单节点数组建议不超过 10000 条，超出必须分批。
5. **锁定 typeVersion。** 节点版本升级会改数据结构，生产环境必须锁定版本。

## 执行步骤

### 1. 数据流设计
画出 触发 → 数据获取 → 条件路由 → 转换/AI处理 → 输出（写库/通知/返回HTTP）主干。触发方式：Webhook（事件）、Cron/Schedule（定时）、Manual（手动）。先在纸上/白板确认主干，再动手搭节点。

### 2. Webhook 触发器配置
Webhook 是最常用触发器，关键参数：httpMethod、path、authentication（headerAuth/none）、responseMode（lastNode/immediately/onReceived）。长任务先返回 202 再用 Wait 节点异步处理，避免 30 秒超时。完整配置见 `examples/n8n-webhook-node.json`，通用模板见 `assets/n8n-node-config-templates.json`。

### 3. 表达式语法
n8n 用 JavaScript 表达式在节点间传数据：
- `{{ $json.field }}` — 当前节点输出
- `{{ $node["Webhook"].json.body.data }}` — 指定节点输出
- `{{ $now.toISO() }}` — 当前时间
- 数组：`{{ $json.items.filter(i => i.status === "active") }}`
- 复杂表达式（reduce/filter/多级嵌套）移到 Code 节点（默认 128MB 内存）以保性能。

### 4. AI 节点集成
用 `@n8n/n8n-nodes-langchain.openAi` 节点调用 LLM。关键：responseFormat `{type:"json_object"}` 强制 JSON；temperature 0.1-0.3 保证稳定；messages 用表达式注入上游数据。**分类/路由一律用小模型（gpt-4o-mini）省成本，生成/推理用大模型。** 配置见 `examples/n8n-ai-classify-node.json`。

### 5. 错误处理与子工作流
- Error Trigger 节点捕获失败，发 Slack/邮件告警（模板见 `assets/n8n-node-config-templates.json`）。
- HTTP 节点开启 handleErrors + maxRetries: 3。
- 通用逻辑封装为子工作流（Execute Workflow 节点调用），参数化复用。
- 大数组用 Split In Batches 分批（batchSize ≤1000），每批处理完检查点续传。

## 高频踩坑点

| 问题 | 原因 | 解决方案 |
|------|------|----------|
| Webhook 30 秒超时 | 同步等待长任务 | 先返回 202，用 Wait 节点异步处理 |
| 表达式取不到值 | 节点名含特殊字符或层级错 | 用 $node["节点名"] 精确引用，打印 $json 调试 |
| 大数组内存溢出 | 单次处理上万条 | 用 Split In Batches 分批，每批 ≤1000 |
| AI 输出格式不稳定 | 未强制 responseFormat | 设 responseFormat: json_object + 低 temperature |
| 节点升级后数据结构变 | typeVersion 未锁定 | 生产锁定 typeVersion，升级前在测试环境验证 |
| 凭证泄露 | 自托管未加密 | 启用凭证加密（N8N_ENCRYPTION_KEY） |
| 循环内逐条调 API | 性能差、触发限流 | 用批量接口或 Code 节点合并请求 |

## 限制速查
- 单工作流默认执行上限 30 秒（可调至 300 秒），超长用 Wait 节点分段。
- n8n Cloud 免费版每月 250 次执行。
- Code 节点默认 128MB 内存；Webhook 响应默认 30 秒超时。

## 输出格式
交付可导入的 n8n 工作流 JSON（含 nodes/connections/credentials 引用）+ 配置说明。通用节点模板见 `assets/n8n-node-config-templates.json`，Webhook 样例见 `examples/n8n-webhook-node.json`，AI 分类样例见 `examples/n8n-ai-classify-node.json`。

## 验收清单
- [ ] 数据流图清晰，每节点职责单一
- [ ] 生产路径有错误处理（Error Trigger + 告警 + 重试）
- [ ] 大数据集用 Split In Batches 分批
- [ ] typeVersion 已锁定
- [ ] AI 节点强制 responseFormat + 低 temperature，分类用 mini
- [ ] 凭证已加密管理（N8N_ENCRYPTION_KEY）
