---
name: dify-ai-app-building
description: 使用 Dify 搭建 LLM AI 应用（知识库 RAG、Chatflow、Agent、API 发布）。当用户要用 Dify 创建 AI 应用、配置知识库、做 RAG 问答、设计 Chatflow 工作流、发布 AI API、或提到 Dify/知识库/RAG/Chatflow/分段策略时使用。覆盖文档分块策略、检索配置、工作流编排、多模型协作。不用于 n8n 通用工作流（用 n8n-workflow-design）或 Bot 搭建（用 coze-botpress-agent-building）。
license: MIT
metadata:
  domain: 13-ai-automation
  category: ai-app-building
  skill_id: "13-03"
  version: "2.0"
  author: kealin
---

# Dify AI 应用搭建

目标是快速搭建基于大语言模型的 AI 应用，重点在知识库 RAG 质量和 Prompt 编排，而非从零写代码。RAG 答非所问，九成是分块没做好。

## 核心约束

1. **RAG 优先于微调。** 知识密集型场景用 RAG：实时更新、成本更低、引用来源减少幻觉。仅当需改变模型行为模式才微调。
2. **分块策略决定检索质量。** 这是 RAG 最关键因素。语义分块 > 固定长度；10-20% 重叠避免信息断裂。
3. **多模型协作控成本。** 分类/路由用轻量模型（gpt-4o-mini），生成/推理用重量模型（gpt-4o）。
4. **提示词是核心资产。** 建立版本管理 + A/B 测试 + 用户反馈闭环。
5. **明确安全边界。** 系统提示词禁止编造、要求引用来源；超范围问题转人工。

## 执行步骤

### 1. 知识库构建与分块
配置分段策略（见 `assets/knowledge-base-config.json`）。分块策略对比：

| 策略 | chunk_size | overlap | 适用场景 | 精度 | 成本 |
|------|-----------|---------|----------|------|------|
| 小块高精度 | 200-300 | 30-50 | FAQ、短文档 | 高 | 高 |
| 标准平衡 | 400-600 | 50-80 | 产品/技术文档 | 中高 | 中 |
| 大块上下文 | 800-1000 | 100-150 | 长文、报告、论文 | 中 | 低 |
| 语义分块 | 自动 | 自动 | 混合内容 | 高 | 中 |

检索策略：hybrid_search（语义+关键词）+ reranking 重排序，top_k 设 3-5，score_threshold ≥0.5。

### 2. 工作流节点编排
Chatflow/Workflow 节点类型：Start（定义输入变量）→ Question Classifier（意图识别，用小模型）→ Knowledge Retrieval（检索）→ LLM（生成）→ Answer。复杂流程建议不超过 30 个节点，超出拆子工作流。

### 3. 多模型协作
前置分类节点用 gpt-4o-mini（temperature 0.1），最终生成用 gpt-4o。知识库 top_k=3-5 避免浪费 token。非英文知识库必须用多语言 Embedding + 多语言 reranking 模型。

### 4. API 发布
通过 `/v1/chat-messages`（流式 SSE）或 `?response_mode=blocking` 发布。需客户端支持 SSE；不支持则用 blocking 模式。API 配置见 `examples/dify-rag-chatflow.json`。

### 5. 反馈驱动迭代
收集点赞/点踩，高频未答问题加入知识库。每周分析反馈，每月更新知识库。

## 高频踩坑点

| 问题 | 原因 | 解决方案 |
|------|------|----------|
| RAG 召回不准 | 分块太大/太小或无 reranking | 调 chunk_size 400-600 + 混合搜索+重排序 |
| 模型幻觉 | 未要求引用来源 | 系统提示词强制引用 + score_threshold 过滤 |
| Token 成本暴涨 | top_k 太大或全用大模型 | top_k=3-5；分类用 mini 模型 |
| 非英文检索差 | 用了英文 Embedding | 换多语言 Embedding + 多语言 reranking |
| 检索延迟高 | 混合搜索+重排序耗时 200-500ms | 延迟敏感场景缓存高频问题 |
| 上下文超限 | 检索结果+提示词+历史超窗口 | 控制 top_k + 历史轮数截断 |

## 限制速查
- 单文档上传上限 15MB；Dify Cloud 免费版知识库容量有限。
- 单工作流建议不超过 30 节点；Dify 不支持应用版本回滚，变更前备份配置。

## 输出格式
交付：知识库配置（分段+检索策略）、Chatflow/Workflow 定义、API 调用示例。配置见 `assets/knowledge-base-config.json`、`examples/dify-rag-chatflow.json`。

## 验收清单
- [ ] 分块策略匹配文档类型（非默认一刀切）
- [ ] 检索用 hybrid_search + reranking
- [ ] 分类用小模型、生成用大模型
- [ ] 系统提示词禁止编造 + 要求引用
- [ ] API 发布并提供调用示例
- [ ] top_k ≤ 5 控制成本；非英文用多语言 Embedding
