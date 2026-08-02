---
name: llm-application-architecture
description: 设计 LLM 应用整体架构：服务化、扩展性、成本、可靠性。当用户要设计 LLM 应用架构、做系统设计、考虑扩展性/成本/可靠性，或提到 LLM 应用 / 架构设计 / 系统设计时使用。不用于单 Prompt 设计或 Agent 架构（见 agent-architecture-design）。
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

1. **成本意识贯穿设计。** LLM 调用是主要成本，缓存/路由/小模型分流必须考虑。
2. **可靠性优先。** 限流、降级、重试、超时、熔断缺一不可。
3. **可观测。** 记录每次调用的输入/输出/延迟/成本/错误，便于排查和优化。
4. **抽象模型层。** 别绑死单一供应商，封装抽象层便于切换/多模型路由。

## 执行步骤

### 1. 拆解请求链路
入口 → 预处理 → 检索（如 RAG）→ 模型调用 → 后处理 → 返回。

### 2. 成本与延迟优化
- 缓存：高频相同/相似请求缓存。
- 路由：简单任务走小模型，复杂走大模型。
- 流式：长输出用流式降低首字延迟。

### 3. 可靠性
- 限流/配额、超时重试、熔断降级、多供应商兜底。

### 4. 可观测
- 日志：prompt/completion/latency/cost/error。
- 监控：QPS、错误率、p99 延迟、成本。

### 5. 安全
- 输入清洗（注入防护）、输出过滤、敏感数据脱敏。

## 高频踩坑点

| 问题 | 原因 | 解决方案 |
|------|------|----------|
| 成本失控 | 无缓存无路由 | 加缓存+小模型分流 |
| 雪崩 | 无限流无熔断 | 限流+熔断+降级 |
| 难排查 | 无调用日志 | 全链路日志+监控 |
| 供应商锁定 | 直接调供应商 SDK | 抽象模型层 |

## 输出格式

```yaml
pipeline: [preprocess, retrieve, llm_call, postprocess]
optimization: {cache: semantic, router: simple->small, streaming: true}
reliability: {rate_limit, timeout, retry, circuit_breaker, fallback_provider}
observability: {log: [prompt,completion,latency,cost], metrics: [qps,error,p99]}
```

## 验收清单

- [ ] 有缓存/路由降成本
- [ ] 有限流/熔断/降级
- [ ] 全链路可观测
- [ ] 模型层已抽象
