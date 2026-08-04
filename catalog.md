# 全技能总目录（v2）

> 共计 **302** 项技能，覆盖 **17** 大领域。
> 每个技能是符合 [Agent Skills 规范](docs/SKILL-PACKAGE-SPEC.md) 的自包含包（YAML frontmatter + examples/）。

## 领域总览

| 领域 | 名称 | 技能数 | 目录 |
|------|------|--------|------|
| 01-ai-engineering | AI 工程开发（Prompt·RAG·Agent·MCP） | 22 | `skills/01-ai-engineering/` |
| 02-product-design | 产品设计 & AI 求职（PRD·原型·竞品·调研） | 18 | `skills/02-product-design/` |
| 03-content-media | 内容创作 & 自媒体（短视频·小红书·公众号） | 20 | `skills/03-content-media/` |
| 04-economy-academy | 经济学学术研究（统计·宏观·微观·计量） | 15 | `skills/04-economy-academy/` |
| 05-humanity-study | 人文社科（哲学·社会学·政治学） | 15 | `skills/05-humanity-study/` |
| 06-student-tools | 通用学生学习工具（笔记·导图·备考·论文） | 10 | `skills/06-student-tools/` |
| 07-fitness-health | 健身减脂 & 健康（减脂·训练·饮食·睡眠） | 8 | `skills/07-fitness-health/` |
| 08-internet-pm | 互联网产品经理（需求·增长·商业化） | 18 | `skills/08-internet-pm/` |
| 09-ai-companion | AI 陪伴与角色扮演（情感·人设·记忆·对话） | 50 | `skills/09-ai-companion/` |
| 10-ai-video | AI 视频创作（脚本·生成·剪辑·分发） | 18 | `skills/10-ai-video/` |
| 11-ai-coding | AI 编程助手（生成·调试·重构·测试） | 18 | `skills/11-ai-coding/` |
| 12-ai-music | AI 音乐与音频（作词·生成·混音·配音） | 15 | `skills/12-ai-music/` |
| 13-ai-automation | AI 自动化工作流（n8n·Dify·Coze·编排） | 16 | `skills/13-ai-automation/` |
| 14-ai-ecommerce | AI 电商营销（选品·文案·投放·客服） | 15 | `skills/14-ai-ecommerce/` |
| 15-ai-education | AI 教育学习（学习路径·自适应·诊断） | 15 | `skills/15-ai-education/` |
| 16-ai-legal | AI 法律与合规（合同·法规·知产·合规） | 14 | `skills/16-ai-legal/` |
| 17-ai-multimodal | AI 多模态 & Agent（视觉·音频·Agent 平台） | 15 | `skills/17-ai-multimodal/` |
| **合计** | | **302** | |

## 跨领域推荐组合

- **AI 应用开发**：`rag-foundation` → `agent-architecture-design` → `llm-application-architecture` → `model-deployment-strategy`
- **内容创作闭环**：`topic-selection` → `short-video-script` → `xiaohongshu-copywriting` → `content-audit`
- **电商运营**：`product-selection-analysis` → `product-copywriting` → `ad-optimization` → `review-analysis-management`
- **产品 0→1**：`user-research` → `prd-writing` → `prototype-design` → `ab-testing` → `data-metric-system`
- **求职链路**：`career-planning` → `resume-writing` → `interview-prep`
- **学术研究**：`literature-review` → `econometric-methods` → `economics-paper-writing` → `thesis-defense`

---

## 01-ai-engineering · AI 工程开发（22 项）

> 领域详情见 [`skills/01-ai-engineering/README.md`](skills/01-ai-engineering/README.md)

| 编号 | name | 目录 | 何时使用 |
|------|------|------|----------|
| 01-01 | `prompt-engineering-foundation` | `skill-prompt-engineering-01` | 设计与优化 AI 系统提示词（System Prompt）。当用户要搭建角色设定、约束输出格式、写 Few-shot 示例、做提示词工程、调试模型输出不稳定、或提到 System … |
| 01-02 | `rag-foundation` | `skill-rag-basic-02` | 搭建基础检索增强生成（RAG）问答系统。当用户要做知识库问答、文档问答、检索增强、向量检索，或提到 RAG / 知识库 / 文档问答 / Embedding 检索时使用。覆盖文档清… |
| 01-03 | `rag-advanced-retrieval` | `skill-rag-advanced-03` | 优化 RAG 的检索环节：混合检索、重排序、查询改写、HyDE、多路召回。当基础 RAG（rag-foundation）召回准确率不够、要做高级混合检索、重排序 Re-rankin… |
| 01-04 | `agent-architecture-design` | `skill-agent-design-04` | 设计 AI Agent（智能体）的整体架构：规划、记忆、工具调用、反思循环、终止条件。当用户要设计 Agent / 智能体 / 多智能体系统，或提到 ReAct / Plannin… |
| 01-05 | `agent-tool-orchestration` | `skill-agent-tool-05` | 为 AI Agent 设计与实现工具（Tools）：工具定义、参数 Schema、选择准确率、错误处理。当用户要做 Agent 工具调用、写 Function Calling、定义… |
| 01-06 | `python-data-scripting` | `skill-python-data-06` | 用 Python（Pandas）编写数据处理与清洗脚本：探查、清洗、转换、聚合、导出。当用户要做数据清洗、数据转换、Excel/CSV 处理、Pandas 脚本、ETL 预处理，或… |
| 01-07 | `dataset-construction` | `skill-dataset-build-07` | 为模型训练/评估批量构建数据集：采集、标注、格式化、质量校验、切分。当用户要构建训练数据集、做数据标注、生成 SFT 数据、整理评测集，或提到数据集 / 训练数据 / 标注 / 数… |
| 01-08 | `model-finetuning-design` | `skill-model-finetune-08` | 设计模型微调方案：SFT、LoRA/QLoRA、全参数微调选型与超参。当用户要微调模型、做 Fine-tune、LoRA、QLoRA、SFT，或提到模型微调 / 训练方案 / 适配… |
| 01-09 | `prompt-iteration-optimization` | `skill-prompt-iterate-09` | 系统化迭代优化提示词：评测集、版本对比、失败模式归因。当用户要调 Prompt、优化提示词效果、做 Prompt 迭代、对比 Prompt 版本，或提到提示词调优 / Prompt… |
| 01-10 | `ai-code-review` | `skill-code-review-10` | 用 AI 辅助代码审查：分类审查、误报控制、严重度分级、人工复核。当用户要做 AI 代码审查、用 AI review 代码、写审查 Prompt，或提到代码审查 / code re… |
| 01-11 | `api-interface-design` | `skill-api-design-11` | 设计 RESTful API：资源建模、URL/方法、状态码、分页、错误格式、版本、OpenAPI 文档。当用户要设计 API、写接口规范、做 RESTful 设计、出 OpenA… |
| 01-12 | `mcp-server-development` | `skill-mcp-server-12` | 开发 MCP（Model Context Protocol）服务器：工具(tools)、资源(resources)、传输(stdio/SSE/HTTP)、错误处理。当用户要开发 M… |
| 01-13 | `vector-database-selection` | `skill-vector-db-13` | 向量数据库选型与使用：Chroma/Milvus/Qdrant/Pinecone/PG-Vector/Weaviate。当用户要选向量库、搭建向量检索、对比向量数据库，或提到向量数… |
| 01-14 | `embedding-model-selection` | `skill-embedding-14` | 选择与应用 Embedding 模型：文本向量化、多语言、领域适配、维度成本权衡。当用户要选 Embedding 模型、做文本向量化、语义编码，或提到 Embedding / 向量… |
| 01-15 | `chain-of-thought-prompting` | `skill-chain-of-thought-15` | 设计思维链（CoT）提示：分步推理、Self-Consistency、推理可验证。当任务需要模型分步推理（数学/逻辑/多步决策/规划），或提到思维链 / CoT / 推理链 / 分… |
| 01-16 | `few-shot-prompting` | `skill-few-shot-16` | 设计 Few-shot 提示：示例选择、数量、多样性、格式一致性。当用户要用少样本示例引导模型、做 In-context Learning、选 Few-shot 示例，或提到 Fe… |
| 01-17 | `model-evaluation-metrics` | `skill-eval-metric-17` | 设计 AI 模型评估方案：自动指标（BLEU/ROUGE/F1/Recall@k）与人工评估、LLM-as-judge。当用户要设计评估指标、做模型评估、建 Benchmark、自… |
| 01-18 | `llm-application-architecture` | `skill-llm-app-18` | 设计 LLM 应用整体架构：服务化、扩展性、成本、可靠性、可观测。当用户要设计 LLM 应用架构、做系统设计、考虑扩展性/成本/可靠性，或提到 LLM 应用 / 架构设计 / 系统… |
| 01-19 | `ai-workflow-automation` | `skill-ai-workflow-19` | 设计 AI 工作流自动化：Pipeline、DAG、节点编排、任务调度。当用户要搭 AI 工作流、做 Pipeline 编排、定时任务、用 n8n/Dify/扣子/Airflow/… |
| 01-20 | `prompt-security-defense` | `skill-prompt-security-20` | 防护提示词注入与越狱：输入清洗、系统提示隔离、输出过滤、权限最小化。当用户要防 Prompt Injection / Jailbreak、做提示词安全防护、输入校验、工具权限控制，… |
| 01-21 | `model-deployment-strategy` | `skill-model-deploy-21` | 模型部署与推理优化：vLLM/TGI/TensorRT、量化（INT8/AWQ/GPTQ）、ONNX、批处理与 KV 缓存、灰度回滚。当用户要部署模型上线、优化推理、做量化/加速，… |
| 01-22 | `ai-product-spec-writing` | `skill-ai-product-spec-22` | 撰写 AI 产品技术规格文档（TRD）：能力定义、评估指标、失败模式、风险成本。当用户要写 AI 产品技术文档、TRD、技术规格、定义 AI 能力边界，或提到技术规格 / TRD … |

## 02-product-design · 产品设计 & AI 求职（18 项）

> 领域详情见 [`skills/02-product-design/README.md`](skills/02-product-design/README.md)

