---
name: vector-database-selection
description: 向量数据库选型与使用：Chroma/Milvus/Qdrant/Pinecone/PG-Vector。当用户要选向量库、搭建向量检索、对比 Chroma/Milvus/Qdrant/Pinecone，或提到向量数据库 / 选型 / 向量检索时使用。配合 rag-foundation/rag-advanced-retrieval。不用于 Embedding 模型选择（见 embedding-model-selection）。
license: MIT
metadata:
  domain: 01-ai-engineering
  skill_id: "01-13"
  version: "2.0"
  author: kealin
---

# 向量数据库选型与使用

目标是按规模/成本/运维要求选对向量库，避免后期被迫迁移。

## 核心约束

1. **按规模选。** 原型/小规模 → Chroma/PG-Vector；中大规模自托管 → Milvus/Qdrant；免运维 → Pinecone。
2. **关注索引与过滤。** HNSW 精度高内存大；IVF 牺牲精度换内存。元数据过滤是 RAG 必需。
3. **成本不只看存储。** 还看内存、查询延迟、运维人力。
4. **预留迁移空间。** 抽象存储层，别让业务代码绑死特定库。

## 执行步骤

### 1. 明确需求
向量数（万/百万/亿）、QPS、延迟、元数据过滤、是否自托管。

### 2. 候选筛选
- Chroma：原型/小项目。
- PG-Vector：已在用 Postgres、小中规模。
- Qdrant：自托管中大规模，过滤强。
- Milvus：自托管大规模分布式。
- Pinecone：免运维、预算够。

### 3. 选索引与参数
HNSW（M/efConstruction/efSearch）vs IVF（nlist/nprobe），按召回率与延迟调。

### 4. 抽象与测试
封装存储接口，用真实数据测召回率与延迟。

## 高频踩坑点

| 问题 | 原因 | 解决方案 |
|------|------|----------|
| 召回率不够 | efSearch/nprobe 太小 | 调大查询参数，权衡延迟 |
| 元数据过滤慢 | 不支持高效过滤 | 选支持过滤的库（Qdrant/Milvus） |
| 迁移痛苦 | 业务绑死某库 | 抽象存储层 |
| 内存爆炸 | HNSW 全内存 | 大规模用 IVF 或磁盘型 |

## 输出格式

```yaml
choice: qdrant
reason: {scale: 10M, self_hosted: true, need_filter: true}
index: hnsw
params: {M: 16, efConstruction: 200, efSearch: 128}
expected: {recall@10: 0.98, p99_latency: 20ms}
```

## 验收清单

- [ ] 选型匹配规模与运维要求
- [ ] 索引参数按召回/延迟调过
- [ ] 存储层已抽象
- [ ] 真实数据测过指标
