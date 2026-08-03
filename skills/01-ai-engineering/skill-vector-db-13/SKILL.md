---
name: vector-database-selection
description: 向量数据库选型与使用：Chroma/Milvus/Qdrant/Pinecone/PG-Vector/Weaviate。当用户要选向量库、搭建向量检索、对比向量数据库，或提到向量数据库 / 选型 / 向量检索 / HNSW / IVF 时使用。覆盖按规模/成本/运维选型、索引参数调优、元数据过滤。配合 rag-foundation/rag-advanced-retrieval。不用于 Embedding 模型选择（见 embedding-model-selection）。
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

1. **按规模选，别过度工程。** 原型/小规模 → Chroma/PG-Vector；中大规模自托管 → Milvus/Qdrant；免运维 → Pinecone。原型阶段上 Milvus 是浪费。
2. **关注索引与过滤。** HNSW 精度高但内存大；IVF 牺牲精度换内存。元数据过滤是 RAG 必需（按来源/章节过滤），不支持高效过滤的库后期会很痛。
3. **成本不只看存储。** 还看内存、查询延迟、运维人力；自托管要算上运维成本，免运维服务要算上预算。
4. **预留迁移空间。** 抽象存储层（封装统一接口），别让业务代码绑死特定库的 API，否则迁移成本极高。
5. **索引参数按召回/延迟实测调。** efSearch/nprobe 不是默认就好，要用真实数据测 Recall@k 与 p99 延迟权衡。

## 执行步骤

### 1. 明确需求
量化：向量数（万/百万/亿）、QPS、延迟 SLO、元数据过滤需求、是否需自托管、预算、运维能力。

### 2. 候选筛选
- Chroma：原型/小项目，零配置。
- PG-Vector：已在用 Postgres、小中规模，复用现有运维。
- Qdrant：自托管中大规模，元数据过滤强。
- Milvus：自托管大规模分布式，亿级向量。
- Pinecone：免运维、预算充足。
- Weaviate：自托管，内置混合检索/模块化。

### 3. 选索引与参数
- HNSW：`M`（图连接数，16-48）、`efConstruction`（建图质量，100-400）、`efSearch`（查询精度，越大越准越慢）。
- IVF：`nlist`（聚类数）、`nprobe`（查询探测数，越大越准越慢）。
- 用真实数据测 Recall@k 与 p99 延迟，找权衡甜点。

### 4. 抽象与测试
封装存储接口（insert/search/filter），上层只依赖抽象；用真实数据测召回率、延迟、过滤性能。

## 高频踩坑点

| 问题 | 原因 | 解决方案 |
|------|------|----------|
| 召回率不够 | efSearch/nprobe 太小 | 调大查询参数，权衡延迟 |
| 元数据过滤慢 | 库不支持高效过滤 | 选支持过滤的库（Qdrant/Milvus/Weaviate） |
| 迁移痛苦 | 业务绑死某库 API | 抽象存储层，上层用统一接口 |
| 内存爆炸 | HNSW 全内存驻留 | 大规模用 IVF 或磁盘型索引 |
| 过度工程 | 原型就上 Milvus | 按规模选，原型用 Chroma/PG-Vector |
| 参数没调效果差 | 用默认索引参数 | 用真实数据测 Recall@k 与延迟 |

## 输出格式

```yaml
choice: qdrant
reason: {scale: 10M, self_hosted: true, need_filter: true, ops: available}
index: hnsw
params: {M: 16, efConstruction: 200, efSearch: 128}
filtering: supported
expected: {recall@10: 0.98, p99_latency: 20ms}
abstraction: VectorStore 接口封装
```

## 验收清单

- [ ] 选型匹配规模/运维/预算（无过度工程）
- [ ] 支持元数据过滤（RAG 必需）
- [ ] 索引参数用真实数据调过 Recall@k 与延迟
- [ ] 存储层已抽象，业务未绑死具体库