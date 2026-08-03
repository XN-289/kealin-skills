---
name: model-deployment-strategy
description: 模型部署与推理优化：vLLM/TGI/TensorRT、量化（INT8/AWQ/GPTQ）、ONNX、批处理与 KV 缓存、灰度回滚。当用户要部署模型上线、优化推理、做量化/加速，或提到部署 / 推理优化 / vLLM / TGI / 量化 / ONNX / 灰度 时使用。不用于模型训练/微调（见 model-finetuning-design）。
license: MIT
metadata:
  domain: 01-ai-engineering
  skill_id: "01-21"
  version: "2.0"
  author: kealin
---

# 模型部署方案

目标是把模型以可接受的成本/延迟稳定跑在生产环境。

## 核心约束

1. **延迟/吞吐/成本三角权衡。** 先定 SLO（p99 延迟、QPS、预算、可用性），再选方案；没有 SLO 就部署是盲飞。
2. **量化是性价比首选。** INT8/INT4/AWQ/GPTQ 显著降本（显存+推理成本），但精度损失必须评估，不能无脑上最激进量化。
3. **批处理与 KV 缓存是吞吐关键。** 推理框架（vLLM/TGI）的 PagedAttention/连续批处理是吞吐核心，不用等于浪费 GPU。
4. **灰度与回滚。** 新模型先灰度小流量，保留旧版可秒级回滚；直接全量上线出问题无法挽回。
5. **监控覆盖延迟/QPS/GPU 利用率/错误率。** 没有监控的部署等于裸奔。

## 执行步骤

### 1. 定 SLO
量化：p99 延迟、QPS、预算、可用性（如 99.9%）。SLO 决定后续所有选型。

### 2. 选推理方案
- API（商用模型）：最快上线，无运维。
- 自托管高吞吐：vLLM / TGI（连续批处理 + PagedAttention）。
- 极致延迟：TensorRT-LLM。
- 端侧/边缘：ONNX / llama.cpp 量化。

### 3. 优化
- 量化（INT8/AWQ/GPTQ），评估精度损失后选最激进可接受的。
- KV 缓存（PagedAttention）、连续批处理、投机解码（speculative decoding）。

### 4. 部署与运维
- 多副本负载均衡、健康检查、自动扩缩容（按 GPU 利用率/QPS）。
- 监控：延迟（p50/p99）、QPS、GPU 利用率、错误率、显存。

### 5. 灰度与回滚
小流量灰度（如 10%），观察 SLO 与质量指标，异常自动回滚到旧版。

## 高频踩坑点

| 问题 | 原因 | 解决方案 |
|------|------|----------|
| 推理慢/吞吐低 | 无批处理/KV 优化 | 用 vLLM 连续批处理 + PagedAttention |
| 显存不够 | 全精度部署 | 量化 INT8/INT4（AWQ 通常优于朴素 INT4） |
| 量化掉点 | 过度量化 | 评估精度损失，选最激进可接受的 |
| 上线翻车 | 无灰度 | 灰度小流量 + 自动回滚 |
| 流量突增崩 | 无自动扩缩容 | 按 GPU 利用率/QPS 自动扩缩容 |
| 出问题难定位 | 无监控 | 部署即上线监控（延迟/QPS/GPU/错误率） |

## 输出格式

```yaml
slo: {p99_latency: 2s, qps: 100, availability: 99.9%, budget: "<..>"}
runtime: vllm
quantization: awq-int4
batching: continuous
kv_cache: paged_attention
scaling: {min: 2, max: 8, metric: gpu_util, threshold: 70%}
rollout: {strategy: canary, percentage: 10, auto_rollback_on: [slo_breach, quality_drop]}
monitoring: [latency_p99, qps, gpu_util, error_rate, vram]
```

## 验收清单

- [ ] SLO 明确（延迟/QPS/可用性/预算）
- [ ] 推理框架含连续批处理/KV 缓存优化
- [ ] 量化精度损失已评估，选最激进可接受档
- [ ] 灰度 + 自动回滚就绪
- [ ] 自动扩缩容配置
- [ ] 监控覆盖延迟/QPS/GPU/错误率