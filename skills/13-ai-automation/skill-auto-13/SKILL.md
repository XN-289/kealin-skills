---
name: no-code-ai-app-development
description: 使用 No-Code/Low-Code 平台开发 AI 应用（Bubble/FlutterFlow/Appsmith/Refine/Supabase+n8n）。当用户要用无代码平台搭建 AI 应用、选 No-Code 技术栈、构建内部工具+AI、或提到 No-Code/低代码/AI应用/Bubble/FlutterFlow/Appsmith/Supabase 时使用。覆盖平台选型、技术架构、AI 集成、数据设计、成本估算。不用于工作流自动化（用 n8n-workflow-design）或纯 AI 应用平台（用 dify-ai-app-building）。
license: MIT
metadata:
  domain: 13-ai-automation
  category: no-code-development
  skill_id: "13-13"
  version: "2.0"
  author: kealin
---

# No-Code AI 应用开发

目标是用 No-Code/Low-Code 平台快速搭建 AI 驱动应用 MVP，验证产品概念而非追求完美工程。No-Code 的价值是 3 天跑通验证，而不是用 No-Code 硬扛 3 周的复杂需求。

## 核心约束

1. **MVP 优先。** No-Code 核心价值是快速验证，3 天能跑通的不要花 3 周。先验证核心路径再优化。
2. **按场景选平台。** AI 原生应用选 Dify；内部工具选 Appsmith/Refine；移动端选 FlutterFlow；后端即服务选 Supabase。平台对比见 `assets/platform-comparison.json`。
3. **自托管评估合规。** 数据敏感选自托管（Dify/Supabase/Appsmith 都支持），否则用 SaaS 省运维。
4. **AI 集成用 API。** No-Code 平台通过 HTTP/API 节点集成 LLM，复杂 AI 逻辑交给 Dify 后端。
5. **预留迁移路径。** 选支持导出/标准协议的平台，避免被锁死。

## 执行步骤

### 1. 平台选型
按应用类型 + AI 能力 + 自托管需求选型，打分模型见 `assets/platform-comparison.json`。维度权重：AI 能力 30% / 场景匹配 25% / 自托管 15% / 社区 15% / 定制化 15%。选型错平台等于返工重来，这一步值得多花时间。

### 2. 技术架构设计
典型组合：前端（Bubble/FlutterFlow/Appsmith）+ AI 后端（Dify）+ 数据库（Supabase）+ 自动化（n8n）。RAG 用 Supabase pgvector 或 Dify 内置向量库。

### 3. 功能实现
核心功能拆解为「数据模型 + AI 组件 + 数据流」。用平台可视化组件 + HTTP 集成 AI API。配置样例见 `examples/no-code-rag-app.json`。复杂 AI 逻辑不要在前端硬写，交给 Dify 后端处理。

### 4. 数据与安全
Supabase 用 RLS（行级安全）+ 认证。**AI 服务密钥不暴露前端，通过后端/BFF 代理**——前端直连 API 必然泄露密钥。

### 5. 部署与成本
Docker Compose 自托管（开源免费）或 SaaS。成本 = 平台费 + AI API（$0-200/月）+ 云服务器（$10-50/月）。

## 高频踩坑点

| 问题 | 原因 | 解决方案 |
|------|------|----------|
| 平台选错返工 | 未按场景选型 | AI 应用选 Dify，内部工具选 Appsmith/Refine |
| AI 密钥泄露前端 | 直接前端调 API | 通过后端/BFF 代理，密钥不下发前端 |
| 被平台锁定 | 用了封闭平台 | 选支持导出/标准协议的平台 |
| 自托管后无人运维 | 低估部署门槛 | 无运维能力选 SaaS 版 |
| RAG 效果差 | 向量库配置不当 | 用 Supabase pgvector + 合理分块 |
| MVP 过度设计 | 追求完美工程 | 先跑通核心路径，验证后再优化 |

## 限制速查
- 自托管需服务器（Docker/K8s）+ 运维能力。
- AI API 成本随用量增长，需监控预算。
- No-Code 平台深度定制能力有限，复杂逻辑仍需代码。

## 输出格式
交付：平台选型报告、技术架构图、功能设计、AI 集成方案、部署配置、成本估算。平台对比见 `assets/platform-comparison.json`，RAG 应用样例见 `examples/no-code-rag-app.json`。

## 验收清单
- [ ] 平台选型匹配应用类型（非通用）
- [ ] AI 密钥不暴露前端（后端/BFF 代理）
- [ ] 数据安全（RLS + 认证）
- [ ] 预留迁移路径（导出/标准协议）
- [ ] 成本估算含平台+AI+服务器
- [ ] MVP 核心路径可跑通
