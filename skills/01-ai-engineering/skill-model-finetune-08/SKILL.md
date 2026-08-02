---
name: model-finetuning-design
description: 设计模型微调方案：SFT、LoRA/QLoRA、全参数微调选型。当用户要微调模型、做 Fine-tune、LoRA、QLoRA、SFT，或提到模型微调 / 训练方案 / 适配垂域时使用。覆盖方法选型、数据准备、超参、评估。不用于数据集构建（见 dataset-construction）或推理部署（见 model-deployment-strategy）。
license: MIT
metadata:
  domain: 01-ai-engineering
  skill_id: "01-08"
  version: "2.0"
  author: kealin
---

# 模型微调方案设计

目标是用最小成本让模型在垂域/任务上达标，而不是无脑全参数微调烧钱。

## 核心约束

1. **先试 Prompt，再试微调。** Prompt + RAG + Few-shot 能解决的大多不需要微调；微调成本（数据/算力/维护）远高于 Prompt。
2. **方法选型看预算与目标。** 小数据/小改 → LoRA；中量 → QLoRA；大算力+大改 → 全参数。
3. **数据是微调成败关键。** 几百条高质量 > 几万条噪声。
4. **必须留评估集防过拟合。** 没有独立评估集的微调是盲飞。

## 执行步骤

### 1. 论证是否需要微调
基线（Prompt/RAG）打不过再微调，记录基线指标。

### 2. 方法选型
- LoRA：参数高效，单卡可跑，适合风格/格式适配。
- QLoRA：显存更省，4bit 量化，适合大模型单卡。
- 全参数：效果上限高但成本高，需多卡。

### 3. 数据准备（见 dataset-construction）
准备 SFT 数据，留出评估集。

### 4. 超参与训练
- 学习率：LoRA 通常 1e-4 ~ 5e-4；全参数 1e-5 ~ 5e-5。
- epoch：2-3 起步，看评估集早停。
- 监控 loss 与评估集指标，过拟合即停。

### 5. 评估
独立评估集 + 真实任务指标，与基线对比。评估是否引入退化和安全风险。

## 高频踩坑点

| 问题 | 原因 | 解决方案 |
|------|------|----------|
| 过拟合，泛化崩 | 数据少/epoch 多 | 增数据，早停，降学习率 |
| 灾难性遗忘 | 全参数微调冲掉通用能力 | 用 LoRA；混入通用数据 |
| 效果不如 Prompt | 数据质量差或任务本不需微调 | 回到 Prompt，提数据质量 |
| 显存爆 | 没用量化 | 用 QLoRA 4bit + 梯度累积 |

## 输出格式

```yaml
baseline: {prompt_only_score: X}
method: qlora  # lora / qlora / full
base_model: <name>
data: {train: N, eval: M, format: sharegpt}
hyperparams: {lr: 2e-4, epochs: 3, lora_r: 16, early_stop: true}
eval: {dataset: <name>, metrics: [<task>]}
```

## 验收清单

- [ ] 已论证优于 Prompt 基线
- [ ] 有独立评估集
- [ ] 方法选型与预算匹配
- [ ] 评估了退化/安全风险
