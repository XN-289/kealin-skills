---
name: ai-agent-production-deployment
description: AI Agent 的产品化与生产部署。当用户需要把 Agent 封装为 API 服务、设计限流熔断、做成本预算控制、构建监控告警看板、灰度发布、多租户管理计费，或提到 Agent API封装、限流策略、成本控制、监控看板、Agent上线、灰度发布时使用。覆盖 API 封装、令牌桶限流、熔断、预算熔断、灰度。不负责 Agent 评测（属 17-10）或安全权限（属 17-08）。
license: MIT
metadata:
  domain: 17-ai-multimodal
  category: production-deployment
  skill_id: "17-11"
  version: "2.0"
  author: kealin
---

# AI Agent 产品化部署

目标是把 Agent 安全稳定地跑在生产环境。核心：防御性编程（所有外部依赖都可能失败，需降级）、成本可见（每次调用可追踪）、渐进发布（任何变更走灰度，避免全量故障）。

## 核心约束

1. **API First**：Agent 能力通过标准化 API 暴露，支持多客户端接入。（API 契约、限流熔断、灰度发布流程见 `assets/production-deployment-runbook.md`）
2. **防御性编程**：LLM API、工具服务都可能失败，每层都要降级和重试。
3. **成本可见可熔断**：每次调用成本可追踪，设日/月预算上限，超额自动熔断。
4. **渐进发布**：新版本先灰度小流量（5%）观察，达标再全量，异常即回滚。
5. **可观测性**：生产 Agent 必须有日志、指标、链路追踪，黑盒不可接受。

## 执行步骤

### 1. API 服务封装（FastAPI）

定义 AgentRequest（query/session_id/tools/max_tokens/temperature/stream）和 AgentResponse（request_id/session_id/answer/tool_calls/token_usage/latency_ms）。接口内：鉴权取租户 -> 检查配额 -> 执行 Agent -> 记录用量 -> 返回。异常统一 500 包装。

### 2. 限流与熔断

- 令牌桶限流：按租户设 RPM（每分钟请求数）和 TPM（每分钟 token 数）双上限，超限抛 RateLimitExceeded。
- 熔断器：连续失败达阈值（如 5 次）转 OPEN，拒请求；超恢复时间进 HALF_OPEN 试探，成功转 CLOSED。防止上游 LLM 不可用时雪崩。

### 3. 成本预算控制

按租户/服务设日限额（如 \/天）和月限额（\/月）。每次调用后扣减预算，余额不足拒请求并告警。预算用尽自动降级到便宜模型或拒绝服务。

### 4. 监控与告警

关键指标：成功率、延迟（p50/p99）、token 用量、成本、错误率。Prometheus 采集 + Grafana 看板。告警通道 Slack/PagerDuty，延迟超阈值或错误率飙升即触发。

### 5. 灰度发布

新版本先切 5% 流量，观察 24 小时。评估指标：成功率大于 95%、平均延迟达标、满意度大于 4.0。通过则 promote_to_stable 全量，否则 rollback。支持流量规则动态调整。

## 高频踩坑点

| 问题 | 原因 | 解决方案 |
|------|------|----------|
| 上游 LLM 限流导致雪崩 | 无熔断无排队 | 熔断器加请求排队加指数退避重试 |
| 成本月底爆表 | 无预算管理 | 日/月预算硬上限，超额熔断或降级 |
| 新版本全量故障 | 直接全量发布 | 灰度 5% 观察 24h，达标再全量 |
| 冷启动延迟高 | 首次加载上下文慢 | 预热会话池，缓存常见上下文 |
| LLM 黑盒难定位 | 只监控输入输出 | 全链路链路追踪加轨迹日志 |
| 多区域合规问题 | 跨境数据传输 | 按合规要求分区部署（GDPR 等） |

## 输出格式

> 完整可复用模板见 `assets/production-deployment-runbook.md`，复制后按项目场景填充。

`json
{
  "deployment_config": {
    "service_name": "customer-service-agent",
    "version": "v2.1.0",
    "environment": "production",
    "replicas": 3,
    "api_endpoint": "https://api.example.com/v1/agent"
  },
  "rate_limit": {"requests_per_minute": 60, "tokens_per_minute": 100000, "concurrent_requests": 10},
  "budget": {"daily_limit_usd": 50, "monthly_limit_usd": 1000, "current_usage_usd": 12.5, "remaining_usd": 37.5},
  "monitoring": {"dashboard_url": "https://grafana.example.com/d/agent", "alert_channels": ["slack", "pagerduty"], "health_check_interval_seconds": 30},
  "canary": {"enabled": true, "traffic_percentage": 0.05, "evaluation_period_hours": 24, "auto_promote": true}
}
`

## 验收清单

- [ ] Agent 能力已封装为标准化 API，含鉴权和配额检查
- [ ] 有限流（RPM+TPM）和熔断器，防雪崩
- [ ] 日/月成本预算硬上限，超额熔断或降级
- [ ] 监控看板覆盖成功率/延迟/成本/错误率，有告警
- [ ] 变更走灰度发布，支持自动 promote 和 rollback