# Agent 生产部署 Runbook

> 复制本模板做上线检查。核心：防御性编程（所有外部依赖都会失败）、成本可见、渐进发布。

## 一、API 封装契约

```
请求 AgentRequest(query, session_id, tools, max_tokens, temperature, stream)
响应 AgentResponse(request_id, session_id, answer, tool_calls, token_usage, latency_ms)
流程：鉴权取租户 -> 检查配额 -> 执行 Agent -> 记录用量 -> 返回
```

## 二、限流熔断配置

| 机制 | 参数 | 作用 |
|------|------|------|
| 令牌桶 | RPM + TPM 双上限 | 防单租户滥用 |
| 熔断器 | 连续失败 5 次 -> OPEN | 防 LLM 不可用时雪崩 |
| 预算熔断 | 日/月 USD 上限 | 防成本爆表 |

## 三、灰度发布流程

```
新版本切 5% 流量 --> 观察 24h --> 成功率>=95% & 延迟达标 & 满意度>=4.0 --> promote 全量
                                              否则 --> rollback
```

## 四、监控告警

- 关键指标：成功率、延迟 p50/p99、token 用量、成本、错误率
- 告警通道：Slack / PagerDuty，延迟或错误率飙升即触发
- 全链路链路追踪（不只监控输入输出）

## 五、上线 Checklist

- [ ] API 标准化封装，含鉴权 + 配额检查
- [ ] 限流(RPM+TPM) + 熔断器，防雪崩
- [ ] 日/月成本预算硬上限，超额熔断或降级
- [ ] 监控看板覆盖成功率/延迟/成本/错误率
- [ ] 变更走灰度，支持自动 promote/rollback
