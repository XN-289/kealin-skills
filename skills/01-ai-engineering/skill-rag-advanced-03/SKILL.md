---
name: rag-advanced-retrieval
description: 优化 RAG 的检索环节：混合检索、重排序、查询改写、HyDE、多路召回。当基础 RAG（rag-foundation）召回准确率不够、要做高级混合检索、重排序 Re-ranking、查询改写、HyDE、多查询融合时使用。前提是已搭好基础 RAG 链路。不用于从零搭建（见 rag-foundation）。
license: MIT
metadata:
  domain: 01-ai-engineering
  skill_id: "01-03"
  version: "2.0"
  author: kealin
---

# RAG 高级混合检索优化

目标是在基础 RAG 召回准确率到顶后，通过检索端的工程手段进一步提升相关性。基础版能跑通再上高级，不要跳级。

## 核心约束

1. **先证明瓶颈在检索，再上高级。** 用 badcase 分析确认"召回没命中正确 chunk"是主因，否则白做（生成端 Prompt 问题需另外解决）。
2. **混合检索 = 向量 + 关键词，不是越多路越好。** 向量召回语义、BM25 召回关键词/专名/编号，二者互补；盲目加更多路常带来噪声。
3. **重排序要看 ROI。** Reranker 准但慢且贵，只在 top-k 候选（如 20 条）上重排取 top-3~5。
4. **查询改写要可回溯。** 改写后的查询用于检索，但生成端要用原始问题，避免改写引入偏差。

## 执行步骤

### 1. 诊断瓶颈
用 badcase 集分类错误来源：召回未命中 / 命中但排序靠后 / 命中且靠前但生成没用上。只对前两类上检索优化。

### 2. 混合检索
- 向量召回 top-20 + BM25 召回 top-20，RRF（Reciprocal Rank Fusion）融合。
- 专名/编号/型号多的语料，BM25 权重不可省。

### 3. 查询改写（按需）
- 多查询生成：让 LLM 把一个问题改写成 3 个不同角度的子查询，分别检索后融合。
- HyDE：让 LLM 先编一个假设答案，用假设答案的向量去检索（适合问题与答案措辞差异大的场景）。
- 不确定收益时先小规模 A/B。

### 4. 重排序
- 用 cross-encoder reranker（如 bge-reranker-v2-m3）对融合后的 top-20 重排，取 top-4 喂生成。

### 5. 评估
准备检索测评集（query + 正确 chunk id），测 Recall@k 和 MRR。每改一项单独测，记录增益。

## 高频踩坑点

| 问题 | 原因 | 解决方案 |
|------|------|----------|
| 加了重排效果反而降 | 候选池太小或 reranker 与语种不匹配 | 扩大初筛池；换适配语种的 reranker |
| HyDE 拉胯 | 假设答案方向错导致检索跑偏 | 问题与答案措辞差异大时才用；否则用多查询 |
| 专名召回不到 | 只用向量检索专名区分度低 | 必须加 BM25 关键词路 |
| 多查询融合变慢 | 每个子查询都走一遍向量检索 | 子查询并行；或限制 2-3 个 |

## 输出格式

```yaml
retrieval:
  vector: {top_k: 20}
  bm25: {top_k: 20}
  fusion: rrf
  rerank:
    model: bge-reranker-v2-m3
    top_k_in: 20
    top_k_out: 4
  query_transform: none  # multi-query / hyde / none
eval:
  dataset: eval.jsonl
  metrics: [recall@20, mrr]
```

## 验收清单

- [ ] 用 badcase 证明了瓶颈在检索
- [ ] 混合检索含 BM25 路（若语料有专名）
- [ ] 有检索测评集和 Recall@k 指标
- [ ] 每项优化单独验证了增益
