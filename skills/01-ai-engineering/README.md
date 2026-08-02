# AI 工程开发

> 本领域共 **22** 个技能，每个技能是一个自包含的包（SKILL.md + examples/）。

## 领域目标

提供「AI 工程开发」相关的一组原子能力，供 AI agent 按需自动加载。每个技能聚焦单一垂直任务，技能间可组合串联。

## 技能清单

| 编号 | 技能 (name) | 目录 | 何时使用 |
|------|-------------|------|----------|
| 01-01 | `prompt-engineering-foundation` | `skill-prompt-engineering-01` | 设计与优化 AI 系统提示词（System Prompt）。当用户要搭建角色设定、约束输出格式、写 Few-shot 示例、做提示词工程、调试模型输出不稳定、或… |
| 01-02 | `rag-foundation` | `skill-rag-basic-02` | 搭建基础检索增强生成（RAG）问答系统。当用户要做知识库问答、文档问答、检索增强、向量检索，或提到 RAG / 知识库 / 文档问答 / Embedding 检… |
| 01-03 | `rag-advanced-retrieval` | `skill-rag-advanced-03` | 优化 RAG 的检索环节：混合检索、重排序、查询改写、HyDE、多路召回。当基础 RAG（rag-foundation）召回准确率不够、要做高级混合检索、重排序… |
| 01-04 | `agent-architecture-design` | `skill-agent-design-04` | 设计 AI Agent（智能体）的整体架构：规划、记忆、工具调用、反思循环。当用户要设计 Agent / 智能体 / 多智能体系统，或提到 ReAct / Pl… |
| 01-05 | `agent-tool-orchestration` | `skill-agent-tool-05` | 为 AI Agent 设计和管理工具集：Function Calling、MCP、工具注册、工具描述。当用户要给 Agent 加工具、写工具描述、做 Funct… |
| 01-06 | `python-data-scripting` | `skill-python-data-06` | 用 Python（Pandas）编写数据处理与清洗脚本。当用户要做数据清洗、数据转换、Excel/CSV 处理、Pandas 脚本、ETL 预处理，或提到数据处… |
| 01-07 | `dataset-construction` | `skill-dataset-build-07` | 为模型训练/评估批量构建数据集：采集、标注、格式化、质量校验。当用户要构建训练数据集、做数据标注、生成 SFT 数据、整理评测集，或提到数据集 / 训练数据 /… |
| 01-08 | `model-finetuning-design` | `skill-model-finetune-08` | 设计模型微调方案：SFT、LoRA/QLoRA、全参数微调选型。当用户要微调模型、做 Fine-tune、LoRA、QLoRA、SFT，或提到模型微调 / 训练… |
| 01-09 | `prompt-iteration-optimization` | `skill-prompt-iterate-09` | 迭代优化提示词：A/B 测试、版本管理、回归测试。当用户的 Prompt 效果不达标、要做提示词 A/B 测试、版本管理、回归评估，或提到提示词优化 / Pro… |
| 01-10 | `ai-code-review` | `skill-code-review-10` | 用 AI 辅助代码审查：关注点、Prompt 设计、误报控制。当用户要做 AI Code Review、代码审查、自动化代码质量检查，或提到代码审查 / Cod… |
| 01-11 | `api-interface-design` | `skill-api-design-11` | 设计 RESTful API：资源建模、URL/方法、状态码、版本、OpenAPI 文档。当用户要设计 API、写接口规范、做 RESTful 设计、出 Ope… |
| 01-12 | `mcp-server-development` | `skill-mcp-server-12` | 开发 MCP（Model Context Protocol）服务器：工具、资源、传输（stdio/SSE）。当用户要开发 MCP Server、做 MCP 工具… |
| 01-13 | `vector-database-selection` | `skill-vector-db-13` | 向量数据库选型与使用：Chroma/Milvus/Qdrant/Pinecone/PG-Vector。当用户要选向量库、搭建向量检索、对比 Chroma/Mil… |
| 01-14 | `embedding-model-selection` | `skill-embedding-14` | 选择与应用 Embedding 模型：文本向量化、多语言、领域适配。当用户要选 Embedding 模型、做文本向量化、语义编码，或提到 Embedding /… |
| 01-15 | `chain-of-thought-prompting` | `skill-chain-of-thought-15` | 设计思维链（CoT）提示：分步推理、深度推理。当任务需要模型分步推理（数学/逻辑/多步决策），或提到思维链 / CoT / 推理链 / 分步思考 / Chain… |
| 01-16 | `few-shot-prompting` | `skill-few-shot-16` | 设计 Few-shot 提示：示例选择、数量、多样性。当用户要用少样本示例引导模型、做 In-context Learning、选 Few-shot 示例，或提… |
| 01-17 | `model-evaluation-metrics` | `skill-eval-metric-17` | 设计 AI 模型评估指标：自动指标（BLEU/ROUGE/精确率）与人工评估。当用户要设计评估指标、做模型评估、Benchmark、自动/人工评估，或提到评估指… |
| 01-18 | `llm-application-architecture` | `skill-llm-app-18` | 设计 LLM 应用整体架构：服务化、扩展性、成本、可靠性。当用户要设计 LLM 应用架构、做系统设计、考虑扩展性/成本/可靠性，或提到 LLM 应用 / 架构设… |
| 01-19 | `ai-workflow-automation` | `skill-ai-workflow-19` | 设计 AI 工作流自动化：Pipeline、DAG、任务调度。当用户要搭 AI 工作流、做 Pipeline 编排、定时任务、用 n8n/Dify/扣子，或提到… |
| 01-20 | `prompt-security-defense` | `skill-prompt-security-20` | 防护提示词注入与越狱：输入清洗、系统提示隔离、内容过滤。当用户要防 Prompt Injection / Jailbreak、做提示词安全防护、输入校验，或提到… |
| 01-21 | `model-deployment-strategy` | `skill-model-deploy-21` | 模型部署与推理优化：vLLM/TGI、量化、ONNX/TensorRT。当用户要部署模型上线、优化推理、做量化/加速，或提到部署 / 推理优化 / vLLM /… |
| 01-22 | `ai-product-spec-writing` | `skill-ai-product-spec-22` | 撰写 AI 产品技术规格文档（TRD）：能力定义、评估指标、风险。当用户要写 AI 产品技术文档、TRD、技术规格、定义 AI 能力边界，或提到技术规格 / T… |

## 组合使用

- 技能按需独立加载，agent 根据任务自动选择。
- 同领域内多个技能可串联（如先调研→再设计→再评估）。
- 跨领域组合见顶层 `catalog.md`。

---

*符合 [kealin-skills v2 包规范](../../docs/SKILL-PACKAGE-SPEC.md)*