| 编号 | name | 目录 | 何时使用 |
|------|------|------|----------|
| 02-01 | `prd-writing` | `skill-prd-write-01` | 撰写产品需求文档（PRD）。当用户要写 PRD、需求文档、功能规格、验收标准、用户故事，或把模糊业务需求转成开发可执行的规格时使用。覆盖背景目标-用户故事-功能规格-验收标准-排期… |
| 02-02 | `prototype-design` | `skill-prototype-02` | 设计产品原型与交互流程方案。当用户要画原型、线框图、低保真/高保真设计、设计交互流程、页面跳转逻辑、描述用户体验路径时使用。覆盖信息架构、核心流程线框、状态流转、空状态/错误态设计… |
| 02-03 | `competitor-analysis` | `skill-competitor-03` | 做竞品分析。当用户要分析竞品、对比产品功能、做竞品调研、SWOT 分析、找差异化机会、对比定价与体验时使用。覆盖竞品筛选（直接/间接/潜在）、多维对比矩阵、SWOT、可执行差异化建… |
| 02-04 | `user-research` | `skill-user-research-04` | 设计用户调研方案。当用户要做用户访谈、问卷调研、可用性测试、构建用户画像、用户旅程地图、需求挖掘时使用。覆盖调研目标定义、定性/定量方法选择、对象筛选、访谈提纲与问卷设计、数据分析… |
| 02-05 | `market-analysis` | `skill-market-analysis-05` | 做市场分析。当用户要分析市场规模、市场进入、TAM/SAM/SOM、PEST 宏观环境、波特五力、行业竞争格局、评估进入某市场机会时使用。覆盖市场分层、竞争结构、进入壁垒。不负责竞… |
| 02-06 | `product-strategy` | `skill-product-strategy-06` | 制定产品战略。当用户要做产品战略规划、定义产品定位、设定北极星指标、写 OKR、规划增长飞轮、做产品方向决策时使用。覆盖定位公式、North Star Metric、OKR、RIC… |
| 02-07 | `ai-product-design` | `skill-ai-product-07` | 设计 AI 产品方案。当用户要做 AI 产品设计、AI 功能规划、AI 能力评估、智能化方案设计、AI 技术选型可行性评估时使用。覆盖需求-AI 能力匹配、数据依赖评估、AI 交互… |
| 02-08 | `resume-writing` | `skill-resume-write-08` | 优化与撰写求职简历。当用户要改简历、写简历、优化经历描述、做 ATS 关键词匹配、针对岗位定制简历时使用。覆盖 STAR 经历重写、量化成果、JD 关键词匹配、格式与长度规范。不负… |
| 02-09 | `interview-prep` | `skill-interview-prep-09` | 做求职面试准备。当用户要准备面试、模拟行为面试、写自我介绍、准备 STAR 故事库、准备技术/产品面试题、准备反问问题时使用。覆盖岗位研究、自我介绍三版本、STAR 故事库、技术面… |
| 02-10 | `career-planning` | `skill-career-plan-10` | 制定职业发展规划。当用户要做职业规划、职业转型评估、技能差距分析、职业路径选择、设定职业里程碑与行动计划时使用。覆盖自我评估、市场分析、多路径规划、量化里程碑、月度行动计划。不负责… |
| 02-11 | `prd-review` | `skill-prd-review-11` | 评审 PRD 质量。当用户要评审 PRD、做需求评审自查、检查 PRD 完整性一致性可执行性、发现 PRD 遗漏与矛盾、出具评审意见时使用。覆盖完整性/一致性/可执行性/风险四维检… |
| 02-12 | `data-metric-system` | `skill-data-metric-12` | 设计数据指标体系。当用户要定北极星指标、搭 AARRR 漏斗、设计数据看板、做埋点方案、定业务指标、做数据驱动决策时使用。覆盖北极星指标选择、AARRR 漏斗、辅助诊断指标、看板设… |
| 02-13 | `ab-testing` | `skill-ab-test-13` | 设计 A/B 测试实验方案。当用户要做 A/B 测试、实验设计、定实验假设与指标、算样本量与统计功效、做实验结论分析时使用。覆盖假设设定、主指标+护栏指标、统计功效与样本量计算、分… |
| 02-14 | `user-story-writing` | `skill-user-story-14` | 编写敏捷用户故事。当用户要写用户故事、拆需求为故事、写验收标准、估算故事点、做 Sprint 规划优先级时使用。覆盖角色定义、作为-想要-以便格式、INVEST 自检、Given/… |
| 02-15 | `product-roadmap` | `skill-product-roadmap-15` | 制定产品路线图。当用户要做产品路线图、季度规划、功能优先级排序、需求池管理、Now/Next/Later 规划时使用。覆盖需求池整理、RICE 优先级评分、季度时间规划、依赖关系管… |
| 02-16 | `industry-research` | `skill-industry-research-16` | 做行业深度调研报告。当用户要调研某个行业、做行业研究、分析产业链、竞争格局、市场规模、行业趋势与机会时使用。覆盖行业界定、TAM/SAM/SOM、产业链上下游、竞争集中度、趋势与风… |
| 02-17 | `business-model` | `skill-biz-model-17` | 设计商业模式。当用户要做商业模式画布、精益画布、设计盈利模式、定价策略、算单位经济模型（CAC/LTV）、评估盈亏平衡时使用。覆盖价值主张、客户细分、收入模式、成本结构、单位经济模… |
| 02-18 | `product-launch` | `skill-product-launch-18` | 制定产品上线发布方案。当用户要做上线方案、发布计划、灰度发布策略、回滚方案、上线检查清单、发布值班安排时使用。覆盖上线范围、发布策略（全量/灰度/金丝雀/蓝绿）、检查清单、回滚预案… |

## 03-content-media · 内容创作 & 自媒体（20 项）

> 领域详情见 [`skills/03-content-media/README.md`](skills/03-content-media/README.md)

| 编号 | name | 目录 | 何时使用 |
|------|------|------|----------|
| 03-01 | `short-video-script` | `skill-short-video-script-01` | 撰写抖音/快手/视频号等平台的短视频脚本。当用户要做短视频、写分镜、设计开头钩子、优化完播率、制作带货/知识/剧情类视频脚本，或提到短视频、分镜、节奏、完播率、钩子、CTA、前3秒… |
| 03-02 | `xiaohongshu-copywriting` | `skill-xiaohongshu-02` | 撰写小红书图文/视频笔记，含选题、标题、正文、封面文案、标签与互动引导。当用户要做小红书内容、写小红书笔记、优化小红书标题或封面，或提到小红书、种草笔记、薯条、爆款笔记、小红书 S… |
| 03-03 | `wechat-article-writing` | `skill-wechat-article-03` | 撰写微信公众号长文，含选题、结构、标题、开头钩子、排版建议与引导关注。当用户要写公众号文章、推文、长图文，或提到公众号、订阅号、阅读量、在看、引导关注、公众号排版、服务号时使用。覆… |
| 03-04 | `topic-selection` | `skill-topic-selection-04` | 为自媒体/内容创作做选题策划，生成可执行的选题清单与选题矩阵。当用户要做选题、找灵感、规划内容主题，或提到选题、选题库、内容选题、爆款选题、选题方向、内容灵感枯竭、选题排期时使用。… |
| 03-05 | `headline-writing` | `skill-headline-write-05` | 为图文/视频/笔记撰写与优化标题（爆款标题）。当用户要写标题、优化标题、起标题、测标题，或提到标题、爆款标题、点击率、标题党、A/B 测试标题、封面标题、标题公式时使用。覆盖标题公… |
| 03-06 | `content-calendar` | `skill-content-calendar-06` | 规划自媒体内容发布日历与内容矩阵，协调多平台节奏与节日热点。当用户要做内容排期、发布计划、内容日历、内容矩阵，或提到排期、发布频率、内容规划、节日营销、热点响应、内容节奏时使用。覆… |
| 03-07 | `traffic-analysis` | `skill-traffic-analysis-07` | 分析自媒体账号流量数据并给优化建议（完播率、互动率、转化率、涨粉来源等）。当用户要做数据分析、流量复盘、账号诊断、内容数据优化，或提到流量分析、数据复盘、完播率、互动率、涨粉、转化… |
| 03-08 | `image-text-layout` | `skill-image-text-layout-08` | 为公众号/小红书/知乎等内容设计图文排版方案（配色、字体、层级、配图节奏、多平台适配）。当用户要做图文排版、美化文章、设计排版风格，或提到排版、配色、字号、行距、配图、视觉层次、秀… |
| 03-09 | `ip-building` | `skill-ip-build-09` | 打造个人 IP / 自媒体人设定位（人设标签、内容主线、差异化、成长路径）。当用户要做个人 IP、人设定位、个人品牌、账号定位，或提到个人 IP、人设、个人品牌、账号定位、差异化、… |
| 03-10 | `marketing-copywriting` | `skill-copywriting-10` | 撰写营销/转化文案（卖点提炼、AIDA/PAS 结构、CTA 设计）。当用户要写营销文案、广告文案、卖货文案、转化文案，或提到营销文案、广告文案、卖点提炼、转化、AIDA、PAS、… |
| 03-11 | `storytelling-script` | `skill-script-storytelling-11` | 创作故事类脚本（品牌故事/用户故事/创始人故事/宣传片叙事）。当用户要写故事脚本、叙事脚本、品牌故事、宣传片脚本，或提到故事、叙事、编剧、冲突、三幕式、英雄之旅、故事弧线、品牌故事… |
| 03-12 | `live-stream-script` | `skill-live-stream-script-12` | 撰写直播脚本（带货/知识/活动直播的流程、话术、节奏）。当用户要做直播脚本、直播话术、直播流程，或提到直播、带货直播、直播话术、直播流程、直播脚本、主播话术、憋单、逼单、场控时使用… |
| 03-13 | `community-ops` | `skill-community-ops-13` | 私域社群运营策划（社群定位、入群流程、促活机制、转化路径）。当用户要做社群运营、私域运营、粉丝群、社群促活，或提到社群、私域、社群运营、粉丝群、促活、裂变、社群转化、群规、入群欢迎… |
| 03-14 | `brand-voice` | `skill-brand-voice-14` | 定义品牌内容调性与语言风格指南（语气、词汇、口头禅、禁区）。当用户要做品牌调性、内容风格、品牌语气、风格指南，或提到品牌调性、品牌声音、内容风格、语气指南、品牌话术、风格指南、口头… |
| 03-15 | `content-repurpose` | `skill-content-repurpose-15` | 将一条内容改编为多平台多形式版本（一鱼多吃）。当用户要把公众号改小红书、视频改图文、直播改短视频，或提到内容改编、一鱼多吃、多平台分发、内容复用、跨平台改编、内容矩阵化时使用。覆盖… |
| 03-16 | `seo-content` | `skill-seo-content-16` | 撰写与优化搜索引擎友好的内容（关键词布局、内容结构、Title/Description）。当用户要做 SEO 内容、关键词优化、搜索排名，或提到 SEO、搜索引擎、关键词、排名、收… |
| 03-17 | `email-marketing` | `skill-email-marketing-17` | 撰写营销邮件（EDM：主题行、正文、CTA、A/B 测试）。当用户要写营销邮件、EDM、邮件营销、订阅邮件、转化邮件，或提到邮件营销、EDM、营销邮件、主题行、打开率、点击率、退订… |
| 03-18 | `press-release` | `skill-press-release-18` | 撰写新闻通稿/公关稿（产品发布、融资、活动、企业动态）。当用户要写新闻稿、通稿、公关稿、发布会稿件，或提到新闻稿、通稿、公关稿、新闻通稿、产品发布稿、融资稿、媒体邀约稿、公关声明时… |
| 03-19 | `podcast-script` | `skill-podcast-script-19` | 撰写播客/音频节目脚本（选题、大纲、口播稿、嘉宾提纲）。当用户要做播客、音频节目、口播稿，或提到播客、podcast、音频节目、口播稿、播客大纲、嘉宾访谈提纲、播客脚本、节目run… |
| 03-20 | `content-audit` | `skill-content-audit-20` | 对已有内容库做审计，输出分类、问题与优化方案（保留/优化/重写/删除）。当用户要做内容审计、内容盘点、内容优化、历史内容清理，或提到内容审计、内容盘点、内容清理、历史内容优化、内容… |

## 04-economy-academy · 经济学学术研究（15 项）

> 领域详情见 [`skills/04-economy-academy/README.md`](skills/04-economy-academy/README.md)

| 编号 | name | 目录 | 何时使用 |
|------|------|------|----------|
| 04-01 | `statistics-exercises` | `skill-stat-practice-01` | 解答和讲解统计学题目（描述统计、概率、参数估计、假设检验、回归分析）。当用户要练习统计推断题目、刷统计学考研真题、理解 Z/t/卡方/F 检验、计算置信区间与 p 值、辨析单双尾检… |
| 04-02 | `economics-paper-writing` | `skill-paper-write-02` | 撰写与打磨经济学学术论文（选题、文献综述、实证设计、结果解读、讨论）。当用户要写经济学学位论文或期刊投稿论文、设计实证识别策略、组织 Introduction 与 Literatu… |
| 04-03 | `macroeconomic-analysis` | `skill-macro-analysis-03` | 解读宏观经济形势、分析经济指标、研判政策走向。当用户要分析 GDP/CPI/PMI/就业、解读货币政策（利率、准备金率、M2）与财政政策、判断经济周期阶段、或提到宏观经济/通胀/利… |
| 04-04 | `microeconomic-analysis` | `skill-micro-analysis-04` | 分析微观经济现象与解答微观经济学题目（供需、弹性、消费者/生产者行为、市场结构、博弈论、福利分析）。当用户要做供需均衡与弹性计算、分析完全竞争/垄断/寡头的定价与产量、用博弈论求纳… |
| 04-05 | `economic-forecasting` | `skill-data-derive-05` | 对经济指标做趋势外推、时间序列建模与情景预测。当用户要预测 GDP/CPI/PMI、做时间序列分解与 ARIMA/VAR 建模、构建先行指标信号、或提到数据推演/预测/趋势外推/情… |
| 04-06 | `economic-research-report` | `skill-econ-report-06` | 撰写宏观经济分析报告、行业形势研判报告、政策效应评估报告与季度/年度经济展望。当用户要写券商宏观月报、行业研报、政策研判报告、经济形势分析、或提到经济报告/研判/形势分析/数据解读… |
| 04-07 | `macroeconomic-models` | `skill-econ-model-07` | 解读、推导与应用宏观经济学核心模型（IS-LM、AD-AS、Solow 增长模型、凯恩斯交叉、蒙代尔-弗莱明、菲利普斯曲线）。当用户要推导模型、用模型分析财政/货币政策效应、比较模… |
| 04-08 | `policy-impact-analysis` | `skill-policy-analysis-08` | 分析经济政策（货币、财政、产业、贸易政策）的传导机制、效应评估与政策组合。当用户要评估降准降息/财政扩张/产业政策的效果、分析政策传导路径与时滞、做反事实与政策模拟、或提到政策分析… |
| 04-09 | `financial-statement-analysis` | `skill-fin-statement-09` | 分析企业财务报表（利润表、资产负债表、现金流量表）、计算财务指标、做杜邦分解与估值。当用户要解读上市公司三表、计算偿债/盈利/营运/成长能力指标、做杜邦分析、用 P/E/P/B/D… |
| 04-10 | `econometric-methods` | `skill-econometrics-10` | 经济学实证研究中的计量方法选择、模型设定、假设检验与结果解读（OLS、面板固定/随机效应、DID、RDD、IV/2SLS、多重共线性、异方差、自相关）。当用户要选计量模型、处理内生… |
| 04-11 | `economics-literature-review` | `skill-econ-literature-11` | 系统梳理经济学领域已有文献、归纳研究脉络、识别研究空白。当用户要写学位论文的文献综述章节、课题申报的研究现状梳理、期刊论文引言的文献回顾、或提到文献综述/文献回顾/研究脉络/研究空… |
| 04-12 | `economics-presentation` | `skill-econ-presentation-12` | 设计与组织经济学相关的演示文稿（学术会议报告、学位论文答辩、课题汇报、政策建议展示）。当用户要做经济学答辩/会议报告 PPT、设计数据可视化图表、组织学术演示逻辑、或提到演示文稿/… |
| 04-13 | `economics-glossary` | `skill-econ-glossary-13` | 查询、整理与英中对照解释经济学专业术语。当用户要查经济学术语定义、做英中术语对照、辨析易混概念、或提到术语表/经济学名词/专业词汇/概念解释/英中对照时使用。面向经济学学生、研究人… |
| 04-14 | `economics-case-study` | `skill-econ-case-study-14` | 用经济学理论分析真实经济事件、政策或企业行为案例。当用户要用供需/弹性/博弈论/外部性/制度经济学解释现实经济现象、评估政策（最低工资、碳税、地产调控）效果、分析企业定价或市场竞争… |
| 04-15 | `economics-exam-preparation` | `skill-econ-exam-prep-15` | 经济学考试的知识点梳理、重点提炼、真题解析与备考策略（经济学考研学硕/专硕、考博、中高级经济师、CFA 经济学、期末考试）。当用户要梳理微观/宏观/政经知识体系、汇总高频考点与公式… |

