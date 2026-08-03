---
name: llm-application-architecture
description: 设计 LLM 应用整体架构：服务化、扩展性、成本、可靠性、可观测。当用户要设计 LLM 应用架构、做系统设计、考虑扩展性/成本/可靠性，或提到 LLM 应用 / 架构设计 / 系统设计 / 上线架构时使用。覆盖缓存、模型路由、限流熔断、全链路日志、模型层抽象。不用于单 Prompt 设计（见 prompt-engineering-foundation）或 Agent 架构（见 agent-architecture-design）。
license: MIT
metadata:
  domain: 01-ai-engineering
  skill_id: "01-18"
  version: "2.0"
  author: kealin
---

# LLM 应用架构设计

目标是设计一个生产可用、可扩展、成本可控的 LLM 应用架构。

## 核心约束

1. **成本意识贯穿设计。** LLM 调用是主要成本，缓存/路由/小模型分流必须考虑；不加这些成本会失控。
2. **可靠性优先。** 限流、降级、重试、超时、熔断缺一不可；LLM 调用不稳定是常态，不做防护会雪崩。
3. **可观测。** 记录每次调用的输入/输出/延迟/成本/错误，便于排查和优化；没有日志出问题只能盲猜。
4. **抽象模型层。** 别绑死单一供应商，封装抽象层便于切换/多模型路由/故障转移。
5. **安全前置。** 输入清洗（注入防护）、输出过滤、敏感数据脱敏，不能等出事再补（见 prompt-security-defense）。

## 执行步骤

### 1. 拆解请求链路
入口 → 预处理（清洗/脱敏）→ 检索（如 RAG）→ 模型调用 → 后处理（过滤/校验）→ 返回。明确每步的输入输出与失败处理。

### 2. 成本与延迟优化
- 缓存：高频相同/相似请求缓存（精确缓存 + 语义缓存）。
- 路由：简单任务走小模型，复杂走大模型（按任务分类路由）。
- 流式：长输出用流式降低首字延迟（TTFT）。

### 3. 可靠性
- 限流/配额：防滥用与成本失控。
- 超时重试：设超时 + 指数退避重试。
- 熔断降级：错误率超阈值熔断，降级到兜底响应。
- 多供应商兜底：主供应商故障自动切换。

### 4. 可观测
- 日志：prompt/completion/latency/cost/error/model。
- 监控：QPS、错误率、p99 延迟、成本、缓存命中率。
- 追踪：全链路 trace，能定位慢在哪一步。

### 5. 安全
- 输入清洗、注入防护、输出过滤、敏感数据脱敏（见 prompt-security-defense）。

## 高频踩坑点

| 问题 | 原因 | 解决方案 |
|------|------|----------|
| 成本失控 | 无缓存无路由 | 加缓存 + 小模型分流简单任务 |
| 雪崩 | 无限流无熔断 | 限流 + 熔断 + 降级兜底 |
| 难排查 | 无调用日志 | 全链路日志 + 监控 + trace |
| 供应商锁定 | 直接调供应商 SDK | 抽象模型层 |
| 故障无兜底 | 单供应商无备选 | 多供应商自动切换 |
| 首字延迟高 | 长输出非流式 | 长输出用流式 |

## 输出格式

```yaml
pipeline: [preprocess, retrieve, llm_call, postprocess]
optimization:
  cache: {exact: true, semantic: true}
  router: {simple_task: small_model, complex: large_model}
  streaming: true
reliability: {rate_limit, timeout, retry_backoff, circuit_breaker, fallback_provider}
observability: {log: [prompt, completion, latency, cost, error, model], metrics: [qps, error_rate, p99, cost, cache_hit]}
abstraction: ModelGateway 统一接口
```

## 验收清单

- [ ] 有缓存/路由降低成本
- [ ] 有限流/熔断/降级/重试
- [ ] 全链路日志与监控
- [ ] 模型层已抽象，支持多供应商切换
- [ ] 输入/输出安全防护到位