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
| 01-04 | `agent-architecture-design` | `skill-agent-design-04` | 设计 AI Agent（智能体）的整体架构：规划、记忆、工具调用、反思循环、终止条件。当用户要设计 Agent / 智能体 / 多智能体系统，或提到 ReAct… |
| 01-05 | `agent-tool-orchestration` | `skill-agent-tool-05` | 为 AI Agent 设计与实现工具（Tools）：工具定义、参数 Schema、选择准确率、错误处理。当用户要做 Agent 工具调用、写 Function … |
| 01-06 | `python-data-scripting` | `skill-python-data-06` | 用 Python（Pandas）编写数据处理与清洗脚本：探查、清洗、转换、聚合、导出。当用户要做数据清洗、数据转换、Excel/CSV 处理、Pandas 脚本… |
| 01-07 | `dataset-construction` | `skill-dataset-build-07` | 为模型训练/评估批量构建数据集：采集、标注、格式化、质量校验、切分。当用户要构建训练数据集、做数据标注、生成 SFT 数据、整理评测集，或提到数据集 / 训练数… |
| 01-08 | `model-finetuning-design` | `skill-model-finetune-08` | 设计模型微调方案：SFT、LoRA/QLoRA、全参数微调选型与超参。当用户要微调模型、做 Fine-tune、LoRA、QLoRA、SFT，或提到模型微调 /… |
| 01-09 | `prompt-iteration-optimization` | `skill-prompt-iterate-09` | 系统化迭代优化提示词：评测集、版本对比、失败模式归因。当用户要调 Prompt、优化提示词效果、做 Prompt 迭代、对比 Prompt 版本，或提到提示词调… |
| 01-10 | `ai-code-review` | `skill-code-review-10` | 用 AI 辅助代码审查：分类审查、误报控制、严重度分级、人工复核。当用户要做 AI 代码审查、用 AI review 代码、写审查 Prompt，或提到代码审查… |
| 01-11 | `api-interface-design` | `skill-api-design-11` | 设计 RESTful API：资源建模、URL/方法、状态码、分页、错误格式、版本、OpenAPI 文档。当用户要设计 API、写接口规范、做 RESTful … |
| 01-12 | `mcp-server-development` | `skill-mcp-server-12` | 开发 MCP（Model Context Protocol）服务器：工具(tools)、资源(resources)、传输(stdio/SSE/HTTP)、错误处… |
| 01-13 | `vector-database-selection` | `skill-vector-db-13` | 向量数据库选型与使用：Chroma/Milvus/Qdrant/Pinecone/PG-Vector/Weaviate。当用户要选向量库、搭建向量检索、对比向量… |
| 01-14 | `embedding-model-selection` | `skill-embedding-14` | 选择与应用 Embedding 模型：文本向量化、多语言、领域适配、维度成本权衡。当用户要选 Embedding 模型、做文本向量化、语义编码，或提到 Embe… |
| 01-15 | `chain-of-thought-prompting` | `skill-chain-of-thought-15` | 设计思维链（CoT）提示：分步推理、Self-Consistency、推理可验证。当任务需要模型分步推理（数学/逻辑/多步决策/规划），或提到思维链 / CoT… |
| 01-16 | `few-shot-prompting` | `skill-few-shot-16` | 设计 Few-shot 提示：示例选择、数量、多样性、格式一致性。当用户要用少样本示例引导模型、做 In-context Learning、选 Few-shot… |
| 01-17 | `model-evaluation-metrics` | `skill-eval-metric-17` | 设计 AI 模型评估方案：自动指标（BLEU/ROUGE/F1/Recall@k）与人工评估、LLM-as-judge。当用户要设计评估指标、做模型评估、建 B… |
| 01-18 | `llm-application-architecture` | `skill-llm-app-18` | 设计 LLM 应用整体架构：服务化、扩展性、成本、可靠性、可观测。当用户要设计 LLM 应用架构、做系统设计、考虑扩展性/成本/可靠性，或提到 LLM 应用 /… |
| 01-19 | `ai-workflow-automation` | `skill-ai-workflow-19` | 设计 AI 工作流自动化：Pipeline、DAG、节点编排、任务调度。当用户要搭 AI 工作流、做 Pipeline 编排、定时任务、用 n8n/Dify/扣… |
| 01-20 | `prompt-security-defense` | `skill-prompt-security-20` | 防护提示词注入与越狱：输入清洗、系统提示隔离、输出过滤、权限最小化。当用户要防 Prompt Injection / Jailbreak、做提示词安全防护、输入… |
| 01-21 | `model-deployment-strategy` | `skill-model-deploy-21` | 模型部署与推理优化：vLLM/TGI/TensorRT、量化（INT8/AWQ/GPTQ）、ONNX、批处理与 KV 缓存、灰度回滚。当用户要部署模型上线、优化… |
| 01-22 | `ai-product-spec-writing` | `skill-ai-product-spec-22` | 撰写 AI 产品技术规格文档（TRD）：能力定义、评估指标、失败模式、风险成本。当用户要写 AI 产品技术文档、TRD、技术规格、定义 AI 能力边界，或提到技… |

## 组合使用

- 技能按需独立加载，agent 根据任务自动选择。
- 同领域内多个技能可串联（如先调研→再设计→再评估）。
- 跨领域组合见顶层 `catalog.md`。

---

*符合 [kealin-skills v2 包规范](../../docs/SKILL-PACKAGE-SPEC.md)*