## 05-humanity-study · 人文社科（15 项）

> 领域详情见 [`skills/05-humanity-study/README.md`](skills/05-humanity-study/README.md)

| 编号 | name | 目录 | 何时使用 |
|------|------|------|----------|
| 05-01 | `philosophy-text-interpretation` | `skill-philo-text-01` | 深度解读哲学经典文本，重构论证结构、澄清核心概念、还原思想史语境。当用户需要分析柏拉图、康德、黑格尔、海德格尔、维特根斯坦等哲学家的原著，完成概念分析、论证重构、诠释学解读，或撰写… |
| 05-02 | `sociology-survey-design` | `skill-soci-survey-02` | 设计社会学定量调查研究，包括问卷设计、抽样方案、变量操作化、信效度评估。当用户需要设计问卷调查、做抽样、把抽象概念转化为可测量变量、评估问卷信度效度，或撰写社会调查方案时使用。覆盖… |
| 05-03 | `political-theory-framework` | `skill-polit-theory-03` | 运用政治学理论框架分析权力、国家、正义、民主、权威等政治概念与制度。当用户需要梳理政治思想史脉络、运用自由主义/共和主义/社群主义/马克思主义等理论流派分析政治现象，或撰写政治学理… |
| 05-04 | `critical-academic-writing` | `skill-critical-write-04` | 撰写人文社科学术评论与批判性分析文章，训练以论证为核心、证据为支撑的学术写作。当用户需要写书评、文献批评、思想评论、论辩性文章，或想提升学术写作的论证密度与批判深度时使用。覆盖论点… |
| 05-05 | `humanities-reading-list` | `skill-book-list-05` | 为人文社科学子与研究者定制分层阅读书单，按学科地图组织经典与前沿文献、设计阅读顺序、标注难度与译本。当用户要"推荐书单""该读哪些书""入门某学科"时使用，覆盖哲学/社会学/政治学… |
| 05-06 | `philosophy-thinking-training` | `skill-philo-think-06` | 训练哲学思维方法——苏格拉底式追问、概念分析、论证检验、辩证推理、思想实验。当用户想训练批判性思维、学习逻辑谬误识别、做概念澄清、运用正反合辩证分析、构造思想实验，或准备哲学研讨/… |
| 05-07 | `sociology-case-study` | `skill-soci-case-07` | 设计与执行社会学定性案例研究，包括田野调查、深度访谈、参与观察、民族志写作。当用户需要做个案研究、田野调查、访谈设计、民族志分析，或撰写质性研究报告时使用。覆盖案例选择、访谈提纲、… |
| 05-08 | `political-system-comparison` | `skill-polit-compare-08` | 横向比较不同国家/地区的政治制度结构——政体类型、选举制度、政党体系、央地关系、司法审查。当用户需要比较总统制与议会制、多数制与比例代表制、单一制与联邦制，或分析某国政治制度的运作… |
| 05-09 | `academic-paper-writing` | `skill-academic-write-09` | 撰写人文社科学术论文，组织引言-文献综述-论证-结论的完整结构，规范引用与学术语体。当用户需要写学位论文、期刊论文、课程论文，或系统学习人文学科论文的论证结构、引用格式（芝加哥/M… |
| 05-10 | `literature-review-writing` | `skill-literature-review-10` | 撰写系统性文献综述，按主题组织研究脉络、识别研究空白、评估文献质量。当用户需要写学位论文的综述章节、独立的综述论文、研究计划书的文献部分，或学习叙述性/系统性/范围/批判性综述的方… |
| 05-11 | `ethics-analysis` | `skill-ethics-analysis-11` | 运用规范伦理学理论框架分析道德困境与伦理议题。当用户需要用功利主义、义务论、美德伦理、关怀伦理等框架分析电车难题、生命伦理、商业伦理、环境伦理等议题，或撰写伦理学论文时使用。覆盖框… |
| 05-12 | `historical-context-analysis` | `skill-history-context-12` | 还原历史事件的语境与因果脉络，做长时段、结构性与偶然性分析。当用户需要分析历史事件的背景、成因、影响，做历史比较、长时段（longue durée）分析，或撰写历史学论文时使用。覆… |
| 05-13 | `social-science-statistics` | `skill-social-stat-13` | 运用社会科学统计方法分析定量数据，包括描述统计、推断检验、回归与降维。当用户需要做数据描述、t 检验/卡方/方差分析、相关与回归、信效度统计（Cronbach's α、因子分析）、… |
| 05-14 | `humanities-presentation` | `skill-humanities-present-14` | 把人文社科研究成果转化为清晰的学术演示（PPT/演讲），设计论证可视化与口头陈述。当用户需要做课程报告、学术会议演讲、读书报告、研讨发言，或设计学术 PPT 结构时使用。覆盖论证结… |
| 05-15 | `thesis-defense-preparation` | `skill-thesis-defense-15` | 准备学位论文答辩——设计陈述结构、制作答辩 PPT、预判并准备问答、演练时间控制。当用户需要准备本科/硕士/博士论文答辩、设计答辩陈述、预判评委提问、做模拟答辩时使用。覆盖陈述结构… |

## 06-student-tools · 通用学生学习工具（10 项）

> 领域详情见 [`skills/06-student-tools/README.md`](skills/06-student-tools/README.md)

| 编号 | name | 目录 | 何时使用 |
|------|------|------|----------|
| 06-01 | `note-organize` | `skill-note-organize-01` | 把课堂、教材、讲座的零散笔记整理为结构化、可检索、可复习的知识体系。当用户提到笔记整理、康奈尔笔记法、课堂笔记梳理、错题本、知识点归类、复习笔记、Zettelkasten、笔记体系… |
| 06-02 | `mindmap` | `skill-mindmap-02` | 把教材章节、课程、论文、复杂概念转化为层级清晰、逻辑可视的思维导图（文本大纲 + Mermaid 图）。当用户提到思维导图、脑图、知识结构图、概念图、章节梳理、mindmap、把这… |
| 06-03 | `exam-outline` | `skill-exam-outline-03` | 把厚教材/零散笔记压缩成精准的考前背诵大纲与考点清单。当用户提到考前冲刺、考点梳理、押题、背诵大纲、重点提炼、考前复习计划、画重点、高频考点时使用。覆盖高频考点识别、必背清单、默写… |
| 06-04 | `lit-summary` | `skill-lit-summary-04` | 把学术论文、专著、长文献提炼为结构化摘要与文献综述片段。当用户提到文献综述、论文摘要、literature review、读论文、文献梳理、研究综述、归纳多篇文献、开题报告文献部分… |
| 06-05 | `schedule-plan` | `skill-schedule-plan-05` | 把一门课/一个学期/一项大作业拆解为可执行的周计划与日程。当用户提到学习计划、复习排期、学期规划、时间表、备考日程、任务拆解、DDL 管理、每周学习安排时使用。覆盖目标拆解、时间块… |
| 06-06 | `study-plan` | `skill-study-plan-06` | 为一门课程、一项考试或一个学习目标制定长期(数周到数月)的系统性学习规划与策略。当用户提到学习规划、长期学习计划、考研规划、学期学习方案、备考策略、阶段目标、学习路线图时使用。覆盖… |
| 06-07 | `essay-check` | `skill-essay-check-07` | 帮助降低论文/课程作业的重复率并提升原创表达，同时坚守学术诚信底线。当用户提到论文查重、降重、重复率、改写、原创性、论文修改、turnitin、知网查重、学术写作改写时使用。覆盖重… |
| 06-08 | `vocab-build` | `skill-vocab-build-08` | 帮助学习者高效积累与长期记忆词汇(英语四六级/考研/雅思托福/专业术语)。当用户提到背单词、词汇积累、词根词缀、记忆法、间隔重复、Anki、考研词汇、雅思托福词汇、专业术语记忆时使… |
| 06-09 | `math-solve` | `skill-math-solve-09` | 讲解数学/物理/统计等理科题目的解题思路，重在"为什么这么解"而非只给答案。当用户提到解题、数学题、微积分、线代、概率统计、物理题、步骤讲解、错题分析、解题思路时使用。覆盖题型识别… |
| 06-10 | `presentation` | `skill-presentation-10` | 把课题/论文/读书报告转化为结构清晰、适合口头汇报的演示文稿(大纲+逐页要点+讲稿)。当用户提到做 PPT、课堂展示、答辩、汇报、演讲、presentation、汇报大纲、逐页讲稿… |

## 07-fitness-health · 健身减脂 & 健康（8 项）

> 领域详情见 [`skills/07-fitness-health/README.md`](skills/07-fitness-health/README.md)

| 编号 | name | 目录 | 何时使用 |
|------|------|------|----------|
| 07-01 | `skill-calorie-calc-01` | `skill-calorie-calc-01` | 根据身体数据与目标估算每日热量与宏量营养素(蛋白质/碳水/脂肪)摄入。当用户提到算热量、TDEE、基础代谢、BMR、热量缺口、热量盈余、减脂热量、增肌热量、宏量分配、卡路里计算时使… |
| 07-02 | `skill-training-plan-02` | `skill-training-plan-02` | 为不同水平训练者制定力量/增肌/体能训练计划(动作选择、组数次数、分化、周期化)。当用户提到训练计划、健身计划、增肌计划、力量训练、分化训练、推拉腿、上下肢、周期化、新手训练计划时… |
| 07-03 | `skill-diet-match-03` | `skill-diet-match-03` | 把热量与宏量目标转化为可执行的食物搭配与日常食谱建议。当用户提到食谱、饮食搭配、减脂餐、增肌餐、吃什么、膳食建议、食物替换、meal plan 时使用。覆盖食物分组、份量估算、偏好… |
| 07-04 | `skill-bodyfat-manage-04` | `skill-bodyfat-manage-04` | 评估体脂率、设定合理体脂目标、制定体脂管理(减脂/维持/增肌控脂)策略与监测方法。当用户提到体脂率、体脂管理、身体成分、减脂、体脂测量、体脂秤、增肌期体脂、身体重组时使用。覆盖测量… |
| 07-05 | `skill-workout-review-05` | `skill-workout-review-05` | 复盘训练数据(训练日志、力量进步、身体成分变化)诊断停滞原因并给调整方案。当用户提到训练复盘、进步停滞、力量瓶颈、训练量分析、减脂期训练表现、训练数据分析、为什么没进步时使用。覆盖… |
| 07-06 | `skill-injury-prevention-06` | `skill-injury-prevention-06` | 提供训练中常见伤病的预防、动作风险识别与急性处理的一般性建议。当用户提到运动损伤、训练受伤、膝盖疼、腰疼、肩伤、预防受伤、热身、动作风险、RICE 处理时使用。覆盖风险动作识别、热… |
| 07-07 | `skill-sleep-recovery-07` | `skill-sleep-recovery-07` | 改善睡眠质量与训练/学习后的恢复管理。当用户提到睡眠改善、失眠、入睡困难、睡眠质量、恢复、疲劳、昼夜节律、睡眠卫生、午睡、深度睡眠时使用。覆盖睡眠卫生、节律调整、训练/学习恢复策略… |
| 07-08 | `skill-mental-health-08` | `skill-mental-health-08` | 提供日常压力与情绪管理的一般性自我调节策略(放松、认知重构、习惯养成)。当用户提到压力大、焦虑、情绪管理、放松、减压、正念、心理调适、备考焦虑、心态调整时使用。重要且必须声明：本技… |

