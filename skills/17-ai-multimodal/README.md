# AI 多模态 & Agent 平台

> 本领域共 **15** 个技能，每个技能是一个自包含的包（SKILL.md + examples/）。

## 领域目标

提供「AI 多模态 & Agent 平台」相关的一组原子能力，供 AI agent 按需自动加载。每个技能聚焦单一垂直任务，技能间可组合串联。

## 技能清单

| 编号 | 技能 (name) | 目录 | 何时使用 |
|------|-------------|------|----------|
| 17-01 | `multimodal-ai-capability-landscape` | `skill-mm-01` | 多模态 AI 模型选型与能力对比。当用户需要为项目选择视觉/音频/视频模型、对比 GPT-4o / Gemini / Claude / Qwen-VL 能力、做… |
| 17-02 | `ai-vision-understanding-analysis` | `skill-mm-02` | AI 视觉理解与图像结构化分析。当用户需要做图像分析、OCR 识别、图表数据提取、文档/票据解析、视觉问答、把图片转为结构化 JSON，或提到图像分析、OCR识… |
| 17-03 | `ai-browser-automation-agent` | `skill-mm-03` | 用 LLM 驱动浏览器自动完成网页任务。当用户需要做浏览器自动化、网页操作 Agent、竞品价格监控、批量表单填写、网页数据采集、端到端测试，或提到浏览器自动化… |
| 17-04 | `ai-multimodal-file-processing` | `skill-mm-04` | 多格式文件的统一处理管线。当用户需要做 PDF 解析、文件 OCR、Excel/CSV 处理、Word 文档理解、发票/合同/简历批量结构化、文件格式转换、档案… |
| 17-05 | `ai-agent-platform-selection` | `skill-mm-05` | AI Agent 开发框架选型与对比。当用户需要为新项目选择 Agent 框架、对比 CrewAI / AutoGen / LangGraph / OpenAI… |
| 17-06 | `ai-agent-memory-state-management` | `skill-mm-06` | AI Agent 的记忆与状态管理。当用户需要设计长期对话记忆、管理对话历史、做上下文压缩、向量检索记忆、MemGPT 分层记忆、会话恢复、用户画像学习，或提到… |
| 17-07 | `ai-multi-agent-collaboration-design` | `skill-mm-07` | 多 Agent 协作系统设计。当用户需要把复杂任务拆成多 Agent 协作、设计主管-工人/辩论/流水线/层级拓扑、做多 Agent 交叉验证或投票决策，或提到… |
| 17-08 | `ai-agent-security-permission-control` | `skill-mm-08` | AI Agent 的安全防护与权限控制。当用户需要为 Agent 配置工具权限、构建代码执行沙箱、设计人在回路审批、做内容安全护栏、审计日志、多租户隔离，或提到… |
| 17-09 | `ai-realtime-interactive-applications` | `skill-mm-09` | AI 实时交互应用设计。当用户需要构建实时语音助手、实时视频流分析、流式文本生成、实时翻译、会议实时纪要、直播互动 AI，或提到实时语音交互、实时视频分析、流式… |
| 17-10 | `ai-agent-evaluation-debugging` | `skill-mm-10` | AI Agent 的评估与调试。当用户需要分析 Agent 决策轨迹、调试工具调用失败、做性能基准测试、回归测试、成本分析、A/B 测试，或提到 Agent轨迹… |
| 17-11 | `ai-agent-production-deployment` | `skill-mm-11` | AI Agent 的产品化与生产部署。当用户需要把 Agent 封装为 API 服务、设计限流熔断、做成本预算控制、构建监控告警看板、灰度发布、多租户管理计费，… |
| 17-12 | `ai-agent-market-analysis` | `skill-mm-12` | AI Agent 市场与竞争分析。当用户需要研判 Agent 市场趋势、分析竞争格局、做投资决策支持、产品定位、行业采用评估、商业模型设计，或提到 Agent市… |
| 17-13 | `ai-personal-assistant-design` | `skill-mm-13` | AI 个人助理产品设计。当用户需要构建智能日历管理、邮件分类与摘要、任务规划追踪、研究辅助、每日晨间简报、跨时区日程协调，或提到个人助理、日历管理、邮件分类、任… |
| 17-14 | `ai-enterprise-knowledge-assistant` | `skill-mm-14` | 企业知识库与文档问答（RAG）。当用户需要构建企业内部搜索、文档智能问答、会议摘要与行动项提取、知识库构建维护、新员工入职助手、跨部门知识共享，或提到企业搜索、… |
| 17-15 | `ai-agent-ethics-governance` | `skill-mm-15` | AI Agent 的伦理与治理框架。当用户需要定义 Agent 自主决策边界、设计 AI 透明度与可解释性、构建问责框架、检测与缓解偏见、设计安全红线、做合规审… |

## 组合使用

- 技能按需独立加载，agent 根据任务自动选择。
- 同领域内多个技能可串联（如先调研→再设计→再评估）。
- 跨领域组合见顶层 `catalog.md`。

---

*符合 [kealin-skills v2 包规范](../../docs/SKILL-PACKAGE-SPEC.md)*