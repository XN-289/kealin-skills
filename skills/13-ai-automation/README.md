# AI 自动化工作流

> 本领域共 **16** 个技能，每个技能是一个自包含的包（SKILL.md + examples/）。

## 领域目标

提供「AI 自动化工作流」相关的一组原子能力，供 AI agent 按需自动加载。每个技能聚焦单一垂直任务，技能间可组合串联。

## 技能清单

| 编号 | 技能 (name) | 目录 | 何时使用 |
|------|-------------|------|----------|
| 13-01 | `ai-automation-platform-selection` | `skill-auto-01` | 为团队或项目选择 AI 自动化平台（n8n / Make / Zapier / Dify / Coze 等）。当用户要对比自动化平台、评估自托管 vs SaaS… |
| 13-02 | `n8n-workflow-design` | `skill-auto-02` | 使用 n8n 设计与实现自动化工作流。当用户要搭建 n8n 工作流、配置 Webhook 触发器、编写节点表达式、集成 AI/LLM 节点、做错误处理与子工作流… |
| 13-03 | `dify-ai-app-building` | `skill-auto-03` | 使用 Dify 搭建 LLM AI 应用（知识库 RAG、Chatflow、Agent、API 发布）。当用户要用 Dify 创建 AI 应用、配置知识库、做 … |
| 13-04 | `coze-botpress-agent-building` | `skill-auto-04` | 使用 Coze 或 Botpress 搭建 AI 智能体/聊天机器人。当用户要创建 Bot、设计智能体对话流程、配置插件/工具调用、做多渠道部署（微信/Tele… |
| 13-05 | `make-integromat-advanced` | `skill-auto-05` | 使用 Make（原 Integromat）构建复杂自动化场景。当用户要用 Make 做批量数据处理、配置 Iterator/Aggregator/Router、… |
| 13-06 | `ai-crm-automation` | `skill-auto-06` | 构建 AI 驱动的 CRM 销售自动化（线索评分、自动分配、邮件序列、客户旅程）。当用户要做线索自动评分与分配、销售跟进序列自动化、客户分群与培育、或提到 CR… |
| 13-07 | `ai-data-collection-cleaning` | `skill-auto-07` | 构建 AI 数据采集与清洗自动化管道（ETL、Web Scraping、去重、数据验证）。当用户要做网页数据采集、构建 ETL 管道、批量数据清洗去重、用 AI… |
| 13-08 | `ai-customer-service-automation` | `skill-auto-08` | 构建 AI 智能客服自动化方案（聊天机器人、知识库 RAG、工单路由、满意度提升）。当用户要搭建智能客服、做客服知识库问答、工单自动分类与路由、多语言客服、或提… |
| 13-09 | `ai-document-processing` | `skill-auto-09` | 构建 AI 文档处理自动化（PDF 提取、发票/合同解析、OCR、结构化数据提取）。当用户要批量处理发票/合同/收据、从 PDF 提取结构化数据、做 OCR 识… |
| 13-10 | `ai-social-media-automation` | `skill-auto-10` | 构建 AI 社交媒体自动化（多平台自动发布、舆情监控、内容日历、互动自动化）。当用户要做多平台内容发布、自动生成社媒内容、舆情监控、内容日历管理、或提到 社交媒… |
| 13-11 | `ai-email-automation` | `skill-auto-11` | 构建 AI 邮件自动化工作流（智能回复、邮件分类、跟进序列、模板管理）。当用户要做邮件自动分类与路由、AI 智能回复、销售跟进序列、邮件模板管理、或提到 邮件自… |
| 13-12 | `ai-report-generation` | `skill-auto-12` | 构建 AI 报告自动生成工作流（定时报告、多源数据聚合、自然语言摘要、可视化）。当用户要每日/每周/每月自动生成业务报告、聚合多数据源、用 AI 生成自然语言洞… |
| 13-13 | `no-code-ai-app-development` | `skill-auto-13` | 使用 No-Code/Low-Code 平台开发 AI 应用（Bubble/FlutterFlow/Appsmith/Refine/Supabase+n8n）。… |
| 13-14 | `ai-workflow-monitoring-optimization` | `skill-auto-14` | 构建 AI 自动化工作流的监控与优化体系（执行状态、性能指标、瓶颈识别、成本追踪）。当用户要监控工作流执行、追踪 LLM 成本与延迟、设告警、识别瓶颈优化性能、… |
| 13-15 | `enterprise-ai-implementation` | `skill-auto-15` | 制定企业 AI 落地实施方案（成熟度评估、试点规划、ROI 分析、治理框架、变革管理）。当用户要制定企业 AI 战略路线图、评估 AI 成熟度、筛选试点项目、计… |
| 13-16 | `ai-automation-security-compliance` | `skill-auto-16` | 构建 AI 自动化系统的安全与合规体系（数据隐私、访问控制、审计日志、密钥管理、合规框架）。当用户要设计 AI 安全架构、实现 GDPR/PIPL 合规、做密钥… |

## 组合使用

- 技能按需独立加载，agent 根据任务自动选择。
- 同领域内多个技能可串联（如先调研→再设计→再评估）。
- 跨领域组合见顶层 `catalog.md`。

---

*符合 [kealin-skills v2 包规范](../../docs/SKILL-PACKAGE-SPEC.md)*