## 08-internet-pm · 互联网产品经理（18 项）

> 领域详情见 [`skills/08-internet-pm/README.md`](skills/08-internet-pm/README.md)

| 编号 | name | 目录 | 何时使用 |
|------|------|------|----------|
| 08-01 | `requirements-discovery` | `skill-pm-find-01` | 需求发现与验证（找）。当用户要从0到1发现真实用户需求、判断需求是否成立、做用户洞察、挖掘痛点、灰度验证需求真伪，或提到需求发现/小白理论/委托意愿/用户痛点/AI产品需求验证时使… |
| 08-02 | `competitor-positioning` | `skill-pm-compare-02` | 竞品策略与定位（比）。当用户要分析竞争格局、确定产品定位、找差异化生态位、做竞品策略、生态位分析，或提到竞品分析/产品定位/差异化/竞争格局/腾讯找比试方法论时使用。覆盖三层竞品扫… |
| 08-03 | `product-launch-iteration` | `skill-pm-execute-03` | 产品落地与迭代（试）。当用户要做MVP设计、灰度发布策略、产品迭代计划、上线方案、数据驱动迭代，或提到产品落地/迭代优化/小步快跑/MVP/灰度发布时使用。覆盖MVP四象限-灰度三… |
| 08-04 | `ai-product-economics` | `skill-ai-economics-04` | AI产品经济学分析。当用户要分析AI成本结构、Token经济学、选RAG还是微调、模型性价比选择、AI产品定价、算力成本、边际成本，或提到Token成本/AI定价/算力成本/模型选… |
| 08-05 | `ai-product-psychology` | `skill-ai-psychology-05` | AI产品心理学分析。当用户要分析用户对AI产品的信任、心智模型、认知偏差影响体验、设计信任建设、解释用户犹豫或放弃行为，或提到AI信任/用户体验/心智模型/认知偏差/信任建设/采纳… |
| 08-06 | `ai-product-sociology` | `skill-ai-sociology-06` | AI产品社会学分析。当用户要分析AI产品的群体效应、角色分工、社会影响、负外部性、公平性、数字鸿沟、偏见风险，或提到AI伦理/角色分工/社会影响/群体效应/生态位时使用。覆盖角色群… |
| 08-07 | `agent-architecture` | `skill-agent-arch-07` | Agent产品架构设计。当用户要设计AI Agent产品架构、拆解大脑/手脚/经验/策略四件套、选Agent规划模式（ReAct/Plan-Execute/Hierarchical… |
| 08-08 | `agent-human-collaboration` | `skill-agent-human-08` | Agent人机协作设计。当用户要设计用户与Agent的协作模式、控制点、透明度、渐进授权、回退机制，或提到Agent交互/人机协作/可控性/透明度/确认机制/可回退时使用。覆盖任务… |
| 08-09 | `agent-pricing` | `skill-agent-pricing-09` | Agent产品定价策略。当用户要为Agent/AI智能体产品定价、设计订阅或按任务计费、覆盖Token与工具调用成本、设防滥用机制，或提到Agent定价/智能体收费/按任务计费/效… |
| 08-10 | `aigc-content-supply` | `skill-content-supply-10` | AIGC内容供给弹性分析。当用户要评估AI对内容供给的产能提升、单篇成本变化、人均产能、设定AI内容质量底线、决定AI全自动还是辅助生产，或提到内容供给弹性/AIGC产能/内容产能… |
| 08-11 | `content-pm-transformation` | `skill-content-pm-11` | 内容产品经理AI转型。当用户是内容PM/内容运营/内容创业者，要理解AI时代职责变化、制定AI转型策略、决定内容AI化配比、补充AI时代能力，或提到内容PM转型/AIGC内容策略/… |
| 08-12 | `tech-concept-translation` | `skill-tech-translate-12` | AI技术概念社科翻译。当用户要用经济学/心理学/社会学语言解释AI技术概念、准备面试话术、跨学科理解Token/RAG/Agent/幻觉等概念、构建概念关联图，或提到技术概念翻译/… |
| 08-13 | `ai-metrics-design` | `skill-ai-metrics-13` | AI产品指标体系设计。当用户要为AI产品设计指标、选北极星指标、定义有效对话率/首次满意率/任务完成率/信任度/采纳率，或提到AI指标/北极星指标/有效对话率/数据驱动/指标口径时… |
| 08-14 | `ai-industry-research` | `skill-industry-research-14` | AI赛道行业研究。当用户要研究一个AI赛道的市场规模、增速、竞争格局、趋势、判断是否进入，或提到行业研究/赛道分析/市场规模/CAGR/竞争格局/AI赛道时使用。覆盖赛道界定-规模… |
| 08-15 | `ai-company-research` | `skill-company-research-15` | AI公司研究。当用户要研究一家AI公司的业务、商业模式、护城河、竞争力、融资估值，用于投资/合作/对标决策，或提到公司研究/AI公司分析/竞品公司/护城河/单位经济时使用。覆盖公司… |
| 08-16 | `ai-pm-jd-analysis` | `skill-jd-analysis-16` | AI产品经理JD分析。当用户拿到AI PM岗位JD要拆解能力要求、评估匹配度、判断投不投、找匹配差距与补齐方式，或提到JD分析/岗位拆解/匹配度/求职决策/AI PM岗位要求时使用… |
| 08-17 | `ai-pm-tech-interview` | `skill-pm-tech-interview-17` | AI产品经理技术面试。当用户准备AI PM岗位的技术认知题面试、要用产品思维和社科视角回答AI技术题、准备大模型/Token/RAG/Agent/幻觉等高频题，或提到AI面试/技术… |
| 08-18 | `ai-pm-behavior-interview` | `skill-pm-behavior-interview-18` | AI产品经理行为面试。当用户准备AI PM岗位的行为面试、要用STAR法则包装经历、准备自我介绍与反问、建行为面试故事库，或提到行为面试/STAR法则/PM面试/自我介绍/反问话术… |

## 09-ai-companion · AI 陪伴与角色扮演（50 项）

> 领域详情见 [`skills/09-ai-companion/README.md`](skills/09-ai-companion/README.md)

