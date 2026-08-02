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

目标是用节点化思维把复杂业务逻辑拆成可调试、可复用、可观测的工作流，而不是堆一个巨型流程图。

## 核心约束

1. **节点职责单一。** 每个节点应在 30 秒内能被理解其功能，复杂逻辑拆成多个节点或 Code 节点。
2. **数据流先行。** 先画数据流图（输入→转换→输出），再选节点实现，避免边搭边改。
3. **生产工作流必须有错误处理。** 每条生产路径都要有 Error Trigger / 错误分支 + 重试 + 告警。
4. **大数据用 Split In Batches。** 单节点数组建议不超过 10000 条，超出必须分批。
5. **锁定 typeVersion。** 节点版本升级会改数据结构，生产环境必须锁定版本。

## 执行步骤

### 1. 数据流设计
画出 触发 → 数据获取 → 条件路由 → 转换/AI处理 → 输出（写库/通知/返回HTTP） 主干。触发方式：Webhook（事件）、Cron/Schedule（定时）、Manual（手动）。

### 2. Webhook 触发器配置
Webhook 是最常用触发器，配置见 examples/n8n-webhook-node.json。关键参数：httpMethod、path、uthentication（headerAuth/none）、
esponseMode（lastNode/immediately/onReceived）。长任务先返回 202 再异步处理，避免 30 秒超时。

### 3. 表达式语法
n8n 用 JavaScript 表达式在节点间传数据：
- {{ .field }} — 当前节点输出
- {{ ["Webhook"].json.body.data }} — 指定节点输出
- {{ .toISO() }} — 当前时间；{{ DateTime.fromISO(.ts).toFormat("yyyy-MM-dd HH:mm") }}
- 数组：{{ .items.filter(i => i.status === "active") }}、{{ .items.reduce((s,i) => s+i.amount, 0) }}
- 复杂表达式移到 Code 节点（默认 128MB 内存）以保性能。

### 4. AI 节点集成
用 @n8n/n8n-nodes-langchain.openAi 节点调用 LLM。关键：
esponseFormat: {type: "json_object"} 强制 JSON 输出；	emperature: 0.3 保证稳定；messages 用表达式注入上游数据。分类用小模型（gpt-4o-mini），生成用大模型。

### 5. 错误处理与子工作流
- Error Trigger 节点捕获失败，发 Slack/邮件告警。
- HTTP 节点开启 handleErrors + maxRetries: 3。
- 通用逻辑封装为子工作流（Execute Workflow 节点调用），参数化复用。

## 高频踩坑点

| 问题 | 原因 | 解决方案 |
|------|------|----------|
| Webhook 30 秒超时 | 同步等待长任务 | 先返回 202，用 Wait 节点异步处理 |
| 表达式取不到值 | 节点名含特殊字符或层级错误 | 用 $node["节点名"] 精确引用，打印 $json 调试 |
| 大数组内存溢出 | 单次处理上万条 | 用 Split In Batches 分批，每批 ≤1000 |
| AI 输出格式不稳定 | 未强制 responseFormat | 设 
esponseFormat: json_object + temperature 低 |
| 节点升级后数据结构变 | typeVersion 未锁定 | 生产环境锁定 typeVersion，升级前在测试环境验证 |
| 凭证泄露 | 自托管未加密 | 启用 n8n 凭证加密（环境变量 N8N_ENCRYPTION_KEY） |
| 循环内逐条调 API | 性能差、触发限流 | 用批量接口或 Code 节点合并请求 |

## 限制速查
- 单工作流默认执行上限 30 秒（可调至 300 秒），超长用 Wait 节点分段。
- n8n Cloud 免费版每月 250 次执行。
- Code 节点默认 128MB 内存。
- Webhook 响应默认 30 秒超时。

## 输出格式
交付可导入的 n8n 工作流 JSON（含 nodes/connections/credentials 引用）+ 配置说明。Webhook 节点配置样例见 examples/n8n-webhook-node.json，AI 分类节点配置见 examples/n8n-ai-classify-node.json。

## 验收清单
- [ ] 数据流图清晰，每节点职责单一
- [ ] 生产路径有错误处理（Error Trigger + 告警）
- [ ] 大数据集用 Split In Batches 分批
- [ ] typeVersion 已锁定
- [ ] AI 节点强制 responseFormat + 低 temperature
- [ ] 凭证已加密管理
