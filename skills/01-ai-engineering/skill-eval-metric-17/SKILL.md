---
name: model-evaluation-metrics
description: 设计 AI 模型评估方案：自动指标（BLEU/ROUGE/F1/Recall@k）与人工评估、LLM-as-judge。当用户要设计评估指标、做模型评估、建 Benchmark、自动/人工评估，或提到评估指标 / 模型评估 / Benchmark / 评测集时使用。覆盖指标与业务目标对齐、自动+人工结合、防泄漏。不用于提示词迭代评估（见 prompt-iteration-optimization）。
license: MIT
metadata:
  domain: 01-ai-engineering
  skill_id: "01-17"
  version: "2.0"
  author: kealin
---

# AI 模型评估指标设计

目标是设计能真实反映任务效果的评估方案，避免指标与目标错配（指标高但效果差）。

## 核心约束

1. **指标对齐业务目标。** ROUGE 高不代表摘要好用；先想清「什么算好」，再选指标。指标与用户感知脱节是评估最大陷阱。
2. **自动 + 人工结合。** 自动指标便宜但偏狭（BLEU/ROUGE 与人工相关性弱），人工评估准但贵；关键决策靠人工，日常迭代用自动。
3. **评测集独立无泄漏。** 与训练数据严格隔离，否则虚高；RAG/微调都要防数据进入评估集。
4. **多维度评估。** 准确率/相关性/安全/延迟/成本，别只看一个维度——只看准确率会漏掉安全和延迟问题。
5. **LLM-as-judge 要校准。** 用强模型按 rubric 打分很方便，但需与人工对比校准，确认一致性，不能盲信。

## 执行步骤

### 1. 定义「好」
从业务/用户角度明确评估维度。如客服：正确性 + 语气 + 安全；检索：相关性 + 覆盖率。每维度有清晰定义。

### 2. 选自动指标（按任务）
- 分类：精确率/召回率/F1（注意类别不平衡看 per-class）。
- 生成：BLEU/ROUGE（慎用，与人工相关性弱，仅作粗筛）。
- 检索：Recall@k / MRR / NDCG。
- LLM 评判：用强模型按 rubric 打分（LLM-as-judge），需人工校准。

### 3. 设计人工评估
写 rubric（评分标准）+ 标注规范 + 边界样例；多人标注算一致性（Cohen's kappa ≥ 0.7）。

### 4. 跑评估与对比
独立评测集，对比基线/版本；固定评测集只换模型，记录每个维度的分数。

## 高频踩坑点

| 问题 | 原因 | 解决方案 |
|------|------|----------|
| 指标高但效果差 | 指标与业务目标错配 | 用人工校准，换贴近业务的指标 |
| 评估虚高 | 评测集与训练数据泄漏 | 严格隔离，语义去重 |
| 只看一个维度 | 忽视安全/延迟 | 多维度评估 |
| LLM-as-judge 不准 | 未与人工校准 | 与人工对比，确认一致性再信 |
| 类别不平衡误导 | 只看 accuracy | 看 per-class F1 / 宏平均 |
| 生成任务用 BLEU 沾沾自喜 | BLEU 与人工相关性弱 | 仅作粗筛，关键看人工/LLM 评判 |

## 输出格式

```yaml
dimensions: [correctness, tone, safety, latency_ms]
auto:
  classification: {f1_macro: 0.88}
  retrieval: {recall@5: 0.91, mrr: 0.85}
  llm_judge: {rubric: rubric.md, score: 4.2, calibrated: true}
human:
  rubric: human_rubric.md
  kappa: 0.81
dataset: eval_independent.jsonl   # 独立无泄漏
```

## 验收清单

- [ ] 评估维度对齐业务目标
- [ ] 自动 + 人工结合，关键决策靠人工
- [ ] 评测集独立无泄漏
- [ ] 多维度评估（含安全/延迟）
- [ ] LLM-as-judge 已与人工校准