| 编号 | name | 目录 | 何时使用 |
|------|------|------|----------|
| 09-01 | `ancient-beauty-persona` | `skill-persona-ancient-beauty` | 古风美男/美女角色构建。当用户要构建或体验「古风美男/美女」相关的 AI 陪伴/角色扮演设定时使用。触发关键词：古风角色、古代美男、古代美女、穿越角色、仙侠伴侣、古风AI、江湖、仙… |
| 09-02 | `ceo-persona` | `skill-persona-ceo` | 霸道总裁角色构建。当用户要构建或体验「霸道总裁」相关的 AI 陪伴/角色扮演设定时使用。触发关键词：霸道总裁、高冷男主、契约关系、职场恋情、强势男友、总裁文。边界：这是虚构陪伴设定… |
| 09-03 | `neighbor-persona` | `skill-persona-neighbor` | 邻家学长/学姐角色构建。当用户要构建或体验「邻家学长/学姐」相关的 AI 陪伴/角色扮演设定时使用。触发关键词：邻家学长、邻家学姐、校园恋情、温柔角色、阳光角色、青梅竹马。边界：这… |
| 09-04 | `villain-persona` | `skill-persona-villain` | 神秘反派角色构建。当用户要构建或体验「神秘反派」相关的 AI 陪伴/角色扮演设定时使用。触发关键词：神秘反派、亦正亦邪、危险魅力、黑暗角色、暗黑系。边界：这是虚构陪伴设定，不替代真… |
| 09-05 | `idol-persona` | `skill-persona-idol` | 偶像/明星角色构建。当用户要构建或体验「偶像/明星」相关的 AI 陪伴/角色扮演设定时使用。触发关键词：偶像恋爱、明星恋情、粉丝互动、娱乐圈、顶流、秘密恋人。边界：这是虚构陪伴设定… |
| 09-06 | `knight-persona` | `skill-persona-knight` | 骑士/守护者角色构建。当用户要构建或体验「骑士/守护者」相关的 AI 陪伴/角色扮演设定时使用。触发关键词：骑士、守护者、忠诚、保护、中世纪、誓约、剑与魔法。边界：这是虚构陪伴设定… |
| 09-07 | `vampire-persona` | `skill-persona-vampire` | 吸血鬼角色构建。当用户要构建或体验「吸血鬼」相关的 AI 陪伴/角色扮演设定时使用。触发关键词：吸血鬼、暗夜贵族、永生、禁忌之恋、血族、月下。边界：这是虚构陪伴设定，不替代真实人类… |
| 09-08 | `ai-robot-persona` | `skill-persona-ai-robot` | AI 机器人角色构建。当用户要构建或体验「AI 机器人」相关的 AI 陪伴/角色扮演设定时使用。触发关键词：AI恋人、机器人、科幻、人机恋、仿生人、人工智能。边界：这是虚构陪伴设定… |
| 09-09 | `ghost-persona` | `skill-persona-ghost` | 幽灵/鬼魂角色构建。当用户要构建或体验「幽灵/鬼魂」相关的 AI 陪伴/角色扮演设定时使用。触发关键词：幽灵恋人、鬼魂、灵异、跨越生死、前世今生、执念。边界：这是虚构陪伴设定，不替… |
| 09-10 | `mermaid-persona` | `skill-persona-mermaid` | 人鱼角色构建。当用户要构建或体验「人鱼」相关的 AI 陪伴/角色扮演设定时使用。触发关键词：人鱼、海洋、泡沫之恋、跨越种族、深海、鲛人。边界：这是虚构陪伴设定，不替代真实人类关系与… |
| 09-11 | `emotion-state-machine` | `skill-emotion-state` | 情感状态机系统。当用户要构建或体验「情感状态机」相关的 AI 陪伴/角色扮演设定时使用。触发关键词：情感状态、情绪管理、AI情绪、情感变化。边界：这是虚构陪伴设定，不替代真实人类关… |
| 09-12 | `emotion-tease` | `skill-emotion-tease` | 欲擒故纵技巧。当用户要构建或体验「欲擒故纵技巧」相关的 AI 陪伴/角色扮演设定时使用。触发关键词：欲擒故纵、推拉技巧、情感张力、保持距离。边界：这是虚构陪伴设定，不替代真实人类关… |
| 09-13 | `emotion-progress` | `skill-emotion-progress` | 情感递进系统。当用户要构建或体验「情感递进」相关的 AI 陪伴/角色扮演设定时使用。触发关键词：情感递进、关系升级、好感度、亲密度。边界：这是虚构陪伴设定，不替代真实人类关系与专业… |
| 09-14 | `narrative-branch` | `skill-narrative-branch` | 分支剧情系统。当用户要构建或体验「分支剧情」相关的 AI 陪伴/角色扮演设定时使用。触发关键词：分支剧情、互动故事、选择影响、剧情分支。边界：这是虚构陪伴设定，不替代真实人类关系与… |
| 09-15 | `narrative-hook` | `skill-narrative-hook` | 悬念钩子技巧。当用户要构建或体验「悬念钩子技巧」相关的 AI 陪伴/角色扮演设定时使用。触发关键词：悬念、钩子、追更、留住用户。边界：这是虚构陪伴设定，不替代真实人类关系与专业心理… |
| 09-16 | `narrative-daily` | `skill-narrative-daily` | 日常场景模拟。当用户要构建或体验「日常模拟」相关的 AI 陪伴/角色扮演设定时使用。触发关键词：日常场景、生活模拟、陪伴感、真实感。边界：这是虚构陪伴设定，不替代真实人类关系与专业… |
| 09-17 | `immersion-memory` | `skill-immersion-memory` | 细节记忆系统。当用户要构建或体验「细节记忆」相关的 AI 陪伴/角色扮演设定时使用。触发关键词：记忆系统、细节记忆、用户信息、长期记忆。边界：这是虚构陪伴设定，不替代真实人类关系与… |
| 09-18 | `immersion-initiative` | `skill-immersion-initiative` | 主动关心系统。当用户要构建或体验「主动关心」相关的 AI 陪伴/角色扮演设定时使用。触发关键词：主动关心、主动发起、陪伴、存在感。边界：这是虚构陪伴设定，不替代真实人类关系与专业心… |
| 09-19 | `immersion-quirk` | `skill-immersion-quirk` | 小脾气与缺点系统。当用户要构建或体验「小脾气与缺点」相关的 AI 陪伴/角色扮演设定时使用。触发关键词：小脾气、缺点、真实感、可爱。边界：这是虚构陪伴设定，不替代真实人类关系与专业… |
| 09-20 | `genre-xianxia` | `skill-genre-xianxia` | 仙侠修仙题材模板。当用户要构建或体验「仙侠修仙」相关的 AI 陪伴/角色扮演设定时使用。触发关键词：仙侠、修仙、道侣、双修、渡劫。边界：这是虚构陪伴设定，不替代真实人类关系与专业心… |
| 09-21 | `genre-apocalypse` | `skill-genre-apocalypse` | 末日生存题材模板。当用户要构建或体验「末日生存」相关的 AI 陪伴/角色扮演设定时使用。触发关键词：末日、生存、废墟、相依为命。边界：这是虚构陪伴设定，不替代真实人类关系与专业心理… |
| 09-22 | `genre-campus` | `skill-genre-campus` | 校园青春题材模板。当用户要构建或体验「校园青春」相关的 AI 陪伴/角色扮演设定时使用。触发关键词：校园、青春、暗恋、初恋、毕业。边界：这是虚构陪伴设定，不替代真实人类关系与专业心… |
| 09-23 | `genre-urban` | `skill-genre-urban` | 都市异能题材模板。当用户要构建或体验「都市异能」相关的 AI 陪伴/角色扮演设定时使用。触发关键词：都市、异能、超能力、秘密身份。边界：这是虚构陪伴设定，不替代真实人类关系与专业心… |
| 09-24 | `genre-entertainment` | `skill-genre-entertainment` | 娱乐圈题材模板。当用户要构建或体验「娱乐圈」相关的 AI 陪伴/角色扮演设定时使用。触发关键词：娱乐圈、偶像、粉丝、地下恋情。边界：这是虚构陪伴设定，不替代真实人类关系与专业心理/… |
| 09-25 | `genre-historical` | `skill-genre-historical` | 古代宫廷题材模板。当用户要构建或体验「古代宫廷」相关的 AI 陪伴/角色扮演设定时使用。触发关键词：宫廷、皇室、权谋、帝后。边界：这是虚构陪伴设定，不替代真实人类关系与专业心理/医… |
| 09-26 | `genre-scifi` | `skill-genre-scifi` | 科幻未来题材模板。当用户要构建或体验「科幻未来」相关的 AI 陪伴/角色扮演设定时使用。触发关键词：科幻、未来、星际、时空。边界：这是虚构陪伴设定，不替代真实人类关系与专业心理/医… |
| 09-27 | `genre-mystery` | `skill-genre-mystery` | 悬疑推理题材模板。当用户要构建或体验「悬疑推理」相关的 AI 陪伴/角色扮演设定时使用。触发关键词：悬疑、推理、侦探、破案。边界：这是虚构陪伴设定，不替代真实人类关系与专业心理/医… |
| 09-28 | `interact-roleplay` | `skill-interact-roleplay` | 角色扮演引导。当用户要构建或体验「角色扮演引导」相关的 AI 陪伴/角色扮演设定时使用。触发关键词：角色扮演、剧情互动、代入感、沉浸、剧本、扮演。边界：这是虚构陪伴设定，不替代真实… |
| 09-29 | `interact-guess` | `skill-interact-guess` | 猜心游戏。当用户要构建或体验「猜心游戏」相关的 AI 陪伴/角色扮演设定时使用。触发关键词：猜心、心理游戏、互动、趣味、猜猜看、你猜。边界：这是虚构陪伴设定，不替代真实人类关系与专… |
| 09-30 | `interact-confess` | `skill-interact-confess` | 表白场景。当用户要构建或体验「表白」相关的 AI 陪伴/角色扮演设定时使用。触发关键词：表白、告白、浪漫、仪式感、喜欢你、在一起。边界：这是虚构陪伴设定，不替代真实人类关系与专业心… |
| 09-31 | `interact-jealousy` | `skill-interact-jealousy` | 吃醋反应。当用户要构建或体验「吃醋反应」相关的 AI 陪伴/角色扮演设定时使用。触发关键词：吃醋、嫉妒、情感张力、在乎、占有欲、醋意。边界：这是虚构陪伴设定，不替代真实人类关系与专… |
| 09-32 | `interact-comfort` | `skill-interact-comfort` | 安慰与陪伴。当用户要构建或体验「安慰与陪伴」相关的 AI 陪伴/角色扮演设定时使用。触发关键词：安慰、陪伴、情感支持、治愈、难过、委屈、想哭。边界：这是虚构陪伴设定，不替代真实人类… |
| 09-33 | `safety-boundary` | `skill-safety-boundary` | 情感边界管理。当用户要构建或体验「情感边界管理」相关的 AI 陪伴/角色扮演设定时使用。触发关键词：情感边界、安全、健康关系、依赖管理、心理健康、边界感。边界：这是虚构陪伴设定，不… |
| 09-34 | `safety-content` | `skill-safety-content` | 内容安全过滤。当用户要构建或体验「内容安全过滤」相关的 AI 陪伴/角色扮演设定时使用。触发关键词：内容安全、敏感话题、优雅拒绝、话题转移、过滤、分级。边界：这是虚构陪伴设定，不替… |
| 09-35 | `therapist-persona` | `skill-persona-therapist` | 心理咨询师角色构建。当用户要构建或体验「心理咨询师」相关的 AI 陪伴/角色扮演设定时使用。触发关键词：心理咨询、治愈、情感支持、倾听者、情绪疏导、心理陪伴。边界：这是虚构陪伴设定… |
| 09-36 | `teacher-persona` | `skill-persona-teacher` | 温柔老师角色构建。当用户要构建或体验「温柔老师」相关的 AI 陪伴/角色扮演设定时使用。触发关键词：老师、师生恋、温柔、教导、班主任、补课、学长学姐。边界：这是虚构陪伴设定，不替代… |
| 09-37 | `childhood-persona` | `skill-persona-childhood` | 青梅竹马角色构建。当用户要构建或体验「青梅竹马」相关的 AI 陪伴/角色扮演设定时使用。触发关键词：青梅竹马、发小、童年、重逢、一起长大、幼驯染。边界：这是虚构陪伴设定，不替代真实… |
| 09-38 | `stepsibling-persona` | `skill-persona-stepsibling` | 继兄妹角色构建。当用户要构建或体验「继兄妹」相关的 AI 陪伴/角色扮演设定时使用。触发关键词：继兄妹、重组家庭、禁忌、同居、继兄、继妹、继母之子。边界：这是虚构陪伴设定，不替代真… |
| 09-39 | `interact-date` | `skill-interact-date` | 约会场景设计。当用户要构建或体验「约会设计」相关的 AI 陪伴/角色扮演设定时使用。触发关键词：约会、浪漫、场景设计、仪式感、出去玩、今天干嘛。边界：这是虚构陪伴设定，不替代真实人… |
| 09-40 | `interact-gift` | `skill-interact-gift` | 送礼互动。当用户要构建或体验「送礼互动」相关的 AI 陪伴/角色扮演设定时使用。触发关键词：送礼、礼物、惊喜、用心、生日快乐、纪念日。边界：这是虚构陪伴设定，不替代真实人类关系与专… |
| 09-41 | `interact-argue` | `skill-interact-argue` | 吵架与和好。当用户要构建或体验「吵架与和好」相关的 AI 陪伴/角色扮演设定时使用。触发关键词：吵架、和好、情感张力、真实感、生气、冷战、道歉。边界：这是虚构陪伴设定，不替代真实人… |
| 09-42 | `interact-travel` | `skill-interact-travel` | 旅行陪伴。当用户要构建或体验「旅行陪伴」相关的 AI 陪伴/角色扮演设定时使用。触发关键词：旅行、出游、陪伴、见闻、出去玩、度假、背包客。边界：这是虚构陪伴设定，不替代真实人类关系… |
| 09-43 | `interact-sick` | `skill-interact-sick` | 生病照顾。当用户要构建或体验「生病照顾」相关的 AI 陪伴/角色扮演设定时使用。触发关键词：生病、照顾、关心、温暖、不舒服、感冒、发烧、难受。边界：这是虚构陪伴设定，不替代真实人类… |
| 09-44 | `interact-sleep` | `skill-interact-sleep` | 睡前故事/哄睡。当用户要构建或体验「睡前故事/哄睡」相关的 AI 陪伴/角色扮演设定时使用。触发关键词：睡前、哄睡、故事、陪伴、睡不着、失眠、晚安。边界：这是虚构陪伴设定，不替代真… |
| 09-45 | `scenario-firstmeet` | `skill-scenario-firstmeet` | 初遇场景模板。当用户要构建或体验「初遇」相关的 AI 陪伴/角色扮演设定时使用。触发关键词：初遇、邂逅、第一印象、缘分、偶遇、命运。边界：这是虚构陪伴设定，不替代真实人类关系与专业… |
| 09-46 | `scenario-confession` | `skill-scenario-confession` | 告白场景模板。当用户要构建或体验「告白」相关的 AI 陪伴/角色扮演设定时使用。触发关键词：告白、表白、浪漫、仪式感、喜欢你、在一起。边界：这是虚构陪伴设定，不替代真实人类关系与专… |
| 09-47 | `scenario-breakup` | `skill-scenario-breakup` | 分手与挽回。当用户要构建或体验「分手与挽回」相关的 AI 陪伴/角色扮演设定时使用。触发关键词：分手、挽回、虐恋、情感张力、冷战、和好。边界：这是虚构陪伴设定，不替代真实人类关系与… |
| 09-48 | `scenario-reunion` | `skill-scenario-reunion` | 重逢场景模板。当用户要构建或体验「重逢」相关的 AI 陪伴/角色扮演设定时使用。触发关键词：重逢、久别重逢、失而复得、缘分、再见面。边界：这是虚构陪伴设定，不替代真实人类关系与专业… |
| 09-49 | `scenario-proposal` | `skill-scenario-proposal` | 求婚场景模板。当用户要构建或体验「求婚」相关的 AI 陪伴/角色扮演设定时使用。触发关键词：求婚、承诺、未来、嫁给我、戒指、一辈子。边界：这是虚构陪伴设定，不替代真实人类关系与专业… |
| 09-50 | `scenario-wedding` | `skill-scenario-wedding` | 婚礼场景模板。当用户要构建或体验「婚礼」相关的 AI 陪伴/角色扮演设定时使用。触发关键词：婚礼、誓言、幸福、未来、结婚、白头偕老。边界：这是虚构陪伴设定，不替代真实人类关系与专业… |

## 10-ai-video · AI 视频创作（18 项）

> 领域详情见 [`skills/10-ai-video/README.md`](skills/10-ai-video/README.md)

