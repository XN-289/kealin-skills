---
name: embedding-model-selection
description: 选择与应用 Embedding 模型：文本向量化、多语言、领域适配。当用户要选 Embedding 模型、做文本向量化、语义编码，或提到 Embedding / 向量化 / 模型选择时使用。配合 rag-foundation。不用于向量库选型（见 vector-database-selection）。
license: MIT
metadata:
  domain: 01-ai-engineering
  skill_id: "01-14"
  version: "2.0"
  author: kealin
---

# Embedding 模型选择与应用

目标是选一个与你的语料/语言/任务匹配的 Embedding 模型，向量质量决定检索上限。

## 核心约束

1. **语言匹配。** 中文选中文/多语言模型（bge-m3、m3e），英文用英文模型，错配召回必差。
2. **领域敏感。** 通用模型在专业领域（法律/医疗）可能差；必要时微调或选领域模型。
3. **维度与成本权衡。** 高维度精度高但存储/计算贵。
4. **用 MTEB/自有集评估。** 别凭感觉，用检索任务指标选。

## 执行步骤

### 1. 明确语言与领域
中文/英文/混合；通用/法律/医疗/代码。

### 2. 候选筛选
查 MTEB 排行，选 top 候选（开源：bge、e5、gte；商用：OpenAI、Voyage）。

### 3. 用自有数据评估
在你的语料上跑检索 Recall@k，而非只看榜单。

### 4. 部署与调用
本地推理（注意 GPU/内存）或 API；统一向量化入口。

## 高频踩坑点

| 问题 | 原因 | 解决方案 |
|------|------|----------|
| 中文召回差 | 用了英文模型 | 换 bge-m3/m3e 等中文/多语言模型 |
| 专业词不准 | 通用模型不懂数语 | 领域微调或加术语词典 |
| 成本高 | 无脑用高维商用 | 按需选维度和部署方式 |

## 输出格式

```yaml
model: bge-m3
language: zh+en
domain: general
dim: 1024
eval: {dataset: <自有>, recall@10: 0.93}
deploy: local_gpu
```

## 验收清单

- [ ] 语言/领域匹配
- [ ] 自有数据评估过 Recall
- [ ] 维度与成本权衡
- [ ] 向量化入口统一
