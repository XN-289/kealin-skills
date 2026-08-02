---
name: model-deployment-strategy
description: 模型部署与推理优化：vLLM/TGI、量化、ONNX/TensorRT。当用户要部署模型上线、优化推理、做量化/加速，或提到部署 / 推理优化 / vLLM / TGI / 量化 / ONNX 时使用。不用于模型训练/微调（见 model-finetuning-design）。
license: MIT
metadata:
  domain: 01-ai-engineering
  skill_id: "01-21"
  version: "2.0"
  author: kealin
---

'# 模型部署方案

目标是把模型以可接受的成本/延迟稳定跑在生产环境。

## 核心约束

1. **延迟/吞吐/成本三角权衡。** 先定 SLO（p99 延迟、QPS、预算），再选方案。
2. **量化是性价比首选。** INT8/INT4/AWQ/GPTQ 显著降本，精度损失需评估。
3. **批处理与 KV 缓存。** 推理框架（vLLM/TGI）的 PagedAttention/连续批处理是吞吐关键。
4. **灰度与回滚。** 新模型先灰度，保留旧版可回滚。

## 执行步骤

### 1. 定 SLO
p99 延迟、QPS、预算、可用性。

### 2. 选推理方案
- API（商用模型）：最快上线。
- 自托管：vLLM/TGI（高吞吐），TensorRT-LLM（极致延迟）。
- 端侧/边缘：ONNX/llama.cpp 量化。

### 3. 优化
- 量化（INT8/AWQ）、KV 缓存、连续批处理、投机解码。

### 4. 部署与运维
- 多副本负载均衡、健康检查、自动扩缩容、监控（延迟/QPS/GPU 利用率）。

### 5. 灰度与回滚
流量灰度，异常自动回滚。

## 高频踩坑点

| 问题 | 原因 | 解决方案 |
|------|------|----------|
| 推理慢 | 无批处理/KV 优化 | 用 vLLM 连续批处理+PagedAttention |
| 显存不够 | 全精度 | 量化 INT8/INT4 |
| 量化掉点 | 过度量化 | 评估精度损失，AWQ 通常优于朴素 INT4 |
| 上线翻车 | 无灰度 | 灰度+自动回滚 |

## 输出格式

```yaml
slo: {p99_latency: 2s, qps: 100, budget: <..>}
runtime: vllm
quantization: awq-int4
batching: continuous
scaling: {min: 2, max: 8, metric: gpu_util}
rollout: canary_10pct_then_full
```

## 验收清单

- [ ] SLO 明确
- [ ] 推理框架含批处理/KV 优化
- [ ] 量化精度损失已评估
- [ ] 灰度与回滚就绪