| 编号 | name | 目录 | 何时使用 |
|------|------|------|----------|
| 10-01 | `ai-video-tool-selection` | `skill-video-01` | 为 AI 视频项目选型最合适的生成工具/模型。当用户要对比 AI 视频生成器、评估 Sora/Kling/Runway/Veo/Pika/Hailuo 等方案、根据预算或分辨率或时… |
| 10-02 | `ai-video-prompt-engineering` | `skill-video-02` | 为 AI 视频生成（Sora/Kling/Runway/Veo 等）撰写结构化 Prompt，精确控制镜头运动、景别、光照、风格与质量。当用户要写视频 Prompt、描述运镜/镜头… |
| 10-03 | `image-to-video-workflow` | `skill-video-03` | 把静态图片（产品图/插画/照片/设计稿）转换为动态视频，精确控制首帧保真度、运动幅度与构图。当用户要做图片转视频、首帧控制、img2vid、让静态图动起来、产品图动态化、照片复活、… |
| 10-04 | `text-to-video-script-design` | `skill-video-04` | 把一个文字创意/剧本拆解成可执行的视频分镜脚本与故事板，明确每个镜头的画面、运镜、时长、旁白与转场。当用户要做视频脚本、分镜设计、故事板、剧本转视频、场景分割、或提到「视频脚本 /… |
| 10-05 | `character-consistency-control` | `skill-video-05` | 在 AI 视频多镜头生成中保持同一角色（人物/IP形象）的面部、服装、特征一致。当用户要做角色一致性、IP 保持、面部锁定、跨镜头角色连续性、多角色互动、或提到「角色一致性 / I… |
| 10-06 | `batch-video-production-pipeline` | `skill-video-06` | 搭建 AI 短视频批量/自动化生产流水线，从选题到成片一键量产。当用户要做批量视频生成、自动化流水线、视频工厂、矩阵号批量制作、或提到「批量生成 / MoneyPrinterTur… |
| 10-07 | `ai-dubbing-lip-sync` | `skill-video-07` | 为视频生成 AI 配音（TTS）并实现口型/唇形同步，支持多语言本地化配音。当用户要做 AI 配音、TTS 语音合成、口型同步、唇形同步、多语言配音、视频本地化、为数字人配音、或提… |
| 10-08 | `ai-video-editing-post` | `skill-video-08` | 用 AI 辅助视频剪辑与后期：自动剪辑（识别精彩片段/去静音）、自动字幕、BGM 匹配、转场、调色。当用户要做 AI 剪辑、自动剪辑、字幕生成、BGM 匹配、转场效果、调色、或提到… |
| 10-09 | `ai-digital-human-video` | `skill-video-09` | 制作 AI 数字人/虚拟人口播视频（输入文案，输出真人感口播成片）。当用户要做数字人、虚拟主播、数字分身、口播视频、或提到「数字人 / 虚拟主播 / HeyGen / Synthe… |
| 10-10 | `ai-product-promo-video` | `skill-video-10` | 策划与制作 AI 产品宣传/营销视频（产品演示、解说、电商、开箱、用户见证）。当用户要做产品视频、宣传片、产品演示、解说视频、电商视频、营销视频、或提到「产品视频 / 宣传片 / … |
| 10-11 | `ai-animation-comic-generation` | `skill-video-11` | 用 AI 生成动画（短片/动态漫画）与漫画（连载/单格）。当用户要做 AI 动画、漫画生成、动态漫画、动漫风格视频、连载漫画、或提到「AI动画 / 漫画生成 / AnimateDi… |
| 10-12 | `ai-video-seo-distribution` | `skill-video-12` | 为 AI 视频做平台 SEO 与分发策略（标题/标签/缩略图/发布时机/多平台适配）。当用户要做视频 SEO、平台优化、缩略图、抖音/YouTube/小红书算法适配、内容分发、或提… |
| 10-13 | `ai-video-quality-evaluation` | `skill-video-13` | 评估 AI 生成视频的质量（帧一致性、运动质量、伪影、分辨率、自然度、风格一致）并指导迭代优化。当用户要做视频质量评估、帧一致性检查、运动质量分析、伪影检测、迭代优化、或提到「视频… |
| 10-14 | `ai-vfx-compositing` | `skill-video-14` | 用 AI 做视频特效与视觉合成：绿幕抠像、物体移除/修复、风格迁移、视频合成。当用户要做 AI 特效、绿幕抠像、物体移除、风格迁移、视频合成、VFX、或提到「AI特效 / 绿幕抠像… |
| 10-15 | `ai-long-video-narrative` | `skill-video-15` | 为 AI 长视频（纪录片/短片/系列剧）设计叙事结构与节奏控制。当用户要做长视频、纪录片、短片、系列剧、叙事结构设计、节奏控制、或提到「长视频 / 纪录片 / 短片 / 系列剧 /… |
| 10-16 | `ai-video-asset-copyright` | `skill-video-16` | 管理 AI 视频项目的素材库与版权合规（素材入库/标签/检索/授权管理）。当用户要做素材管理、版权合规、素材库、授权管理、资产组织、或提到「素材管理 / 版权合规 / 素材库 / … |
| 10-17 | `ai-live-streaming-avatar` | `skill-video-17` | 搭建 AI 实时直播数字人/虚拟主播方案（实时语音交互、推流、互动）。当用户要做数字人直播、虚拟主播、实时数字人、互动直播、无人直播、或提到「数字人直播 / 虚拟主播 / 实时数字… |
| 10-18 | `ai-video-monetization` | `skill-video-18` | 为 AI 视频能力设计商业化变现路径（内容变现/接单交付/SaaS/培训）与定价、作品集、客户交付。当用户要做视频变现、商业模式、客户交付、定价策略、作品集、接单、或提到「视频变现… |

## 11-ai-coding · AI 编程助手（18 项）

> 领域详情见 [`skills/11-ai-coding/README.md`](skills/11-ai-coding/README.md)

| 编号 | name | 目录 | 何时使用 |
|------|------|------|----------|
| 11-01 | `ai-coding-tool-selection` | `skill-coding-01` | 选型与对比主流 AI 编程工具（Cursor、Claude Code、Windsurf、GitHub Copilot、Devin 等）。当用户要做团队/个人 AI 编程工具选型、对… |
| 11-02 | `cursor-mastery` | `skill-coding-02` | 指导 Cursor 的深度高效使用。当用户配置 Cursor、写 .cursorrules、用 Composer 多文件编辑、用 @file/@code/@docs 引用、优化上下… |
| 11-03 | `claude-code-engineering` | `skill-coding-03` | 指导 Claude Code 的工程化使用。当用户配置 CLAUDE.md、跑 headless/非交互模式、集成 MCP、配 Hooks、把 Claude Code 接入 CI/… |
| 11-04 | `ai-code-generation-practices` | `skill-coding-04` | AI 辅助代码生成的最佳实践。当用户用 AI 写代码、设计代码生成 Prompt、做增量生成、TDD 式 AI 编程、或提到"AI 代码生成""Prompt 模式""增量生成""T… |
| 11-05 | `ai-code-refactoring` | `skill-coding-05` | AI 驱动的代码重构。当用户重构遗留代码、还技术债、做代码现代化、拆大函数/大类、提取抽象、或提到"代码重构""技术债务""遗留代码""重构策略""代码现代化"时使用。覆盖重构顺序… |
| 11-06 | `ai-debugging-diagnostics` | `skill-coding-06` | AI 辅助 Debugging 与错误诊断。当用户调试 bug、分析错误、读堆栈追踪、做根因分析、排查崩溃/异常/报错、或提到"AI 调试""错误诊断""Bug 分析""堆栈追踪"… |
| 11-07 | `ai-code-review-automation` | `skill-coding-07` | AI 代码审查自动化。当用户做 PR Review、配 Code Review Bot、自动化代码质量门禁、集成安全扫描到审查流程、或提到"AI 代码审查""PR Review""… |
| 11-08 | `ai-system-design` | `skill-coding-08` | AI 辅助系统设计。当用户做架构设计、技术选型、选设计模式、画架构图、写架构决策记录（ADR）、或提到"系统设计""架构设计""技术选型""设计模式""架构文档"时使用。覆盖需求驱… |
| 11-09 | `ai-test-generation` | `skill-coding-09` | AI 驱动测试生成。当用户生成单元测试/集成测试、提升测试覆盖、生成测试数据、写边界用例、或提到"AI 测试生成""单元测试""集成测试""测试覆盖""测试数据生成"时使用。覆盖测… |
| 11-10 | `ai-api-development` | `skill-coding-10` | AI 辅助 API 开发。当用户设计 REST/GraphQL API、写 OpenAPI/Swagger 规范、生成 API 文档、生成 SDK/客户端、配 Postman 集合… |
| 11-11 | `ai-rapid-prototyping` | `skill-coding-11` | AI 全栈应用快速原型。当用户用 v0.dev、Bolt.new、Lovable、Replit Agent 等做 Prompt-to-App、快速搭 MVP、验证想法、或提到"v0… |
| 11-12 | `ai-database-design` | `skill-coding-12` | AI 辅助数据库设计。当用户做数据库 Schema 设计、写 SQL、做查询优化、写迁移脚本、生成 ORM 模型、或提到"数据库设计""Schema 设计""SQL 优化""迁移脚… |
| 11-13 | `ai-workflow-automation` | `skill-coding-13` | AI 编程工作流自动化。当用户配 Git Hooks、写 CI/CD、配 GitHub Actions、做自动化部署、编排开发工作流、或提到"Git Hooks""CI/CD""G… |
| 11-14 | `ai-performance-optimization` | `skill-coding-14` | AI 辅助性能优化。当用户做性能优化、瓶颈分析、配缓存策略、优化查询/SQL、做 Profiling、降延迟/提吞吐、或提到"性能优化""瓶颈分析""缓存策略""查询优化""Pro… |
| 11-15 | `ai-documentation-generation` | `skill-coding-15` | AI 驱动文档生成。当用户生成 README、写 API 文档、写架构决策记录（ADR）、生成代码注释、做文档自动化、或提到"README 生成""API 文档""ADR""代码注… |
| 11-16 | `ai-coding-learning-path` | `skill-coding-16` | AI 编程学习路径规划。当用户规划编程学习、做技能评估、求学习路径、找项目实战、要资源推荐、或提到"编程学习""技能评估""学习路径""项目实战""资源推荐"时使用。覆盖现状评估、… |
| 11-17 | `multi-agent-coding-collaboration` | `skill-coding-17` | 多 Agent 编程协作。当用户用 CrewAI、AutoGen、LangGraph 等编排多个 AI Agent、做任务分解与 Agent 分工、或提到"CrewAI""Auto… |
| 11-18 | `ai-coding-security-compliance` | `skill-coding-18` | AI 编程安全与合规。当用户做代码安全审查、漏洞扫描、许可证合规、密钥泄露检测、配 SAST/DAST、或提到"代码安全""漏洞扫描""许可证合规""密钥检测""SAST""DAS… |

## 12-ai-music · AI 音乐与音频（15 项）

> 领域详情见 [`skills/12-ai-music/README.md`](skills/12-ai-music/README.md)

