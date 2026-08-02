---
name: model-evaluation-metrics
description: 设计 AI 模型评估指标：自动指标（BLEU/ROUGE/精确率）与人工评估。当用户要设计评估指标、做模型评估、Benchmark、自动/人工评估，或提到评估指标 / 模型评估 / Benchmark 时使用。不用于提示词迭代评估（见 prompt-iteration-optimization）。
license: MIT
metadata:
  domain: 01-ai-engineering
  skill_id: "01-17"
  version: "2.0"
  author: kealin
---

# AI 模型评估指标设计

目标是设计能真实反映任务效果的评估方案，避免指标与目标错配。

## 核心约束

1. **指标对齐业务目标。** ROUGE 高不代表摘要好用；先想清"什么算好"，再选指标。
2. **自动 + 人工结合。** 自动指标便宜但偏狭，人工评估准但贵；关键决策靠人工。
3. **评测集要独立无泄漏。** 与训练数据隔离，否则虚高。
4. **多维度评估。** 准确率/相关性/安全/延迟，别只看一个。

## 执行步骤

### 1. 定义"好"
从业务/用户角度明确评估维度（如客服：正确性+语气+安全）。

### 2. 选自动指标
- 分类：精确率/召回率/F1。
- 生成：BLEU/ROUGE/（慎用，与人工相关性弱）。
- 检索：Recall@k/MRR。
- LLM 评判：用强模型按 rubric 打分。

### 3. 设计人工评估
rubric + 标注规范 + 多人一致性（kappa）。

### 4. 跑评估与对比
独立评测集，对比基线/版本。

## 高频踩坑点

| 问题 | 原因 | 解决方案 |
|------|------|----------|
| 指标高但效果差 | 指标与目标错配 | 用人工校准，换贴近业务的指标 |
| 评估虚高 | 评测集泄漏 | 严格隔离训练/评估 |
| 只看一个维度 | 忽视安全/延迟 | 多维度评估

## 输出格式

```yaml
dimensions: [correctness, tone, safety]
auto: {f1, llm_judge_rubric}
human: {rubric: <url>, kappa: 0.8}
dataset: eval.jsonl  # 独立无泄漏
```

## 验收清单

- [ ] 指标对齐业务目标
- [ ] 自动+人工结合
- [ ] 评测集独立无泄漏
- [ ] 多维度评估