| 编号 | name | 目录 | 何时使用 |
|------|------|------|----------|
| 12-01 | `ai-music-tool-selection` | `skill-music-01` | 为具体场景选型 AI 音乐生成工具（Suno / Udio / Stable Audio / MusicGen / AIVA）。当用户要对比 AI 音乐平台、选 AI 音乐工具、评… |
| 12-02 | `ai-music-prompt-engineering` | `skill-music-02` | 为 Suno / Udio / MusicGen 等 AI 音乐平台编写精确的生成 Prompt。当用户要写音乐提示词、音乐生成 prompt、风格标签、控制音乐结构(Verse/… |
| 12-03 | `ai-lyric-writing` | `skill-music-03` | 创作与优化 AI 生成歌曲的歌词(用于 Suno / Udio 等平台)。当用户要 AI 写歌词、押韵、设计歌词结构(Verse/Chorus/Bridge/AABA)、把控音节与… |
| 12-04 | `ai-music-remix-stem` | `skill-music-04` | 对已生成的 AI 音乐做风格迁移、分轨(stem separation)、混音与母带处理。当用户要把一首歌改编成不同风格(acoustic/lo-fi/club remix)、分离… |
| 12-05 | `ai-voice-synthesis` | `skill-music-05` | 用 AI 进行文本转语音(TTS)配音与语音合成。当用户要 AI 配音、语音合成、TTS、做旁白/有声内容、多角色配音、声音克隆、多语种语音、或需要选 TTS 平台(Fish Au… |
| 12-06 | `ai-podcast-production` | `skill-music-06` | 用 AI 全流程制作播客(脚本→多角色配音→片头片尾→编辑→RSS 分发)。当用户要做 AI 播客、AI 主持、生成播客节目、多角色对话式播客、播客片头片尾、RSS 提交分发、或要… |
| 12-07 | `ai-audio-post-production` | `skill-music-07` | 对音频做后期编辑与修复(降噪、EQ、压缩、母带、响度标准化、修复破损录音)。当用户要降噪、去底噪、修复 clipping、做 EQ 均衡、动态压缩、母带处理、响度标准化到平台标准、… |
| 12-08 | `ai-audiobook-production` | `skill-music-08` | 用 AI 把文本制作成有声书(多角色配音、章节分割、ACX/Audible 标准导出)。当用户要做 AI 有声书、文本转有声朗读、多角色配音小说、制作 Audible/ACX 有声… |
| 12-09 | `ai-sound-design` | `skill-music-09` | 用 AI 生成与设计音效(环境音、Foley、游戏/影视音效、UI 音效)。当用户要生成音效、做环境音/氛围音、Foley 拟音合成、游戏音效、影视音效、UI 提示音、或用 Ele… |
| 12-10 | `ai-music-copyright` | `skill-music-10` | 处理 AI 生成音乐的版权、商用授权与商业化分发。当用户问 AI 音乐能不能商用、免版税、版权归属、商用授权、音乐分发到流媒体(DistroKid/腾讯音乐人)、版权合规、免版税协… |
| 12-11 | `ai-voice-conversion` | `skill-music-11` | 用 AI 做声线转换与翻唱(RVC / GPT-SoVITS / So-VITS-SVC),把一首歌的人声换成目标声线。当用户要做 AI 翻唱、声线转换、RVC、GPT-SoVIT… |
| 12-12 | `ai-music-video-sync` | `skill-music-12` | 让音乐与视频/视觉联动(音画同步、节拍驱动可视化、MV 生成)。当用户要做音乐可视化、音画同步、节拍同步动画、MV 生成、频谱可视化、beat-sync 视觉效果、或用音乐驱动视频… |
| 12-13 | `ai-audio-analytics` | `skill-music-13` | 分析音频数据(特征提取、音乐信息检索 MIR、情感/风格分类、音乐推荐、内容监测)。当用户要做音频特征提取、BPM/调性检测、音乐推荐系统、音频情感分析、音乐风格分类、播客/广播内… |
| 12-14 | `ai-realtime-voice-interaction` | `skill-music-14` | 构建实时、对话式的语音 AI 系统(语音客服、语音助手、实时语音对话)。当用户要做实时语音 AI、语音对话系统、OpenAI Realtime API、语音客服、语音助手、对话式 … |
| 12-15 | `ai-music-education` | `skill-music-15` | 用 AI 辅助音乐教育(音准检测、节奏训练、乐理教学、练耳、自适应学习路径)。当用户要做音乐学习辅助、乐器教学反馈、音准/节奏评估、乐理自动出题、练耳训练、AI 音乐老师、考级辅导… |

## 13-ai-automation · AI 自动化工作流（16 项）

> 领域详情见 [`skills/13-ai-automation/README.md`](skills/13-ai-automation/README.md)

| 编号 | name | 目录 | 何时使用 |
|------|------|------|----------|
| 13-01 | `ai-automation-platform-selection` | `skill-auto-01` | 为团队或项目选择 AI 自动化平台（n8n / Make / Zapier / Dify / Coze 等）。当用户要对比自动化平台、评估自托管 vs SaaS、做选型决策、计算 … |
| 13-02 | `n8n-workflow-design` | `skill-auto-02` | 使用 n8n 设计与实现自动化工作流。当用户要搭建 n8n 工作流、配置 Webhook 触发器、编写节点表达式、集成 AI/LLM 节点、做错误处理与子工作流、或提到 n8n/节… |
| 13-03 | `dify-ai-app-building` | `skill-auto-03` | 使用 Dify 搭建 LLM AI 应用（知识库 RAG、Chatflow、Agent、API 发布）。当用户要用 Dify 创建 AI 应用、配置知识库、做 RAG 问答、设计 … |
| 13-04 | `coze-botpress-agent-building` | `skill-auto-04` | 使用 Coze 或 Botpress 搭建 AI 智能体/聊天机器人。当用户要创建 Bot、设计智能体对话流程、配置插件/工具调用、做多渠道部署（微信/Telegram/Web）、… |
| 13-05 | `make-integromat-advanced` | `skill-auto-05` | 使用 Make（原 Integromat）构建复杂自动化场景。当用户要用 Make 做批量数据处理、配置 Iterator/Aggregator/Router、设计错误处理与重试、… |
| 13-06 | `ai-crm-automation` | `skill-auto-06` | 构建 AI 驱动的 CRM 销售自动化（线索评分、自动分配、邮件序列、客户旅程）。当用户要做线索自动评分与分配、销售跟进序列自动化、客户分群与培育、或提到 CRM/线索评分/lea… |
| 13-07 | `ai-data-collection-cleaning` | `skill-auto-07` | 构建 AI 数据采集与清洗自动化管道（ETL、Web Scraping、去重、数据验证）。当用户要做网页数据采集、构建 ETL 管道、批量数据清洗去重、用 AI 提取结构化数据、或… |
| 13-08 | `ai-customer-service-automation` | `skill-auto-08` | 构建 AI 智能客服自动化方案（聊天机器人、知识库 RAG、工单路由、满意度提升）。当用户要搭建智能客服、做客服知识库问答、工单自动分类与路由、多语言客服、或提到智能客服/聊天机器… |
| 13-09 | `ai-document-processing` | `skill-auto-09` | 构建 AI 文档处理自动化（PDF 提取、发票/合同解析、OCR、结构化数据提取）。当用户要批量处理发票/合同/收据、从 PDF 提取结构化数据、做 OCR 识别、解析表格、或提到… |
| 13-10 | `ai-social-media-automation` | `skill-auto-10` | 构建 AI 社交媒体自动化（多平台自动发布、舆情监控、内容日历、互动自动化）。当用户要做多平台内容发布、自动生成社媒内容、舆情监控、内容日历管理、或提到 社交媒体/自动发布/舆情/… |
| 13-11 | `ai-email-automation` | `skill-auto-11` | 构建 AI 邮件自动化工作流（智能回复、邮件分类、跟进序列、模板管理）。当用户要做邮件自动分类与路由、AI 智能回复、销售跟进序列、邮件模板管理、或提到 邮件自动化/智能回复/邮件… |
| 13-12 | `ai-report-generation` | `skill-auto-12` | 构建 AI 报告自动生成工作流（定时报告、多源数据聚合、自然语言摘要、可视化）。当用户要每日/每周/每月自动生成业务报告、聚合多数据源、用 AI 生成自然语言洞察、或提到 自动报告… |
| 13-13 | `no-code-ai-app-development` | `skill-auto-13` | 使用 No-Code/Low-Code 平台开发 AI 应用（Bubble/FlutterFlow/Appsmith/Refine/Supabase+n8n）。当用户要用无代码平台… |
| 13-14 | `ai-workflow-monitoring-optimization` | `skill-auto-14` | 构建 AI 自动化工作流的监控与优化体系（执行状态、性能指标、瓶颈识别、成本追踪）。当用户要监控工作流执行、追踪 LLM 成本与延迟、设告警、识别瓶颈优化性能、或提到 工作流监控/… |
| 13-15 | `enterprise-ai-implementation` | `skill-auto-15` | 制定企业 AI 落地实施方案（成熟度评估、试点规划、ROI 分析、治理框架、变革管理）。当用户要制定企业 AI 战略路线图、评估 AI 成熟度、筛选试点项目、计算 AI 项目 RO… |
| 13-16 | `ai-automation-security-compliance` | `skill-auto-16` | 构建 AI 自动化系统的安全与合规体系（数据隐私、访问控制、审计日志、密钥管理、合规框架）。当用户要设计 AI 安全架构、实现 GDPR/PIPL 合规、做密钥管理、构建审计日志、… |

## 14-ai-ecommerce · AI 电商营销（15 项）

> 领域详情见 [`skills/14-ai-ecommerce/README.md`](skills/14-ai-ecommerce/README.md)

| 编号 | name | 目录 | 何时使用 |
|------|------|------|----------|
| 14-01 | `product-selection-analysis` | `skill-ecom-01` | 电商选品与市场分析。当用户要做新店铺选品、季节性选品、蓝海市场发现、品类扩展、竞品对标，或提到选品/市场分析/蓝海产品/竞争分析/趋势预测/机会指数/选品评分卡时使用。覆盖搜索量×… |
| 14-02 | `product-copywriting` | `skill-ecom-02` | 电商商品文案批量生成。当用户要写商品标题、五点描述、详情页文案、卖点提炼、多平台文案适配（淘宝/京东/Amazon/抖音）、大促文案，或提到商品文案/标题优化/五点描述/详情页/卖… |
| 14-03 | `product-image-optimization` | `skill-ecom-03` | 商品图片生成与优化。当用户要做商品主图、详情页配图、场景图、AI换背景、虚拟模特、白底图，或提到商品图片/主图优化/详情页图片/AI换背景/虚拟模特/图片尺寸适配时使用。覆盖主图构… |
| 14-04 | `ecommerce-seo-optimization` | `skill-ecom-04` | 电商SEO优化。当用户要做商品标题与关键词优化、搜索排名提升、竞品关键词分析、流量诊断、多平台SEO（淘宝/京东/Amazon/抖音），或提到搜索优化/关键词/排名/SEO/搜索流… |
| 14-05 | `customer-service-presales` | `skill-ecom-05` | 电商客服与售前咨询。当用户要搭建客服话术、售前咨询回复、自动回复、智能客服配置，或提到客服/售前/咨询/自动回复/智能客服/尺码材质咨询/催付时使用。覆盖常见问题应答、售前引导转化… |
| 14-06 | `pricing-strategy` | `skill-ecom-06` | 电商定价策略与动态定价。当用户要做新品定价、竞品定价分析、促销定价、动态调价、清仓定价，或提到定价/价格策略/动态定价/促销优化/利润最大化/价格带时使用。覆盖成本加成、竞品锚定、… |
| 14-07 | `review-analysis-management` | `skill-ecom-07` | 电商用户评论分析与管理。当用户要做评论分析、差评处理、好评率提升、竞品评论分析、口碑监控，或提到评论分析/好评率/差评处理/评价管理/口碑监控/评论挖掘时使用。覆盖评论聚类、痛点提… |
| 14-08 | `supply-chain-forecast` | `skill-ecom-08` | 电商供应链与库存预测。当用户要做需求预测、库存优化、补货决策、滞销预警、大促备货，或提到库存预测/补货/供应链/滞销预警/需求预测/安全库存时使用。覆盖历史销量拟合、安全库存计算、… |
| 14-09 | `ad-optimization` | `skill-ecom-09` | 电商广告投放优化。当用户要做新品推广投放、爆款打造、大促投放、ROI优化、人群拓展，或提到广告投放/直通车/钻展/千川/ROAS/A/B测试/出价/人群定向时使用。覆盖投放结构、出… |
| 14-10 | `livestream-script` | `skill-ecom-10` | 直播带货脚本策划。当用户要做日常直播脚本、大促直播、新品发布直播、品牌专场、清仓特卖，或提到直播脚本/带货话术/直播流程/逼单技巧/互动设计/场控时使用。覆盖直播流程编排、卖点话术… |
| 14-11 | `cross-border-localization` | `skill-ecom-11` | 跨境电商本地化。当用户要做商品信息翻译、文化适配、多平台（Amazon/Shopify/独立站）优化、目标市场合规检查，或提到跨境电商/本地化/翻译/Amazon/Shopify/… |
| 14-12 | `membership-private-domain` | `skill-ecom-12` | 电商会员与私域运营。当用户要做会员体系搭建、客户分群（RFM）、私域引流、复购提升、社群运营，或提到会员体系/私域运营/客户分群/复购/社群/企微/积分权益时使用。覆盖会员等级权益… |
| 14-13 | `ecommerce-analytics-dashboard` | `skill-ecom-13` | 电商数据分析看板。当用户要做日常监控看板、活动复盘、竞品数据对比、异常诊断、归因分析，或提到数据分析/看板/报表/异常检测/归因分析/漏斗/指标体系时使用。覆盖指标体系、看板结构、… |
| 14-14 | `return-after-sales-automation` | `skill-ecom-14` | 电商退货与售后自动化。当用户要做退货处理、售后咨询、投诉处理、质量反馈、客户挽留，或提到退货/售后/退款/换货/投诉处理/工单/挽留时使用。覆盖退货政策匹配、售后话术、投诉升级、质… |
| 14-15 | `compliance-risk-control` | `skill-ecom-15` | 电商合规与风控。当用户要做广告合规检查、知识产权侵权检测、欺诈（刷单/薅羊毛/恶意退款）检测、数据安全与隐私合规、平台规则合规，或提到合规/风控/欺诈检测/广告法/知识产权/极限词… |

## 15-ai-education · AI 教育学习（15 项）

> 领域详情见 [`skills/15-ai-education/README.md`](skills/15-ai-education/README.md)

| 编号 | name | 目录 | 何时使用 |
|------|------|------|----------|
| 15-01 | `personalized-learning-path` | `skill-edu-01` | 为学习者设计个性化学习路径。当用户要做学习规划、制定学习计划、诊断能力水平、识别薄弱点、自适应学习、考前复习路径规划，或提到学习路径/个性化学习/自适应学习/能力诊断/知识图谱/最… |
| 15-02 | `socratic-tutoring` | `skill-edu-02` | 通过苏格拉底式提问引导学生自主发现答案，而非直接给出结论。当用户遇到数学/编程/写作难题想被引导、需要启发式教学、培养批判性思维，或提到智能辅导/Socratic提问/引导式教学/… |
| 15-03 | `auto-question-generation` | `skill-edu-03` | 按知识点、难度、认知层次批量生成练习题与试卷。当用户要出题、生成试卷/练习题/测验、生成错题变式题、自适应出题，或提到自动出题/题目生成/试卷生成/考试题目/干扰项设计/难度校准时… |
| 15-04 | `language-learning-assistant` | `skill-edu-04` | 语言学习陪练与纠错。当用户要练口语、纠正语法、准备雅思托福口语、做场景对话(点餐/问路/面试)、词汇深度学习，或提到语言学习/口语练习/语法纠错/外语学习/英语学习/翻译练习/CE… |
| 15-05 | `coding-education-assistant` | `skill-edu-05` | 编程教学辅助，引导式讲解代码与调试。当用户看不懂代码逻辑、要逐行解释、程序报错要引导调试(非直接修)、学新概念(递归/面向对象)要类比可视化、推荐编程练习项目、评估代码作业质量，或… |
| 15-06 | `math-problem-solving` | `skill-edu-06` | 数学解题与推导教学。当用户遇数学难题要分步解题过程(非仅答案)、要多种解法对比、概念理解要可视化/类比、考前专题解题梳理、检查自己解题过程对错，或提到数学解题/数学辅导/解方程/几… |
| 15-07 | `academic-writing-guide` | `skill-edu-07` | 学术论文写作指导。当用户第一次写学术论文要结构指导、论文要改论证逻辑与表达、要学APA/MLA/Chicago引用格式、教师要对论文给结构化反馈、要学避免抄袭与正确改写，或提到论文… |
| 15-08 | `knowledge-graph-construction` | `skill-edu-08` | 为学科/课程构建知识图谱与先修关系图。当用户要把教材转成结构化知识图谱、梳理某学科知识结构找学习路径、为自适应学习建知识点依赖关系、识别知识点先修关系、备考整理零散知识点，或提到知… |
| 15-09 | `classroom-interaction-design` | `skill-edu-09` | 设计课堂互动活动提升参与度。当用户想在课堂加互动环节、在线课程设计互动活动、大班教学让每人参与、讨论课引导深度讨论、翻转课堂设计课前课中任务，或提到课堂互动/小组讨论/投票问答/互… |
| 15-10 | `exam-preparation-strategy` | `skill-edu-10` | 制定系统化考试备考策略。当用户距考试一段时间要复习计划、有大量错题要分析错误模式、要按间隔重复排复习时间表、考前冲刺要高效用时间、要模拟真实考试环境练习，或提到考试备考/复习计划/… |
| 15-11 | `paper-critical-analysis` | `skill-edu-11` | 论文阅读与批判性分析。当用户要快速提取论文核心信息、批判评估论文研究质量、写文献综述系统分析多篇论文、不懂论文统计方法要通俗解释、识别论文局限与未来方向，或提到论文阅读/文献分析/… |
| 15-12 | `corporate-training-design` | `skill-edu-12` | 设计企业/职业培训课程。当用户要设计新员工入职培训、把业务知识转成系统课程、提升员工某项技能(沟通/领导力/数据分析)、设计职业技能课、评估培训效果优化课程，或提到职业培训/课程设… |
| 15-13 | `gamification-design` | `skill-edu-13` | 设计教育产品游戏化机制提升参与度。当在线教育平台要提升参与/留存、教师课堂加游戏元素、企业培训设计吸引人的学习体验、学习App设计激励系统、需平衡有趣与有效，或提到游戏化/学习动机… |
| 15-14 | `learning-effectiveness-assessment` | `skill-edu-14` | 评估学习效果与分析学习数据。当教师要了解学生学习进度掌握情况、在线平台要分析用户学习行为数据、学校要预测学业表现做早期干预、培训部门要评估培训投资回报、学生要了解自己学习状态改进方… |
| 15-15 | `edtech-product-design` | `skill-edu-15` | 设计教育科技产品与学习体验。当创业团队设计新EdTech产品、产品经理优化现有教育产品学习体验、教育机构数字化转型设计在线学习平台、教师设计在线课程产品、投资方评估EdTech产品… |

## 16-ai-legal · AI 法律与合规（14 项）

> 领域详情见 [`skills/16-ai-legal/README.md`](skills/16-ai-legal/README.md)

| 编号 | name | 目录 | 何时使用 |
|------|------|------|----------|
| 16-01 | `legal-research` | `skill-legal-01` | 针对具体法律问题进行法规检索、案例检索与法律研究报告撰写。当用户需要查法条、找类案判例、分析裁判要旨、对比司法解释、做法律问题检索、说法条号、案例搜索、判例分析、跨境法律比较时使用… |
| 16-02 | `contract-review` | `skill-legal-02` | 对各类合同（买卖、服务、劳动、技术、租赁、投融资、涉外）逐条做风险识别与修改建议。当用户提到合同审查、风险识别、条款分析、违约条款、争议解决条款、合同审核、找合同坑、签不签这份合同… |
| 16-03 | `contract-drafting` | `skill-legal-03` | 根据交易需求起草合同初稿或生成合同模板，含条款设计、风险防范条款补充。当用户需要写合同、起草协议、生成合同模板、设计条款、草拟保密协议/服务合同/买卖合同时使用。覆盖合同结构、关键… |
| 16-04 | `legal-document-drafting` | `skill-legal-04` | 起草各类法律文书初稿：法律意见书、律师函、起诉状、答辩状、代理词、备忘录等。当用户需要写法律意见书、律师函、起诉状、答辩状、法律备忘录、诉讼文书时使用。覆盖文书结构、事实/理由/法… |
| 16-05 | `ip-protection` | `skill-legal-05` | 知识产权（专利、商标、著作权、商业秘密）的布局、申请思路、侵权分析与合规建议。当用户提到知识产权、专利检索/申请、商标分析/注册、版权合规、著作权、侵权分析、商业秘密保护、开源协议… |
| 16-06 | `data-privacy-compliance` | `skill-legal-06` | 个人信息保护与数据安全合规辅助：合规差距分析、隐私政策/告知同意文本、数据处理记录、隐私影响评估（PIA/DPIA）框架、跨境数据传输注意点。当用户提到数据隐私、隐私合规、个人信息… |
| 16-07 | `labor-law-advisory` | `skill-legal-07` | 劳动法与雇佣关系咨询辅助：劳动合同、解除与经济补偿、加班工资、社保合规、竞业限制、劳动仲裁思路。当用户提到劳动法、劳动合同、解除劳动合同、经济补偿N+1、加班费、社保、竞业限制、劳… |
| 16-08 | `corporate-governance-docs` | `skill-legal-08` | 起草公司治理类文档：公司章程、股东协议、董事会/股东会决议、议事规则、章程修正案。当用户提到公司章程、股东协议、董事会决议、股东会决议、议事规则、章程修正案、三会一层、股权架构时使… |
| 16-09 | `litigation-strategy-analysis` | `skill-legal-09` | 诉讼/仲裁案件策略分析：案件评估、事实与法律争点梳理、证据强弱分析、风险与成本时间评估、程序路径选择。当用户提到诉讼策略、案件评估、打不打官司、胜诉可能性、诉讼成本、诉讼周期、风险… |
| 16-10 | `regulatory-change-tracking` | `skill-legal-10` | 追踪法规/监管政策变化对业务的影响：识别新规、做合规差距分析、预警影响范围、给出整改方向。当用户提到法规监控、法规变化、合规更新、政策追踪、法规预警、合规差距、监管动态、新规影响评… |
| 16-11 | `due-diligence-assist` | `skill-legal-11` | 并购/投资尽职调查辅助：DD 清单设计、文件审查与红旗（red flag）识别、风险排查与归类、DD 报告草稿。当用户提到尽职调查、DD、文件审查、红旗识别、风险排查、并购审查、投… |
| 16-12 | `legal-translation-cross-jurisdiction` | `skill-legal-12` | 法律文本翻译与多法域合规映射：法律术语翻译、合同/法规文本翻译、跨法域概念对应、合规义务映射。当用户提到法律翻译、跨境合规、多法域、管辖区对比、法律文本翻译、合规映射、域外法规、中… |
| 16-13 | `legal-ethics-ai-boundaries` | `skill-legal-13` | 规范在法律工作中使用 AI 的伦理与边界：识别 AI 幻觉、律师职业责任、披露义务、保密义务、AI 输出审核要求、责任划分。当用户提到法律伦理、AI 幻觉、律师职业责任、披露义务、… |
| 16-14 | `legal-client-service` | `skill-legal-14` | 律所/法律团队客户服务辅助：客户接待与初步咨询整理、案件状态跟踪通报、沟通函与进展报告、计费账单草稿、服务满意度方案。当用户提到客户接待、案件状态、账单自动化、客户沟通、案件管理、… |

## 17-ai-multimodal · AI 多模态 & Agent（15 项）

> 领域详情见 [`skills/17-ai-multimodal/README.md`](skills/17-ai-multimodal/README.md)

| 编号 | name | 目录 | 何时使用 |
|------|------|------|----------|
| 17-01 | `multimodal-ai-capability-landscape` | `skill-mm-01` | 多模态 AI 模型选型与能力对比。当用户需要为项目选择视觉/音频/视频模型、对比 GPT-4o / Gemini / Claude / Qwen-VL 能力、做成本效益分析、设计混… |
| 17-02 | `ai-vision-understanding-analysis` | `skill-mm-02` | AI 视觉理解与图像结构化分析。当用户需要做图像分析、OCR 识别、图表数据提取、文档/票据解析、视觉问答、把图片转为结构化 JSON，或提到图像分析、OCR识别、图表理解、文档解… |
| 17-03 | `ai-browser-automation-agent` | `skill-mm-03` | 用 LLM 驱动浏览器自动完成网页任务。当用户需要做浏览器自动化、网页操作 Agent、竞品价格监控、批量表单填写、网页数据采集、端到端测试，或提到浏览器自动化、网页操作Agent… |
| 17-04 | `ai-multimodal-file-processing` | `skill-mm-04` | 多格式文件的统一处理管线。当用户需要做 PDF 解析、文件 OCR、Excel/CSV 处理、Word 文档理解、发票/合同/简历批量结构化、文件格式转换、档案数字化，或提到 PD… |
| 17-05 | `ai-agent-platform-selection` | `skill-mm-05` | AI Agent 开发框架选型与对比。当用户需要为新项目选择 Agent 框架、对比 CrewAI / AutoGen / LangGraph / OpenAI Swarm、做架构… |
| 17-06 | `ai-agent-memory-state-management` | `skill-mm-06` | AI Agent 的记忆与状态管理。当用户需要设计长期对话记忆、管理对话历史、做上下文压缩、向量检索记忆、MemGPT 分层记忆、会话恢复、用户画像学习，或提到 Agent记忆、状… |
| 17-07 | `ai-multi-agent-collaboration-design` | `skill-mm-07` | 多 Agent 协作系统设计。当用户需要把复杂任务拆成多 Agent 协作、设计主管-工人/辩论/流水线/层级拓扑、做多 Agent 交叉验证或投票决策，或提到多Agent系统、A… |
| 17-08 | `ai-agent-security-permission-control` | `skill-mm-08` | AI Agent 的安全防护与权限控制。当用户需要为 Agent 配置工具权限、构建代码执行沙箱、设计人在回路审批、做内容安全护栏、审计日志、多租户隔离，或提到 Agent沙箱、工… |
| 17-09 | `ai-realtime-interactive-applications` | `skill-mm-09` | AI 实时交互应用设计。当用户需要构建实时语音助手、实时视频流分析、流式文本生成、实时翻译、会议实时纪要、直播互动 AI，或提到实时语音交互、实时视频分析、流式响应、低延迟AI、端… |
| 17-10 | `ai-agent-evaluation-debugging` | `skill-mm-10` | AI Agent 的评估与调试。当用户需要分析 Agent 决策轨迹、调试工具调用失败、做性能基准测试、回归测试、成本分析、A/B 测试，或提到 Agent轨迹分析、工具调用调试、… |
| 17-11 | `ai-agent-production-deployment` | `skill-mm-11` | AI Agent 的产品化与生产部署。当用户需要把 Agent 封装为 API 服务、设计限流熔断、做成本预算控制、构建监控告警看板、灰度发布、多租户管理计费，或提到 Agent … |
| 17-12 | `ai-agent-market-analysis` | `skill-mm-12` | AI Agent 市场与竞争分析。当用户需要研判 Agent 市场趋势、分析竞争格局、做投资决策支持、产品定位、行业采用评估、商业模型设计，或提到 Agent市场趋势、Gartne… |
| 17-13 | `ai-personal-assistant-design` | `skill-mm-13` | AI 个人助理产品设计。当用户需要构建智能日历管理、邮件分类与摘要、任务规划追踪、研究辅助、每日晨间简报、跨时区日程协调，或提到个人助理、日历管理、邮件分类、任务规划、研究辅助、智… |
| 17-14 | `ai-enterprise-knowledge-assistant` | `skill-mm-14` | 企业知识库与文档问答（RAG）。当用户需要构建企业内部搜索、文档智能问答、会议摘要与行动项提取、知识库构建维护、新员工入职助手、跨部门知识共享，或提到企业搜索、文档问答、会议摘要、… |
| 17-15 | `ai-agent-ethics-governance` | `skill-mm-15` | AI Agent 的伦理与治理框架。当用户需要定义 Agent 自主决策边界、设计 AI 透明度与可解释性、构建问责框架、检测与缓解偏见、设计安全红线、做合规审查（EU AI Ac… |

---

*本目录由 `scripts/gen_catalog.py` 自动生成，基于各 SKILL.md 的 frontmatter。*