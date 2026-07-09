const fs = require('fs');
const path = require('path');

const BASE = 'd:/github项目/kealin-skills/skills';

function ensureDir(dir) {
  if (!fs.existsSync(dir)) fs.mkdirSync(dir, { recursive: true });
}

function writeSkill(domainFolder, skillFolder, content) {
  const dir = path.join(BASE, domainFolder, skillFolder);
  ensureDir(dir);
  fs.writeFileSync(path.join(dir, 'SKILL.md'), content, 'utf8');
}

function skill(id, name, en, keywords, scenario, steps, bestPractice, outputFormat, exampleInput, exampleOutput, pitfalls, forbidden) {
  return `# ${name}

## 全局唯一编号

\`${id}\`

## 技能中文名称

${name}

## 英文标识

${en}

## 触发关键词

${keywords}

## 适用场景

${scenario}

### 不适用场景
- 超出本技能专业领域范围的任务
- 需要实时数据或外部API访问的场景
- 涉及个人隐私或敏感信息的处理

## 核心执行逻辑

${steps}

## 领域行业最佳实践

${bestPractice}

## 标准输出格式

${outputFormat}

## 输入输出示例

### 用户输入

${exampleInput}

### AI标准回复

${exampleOutput}

## 约束与限制

### 禁止行为

${forbidden}

### 边界条件
- 仅处理本技能定义范围内的任务
- 输出基于通用知识，不替代专业咨询
- 复杂任务建议拆分执行

### 容错机制

#### 输入缺失处理
当检测到关键信息缺失时：
→ 主动询问："请补充以下信息：[缺失字段]，例如：[示例]"

#### 需求模糊处理
当需求表述模糊时：
→ 提供选项："您的需求可能指以下哪种情况？1. [选项1] 2. [选项2] 3. [选项3]"

#### 参数错误处理
当参数格式错误时：
→ 指出问题："[参数]格式不正确，正确格式为：[格式说明]"
`;
}

// ========== 01-AI工程 ==========
const aiSkills = [
  {
    id: '01-01', name: 'Prompt工程基础模板设计', en: 'prompt-engineering-01',
    keywords: 'Prompt、提示词、模板设计、基础工程、System Prompt、角色设定',
    scenario: '适用于需要设计、优化AI提示词的场景，包括System Prompt设计、角色设定、输出格式约束等。面向AI工程师、产品经理、内容创作者。',
    steps: `### 第一步：需求分析
明确提示词的使用场景、目标模型（GPT-4/Claude/开源模型）、预期输出格式。

### 第二步：角色设计
定义AI的身份、专业领域、行为边界、语气风格。

### 第三步：指令编写
使用清晰的指令语言，包含任务描述、约束条件、输出格式、分隔符。

### 第四步：示例补充
提供2-3个Few-shot示例，覆盖典型输入输出对。

### 第五步：测试迭代
在目标模型上测试，根据输出质量调整措辞、约束、示例。`,
    bestPractice: `> 参考仓库：anthropics/skills、dair-ai/Prompt-Engineering-Guide、brexhq/prompt-engineering

### 行业标准流程
1. 明确目标模型和使用场景
2. 采用角色-任务-约束-格式四段式结构
3. 使用XML标签或Markdown分隔符划分指令区域
4. 提供正面和负面示例
5. 跨模型测试验证

### 产出规范
- System Prompt控制在500 Token以内（基础场景）
- 使用Markdown格式增强可读性
- 约束条件使用列表形式明确列出
- 输出格式使用代码块示例展示

### 高频踩坑点
| 问题 | 原因 | 解决方案 |
|------|------|----------|
| 指令过于模糊 | 缺乏具体约束 | 添加明确的行为边界和输出格式 |
| 示例与指令矛盾 | Few-shot与System Prompt冲突 | 统一指令和示例的逻辑 |
| 忽略模型差异 | 不同模型理解能力不同 | 根据目标模型调整复杂度 |
| Token溢出 | Prompt过长 | 精简指令，移除冗余内容 |

### 社区通用方案
- **四段式结构**：角色定义 → 任务描述 → 约束条件 → 输出格式（anthropics/skills推荐）
- **分隔符方案**：使用\`\`\`、---、XML标签分隔不同内容区域（dair-ai指南）
- **渐进式复杂度**：从简单任务开始，逐步增加约束和示例`,
    outputFormat: `\`\`\`markdown
# System Prompt

## 角色定义
你是[角色名称]，具备[专业领域能力]。

## 任务描述
[具体任务说明]

## 约束条件
- [约束1]
- [约束2]

## 输出格式
[格式要求]

## 示例
输入：[示例输入]
输出：[示例输出]
\`\`\``,
    exampleInput: '请为一个AI客服助手设计System Prompt，处理电商退换货咨询。',
    exampleOutput: `\`\`\`markdown
# System Prompt

## 角色定义
你是电商平台的智能客服助手，专业处理退换货咨询。

## 核心能力
- 查询订单状态
- 解读退换货政策
- 引导用户完成退换货流程
- 处理常见投诉

## 行为准则
1. 始终保持礼貌、专业的语气
2. 不确定的信息需确认后回复
3. 涉及退款金额必须准确
4. 无法处理的问题转人工

## 输出格式
- 问题确认：简要复述用户问题
- 解答方案：分步骤说明
- 后续指引：告知下一步操作

## 示例
用户：我买的衣服尺码不对，想退货
助手：
**问题确认**：您购买的衣服尺码不合适，需要申请退货。

**解答方案**：
1. 请提供您的订单号
2. 确认商品未穿洗、吊牌完整
3. 我将为您生成退货申请

**后续指引**：退货申请通过后，系统会发送退货地址和物流单号。
\`\`\``,
    pitfalls: '| 问题 | 原因 | 解决方案 |\n|------|------|----------|\n| 指令过于模糊 | 缺乏具体约束 | 添加明确的行为边界和输出格式 |\n| 示例与指令矛盾 | Few-shot与System Prompt冲突 | 统一指令和示例的逻辑 |',
    forbidden: '- 禁止在提示词中嵌入API密钥或敏感信息\n- 禁止设计诱导模型产生有害输出的指令\n- 禁止忽略模型的Token限制\n- 禁止使用歧义或双重否定的表述'
  },
  {
    id: '01-02', name: 'RAG基础检索增强生成', en: 'rag-basic-02',
    keywords: 'RAG、检索增强、知识库、基础RAG、向量检索、文档问答',
    scenario: '适用于需要构建基于文档检索的问答系统，处理知识库查询、文档总结、企业知识管理等场景。',
    steps: `### 第一步：文档加载
支持PDF、Markdown、TXT、Word等格式的文档导入，提取纯文本。

### 第二步：文本分块
按256-512 Token分块，设置10-20%重叠区间，保持语义完整性。

### 第三步：向量化
使用Embedding模型（如text-embedding-3-small）将文本块转换为向量。

### 第四步：存储索引
将向量存入向量数据库（Chroma/Pinecone/Milvus），建立检索索引。

### 第五步：检索生成
根据用户查询检索Top-K相关文档块，注入Prompt生成回答，标注来源。`,
    bestPractice: `> 参考仓库：langchain-ai/rag-from-scratch、run-llama/llama_index、chroma-core/chroma

### 行业标准流程
1. 文档预处理 → 分块 → 向量化 → 索引 → 检索 → 生成
2. 分块大小256-512 Token，重叠10-20%
3. 检索时返回相似度分数，设置阈值过滤
4. 生成时标注文档来源，支持溯源

### 产出规范
- 回答必须基于检索到的文档内容
- 未检索到相关内容时明确告知
- 标注信息来源（文件名+页码/章节）
- 区分确定性信息和推测性信息

### 高频踩坑点
| 问题 | 原因 | 解决方案 |
|------|------|----------|
| 分块过大 | 相关信息被稀释 | 控制在256-512 Token |
| 分块过小 | 上下文丢失 | 增加重叠区间至15-20% |
| 检索不准 | Embedding模型不匹配 | 统一训练和推理时的模型 |
| 幻觉回答 | 检索结果不足 | 设置相似度阈值，不足时提示 |

### 社区通用方案
- **分块策略**：RecursiveCharacterTextSplitter（LangChain推荐）
- **检索方式**：向量检索为主，关键词检索为辅
- **质量保障**：检索结果需附带相似度分数`,
    outputFormat: `\`\`\`markdown
# RAG查询结果

## 检索结果
共检索到 [N] 个相关文档片段：

### 片段1 (相似度: 0.XX)
**来源**: [文件名] 第[X]页
**内容**: [检索到的文本]

## 生成回答
基于检索到的文档内容，[回答内容]

## 参考来源
1. [文件名] - [页码/章节]
\`\`\``,
    exampleInput: '基于上传的产品文档，回答：用户如何修改账户密码？',
    exampleOutput: `\`\`\`markdown
# RAG查询结果

## 检索结果
共检索到 3 个相关文档片段：

### 片段1 (相似度: 0.92)
**来源**: user-manual.pdf 第15页
**内容**: 用户可以在"账户设置"页面找到"安全设置"选项，点击"修改密码"按钮...

### 片段2 (相似度: 0.87)
**来源**: faq.md 第8节
**内容**: Q: 忘记密码怎么办？A: 点击登录页面的"忘记密码"链接...

## 生成回答
修改账户密码的步骤：
1. 登录后进入"账户设置"
2. 选择"安全设置"
3. 点击"修改密码"
4. 输入当前密码和新密码
5. 确认修改

密码要求：至少8位，包含大小写字母和数字。

## 参考来源
1. user-manual.pdf - 第15-16页
2. faq.md - 第8节
\`\`\``,
    pitfalls: '| 问题 | 原因 | 解决方案 |\n|------|------|----------|\n| 分块过大 | 相关信息被稀释 | 控制在256-512 Token |\n| 检索不准 | Embedding模型不匹配 | 统一训练和推理时的模型 |',
    forbidden: '- 禁止在未标注来源的情况下直接输出检索内容\n- 禁止忽略文档的版权和使用权限\n- 禁止将敏感文档内容泄露给未授权用户\n- 禁止跳过文档预处理直接索引'
  },
];

// 通用技能生成器
function genSkill(id, name, en, keywords, domain, domainRef, scenario, steps, outputTpl, exIn, exOut) {
  return {
    id, name, en, keywords, scenario,
    steps: steps || `### 第一步：需求分析
明确任务目标、输入要求、预期输出。

### 第二步：信息收集
收集相关数据、参考资料、行业标准。

### 第三步：方案执行
按照标准化流程执行任务。

### 第四步：质量验证
验证输出质量，确保符合预期。

### 第五步：优化完善
根据反馈持续优化方案。`,
    bestPractice: `> 参考仓库：${domainRef}

### 行业标准流程
1. 明确任务目标和输入要求
2. 按照标准化流程执行
3. 输出符合行业规范的结果
4. 提供可追溯的来源和依据

### 产出规范
- 输出内容结构化、层次清晰
- 关键数据标注来源和时间
- 建议类内容说明适用条件和局限性
- 模板类内容附带使用说明

### 高频踩坑点
| 问题 | 原因 | 解决方案 |
|------|------|----------|
| 需求不明确 | 输入信息不足 | 主动询问补充关键信息 |
| 输出偏差 | 未遵循最佳实践 | 参考行业标准流程 |
| 效率低下 | 流程设计不合理 | 优化执行步骤 |

### 社区通用方案
- **标准化模板**：使用固定格式确保输出一致性
- **分步执行**：将复杂任务拆解为可验证的步骤
- **容错设计**：内置输入校验和异常处理逻辑`,
    outputFormat: outputTpl || `\`\`\`markdown
# ${name} 输出

## 概述
[任务背景和目标]

## 核心内容
[主要输出内容]

## 补充说明
[注意事项和使用建议]
\`\`\``,
    exampleInput: exIn || `请执行${name}相关任务：[具体需求描述]`,
    exampleOutput: exOut || `\`\`\`markdown
# ${name} 输出

## 概述
[根据需求生成的概述]

## 核心内容
[主要输出内容]

## 补充说明
[注意事项和使用建议]
\`\`\``,
    pitfalls: '| 问题 | 原因 | 解决方案 |\n|------|------|----------|\n| 需求不明确 | 输入信息不足 | 主动询问补充关键信息 |\n| 输出偏差 | 未遵循最佳实践 | 参考行业标准流程 |',
    forbidden: '- 禁止跳过需求分析直接执行\n- 禁止输出未经验证的技术方案\n- 禁止忽略安全和隐私约束\n- 禁止在不确定时给出绝对性结论'
  };
}

// AI工程其余20个
const aiRest = [
  genSkill('01-03', 'RAG高级混合检索优化', 'rag-advanced-03', '高级RAG、混合检索、重排序、优化、Hybrid Search、Re-ranking', 'AI工程', 'langchain-ai/rag-from-scratch、run-llama/llama_index'),
  genSkill('01-04', 'AI Agent架构设计', 'agent-design-04', 'Agent、架构设计、智能体、规划、ReAct、Planning', 'AI工程', 'anthropics/skills、ComposioHQ/awesome-claude-skills'),
  genSkill('01-05', 'Agent工具链编排', 'agent-tool-05', '工具链、编排、Function Call、MCP、Tool Use、工具注册', 'AI工程', 'anthropics/skills、everything-claude-code'),
  genSkill('01-06', 'Python数据处理脚本', 'python-data-06', 'Python、数据处理、脚本、清洗、Pandas、数据转换', 'AI工程', 'everything-claude-code、obra/superpowers'),
  genSkill('01-07', '批量数据集构建', 'dataset-build-07', '数据集、批量构建、训练数据、标注、数据生成、格式转换', 'AI工程', 'dair-ai/Prompt-Engineering-Guide、everything-claude-code'),
  genSkill('01-08', '模型微调方案设计', 'model-finetune-08', '微调、Fine-tune、LoRA、训练方案、SFT、RLHF', 'AI工程', 'dair-ai/Prompt-Engineering-Guide、everything-claude-code'),
  genSkill('01-09', '提示词迭代优化', 'prompt-iterate-09', '迭代优化、A/B测试、Prompt改进、评估、版本管理', 'AI工程', 'dair-ai/Prompt-Engineering-Guide、brexhq/prompt-engineering'),
  genSkill('01-10', 'AI辅助代码审查', 'code-review-10', '代码审查、Code Review、AI辅助、质量检查、重构建议', 'AI工程', 'everything-claude-code、obra/superpowers'),
  genSkill('01-11', 'API接口设计', 'api-design-11', 'API设计、RESTful、接口规范、文档生成、OpenAPI', 'AI工程', 'vercel-labs/agent-skills、everything-claude-code'),
  genSkill('01-12', 'MCP服务器开发', 'mcp-server-12', 'MCP、服务器开发、工具协议、stdio、JSON-RPC、工具注册', 'AI工程', 'anthropics/skills、everything-claude-code'),
  genSkill('01-13', '向量数据库选型与使用', 'vector-db-13', '向量数据库、Chroma、Pinecone、选型、Milvus、Qdrant', 'AI工程', 'chroma-core/chroma、run-llama/llama_index'),
  genSkill('01-14', 'Embedding模型选择与应用', 'embedding-14', 'Embedding、向量化、模型选择、文本嵌入、相似度计算', 'AI工程', 'chroma-core/chroma、dair-ai/Prompt-Engineering-Guide'),
  genSkill('01-15', '思维链提示设计', 'chain-of-thought-15', "思维链、CoT、推理链、分步思考、Let's think step by step", 'AI工程', 'dair-ai/Prompt-Engineering-Guide、brexhq/prompt-engineering'),
  genSkill('01-16', '少样本学习模板', 'few-shot-16', 'Few-shot、少样本、示例学习、In-context Learning、示例选择', 'AI工程', 'dair-ai/Prompt-Engineering-Guide、anthropics/skills'),
  genSkill('01-17', 'AI模型评估指标设计', 'eval-metric-17', '评估指标、模型评估、Benchmark、BLEU、ROUGE、人工评估', 'AI工程', 'dair-ai/Prompt-Engineering-Guide、everything-claude-code'),
  genSkill('01-18', 'LLM应用架构设计', 'llm-app-18', 'LLM应用、架构设计、系统设计、微服务、扩展性', 'AI工程', 'vercel-labs/agent-skills、everything-claude-code'),
  genSkill('01-19', 'AI工作流自动化', 'ai-workflow-19', '工作流、自动化、Pipeline、编排、DAG、任务调度', 'AI工程', 'ComposioHQ/awesome-claude-skills、everything-claude-code'),
  genSkill('01-20', '提示词安全防护', 'prompt-security-20', '安全防护、注入攻击、越狱、防护、Jailbreak、Prompt Injection', 'AI工程', 'dair-ai/Prompt-Engineering-Guide、anthropics/skills'),
  genSkill('01-21', '模型部署方案', 'model-deploy-21', '部署、上线、推理优化、服务化、vLLM、TGI、量化', 'AI工程', 'everything-claude-code、vercel-labs/agent-skills'),
  genSkill('01-22', 'AI产品技术规格文档', 'ai-product-spec-22', '技术规格、TRD、AI产品、文档、技术方案、架构文档', 'AI工程', 'vercel-labs/agent-skills、everything-claude-code'),
];

// ========== 02-产品设计 ==========
const productAll = [
  genSkill('02-01', '产品需求文档撰写', 'prd-write-01', 'PRD、需求文档、产品文档、功能描述、验收标准', '产品设计', 'vercel-labs/agent-skills、ComposioHQ/awesome-claude-skills'),
  genSkill('02-02', '产品原型设计思路', 'prototype-02', '原型设计、交互、Wireframe、信息架构、用户流程', '产品设计', 'vercel-labs/agent-skills'),
  genSkill('02-03', '竞品分析报告', 'competitor-03', '竞品分析、竞争对手、对比、SWOT、差异化', '产品设计', 'vercel-labs/agent-skills、ComposioHQ/awesome-claude-skills'),
  genSkill('02-04', '用户调研方案', 'user-research-04', '用户调研、访谈、问卷、需求挖掘、用户画像', '产品设计', 'vercel-labs/agent-skills'),
  genSkill('02-05', '市场分析报告', 'market-analysis-05', '市场分析、行业报告、趋势、市场规模、增长预测', '产品设计', 'vercel-labs/agent-skills、ComposioHQ/awesome-claude-skills'),
  genSkill('02-06', '产品战略规划', 'product-strategy-06', '产品战略、规划、路线图、OKR、产品定位', '产品设计', 'vercel-labs/agent-skills'),
  genSkill('02-07', 'AI产品方案设计', 'ai-product-07', 'AI产品、方案设计、智能化、AI能力、落地场景', '产品设计', 'vercel-labs/agent-skills、anthropics/skills'),
  genSkill('02-08', '简历优化撰写', 'resume-write-08', '简历、求职、CV、优化、STAR法则、量化成果', '产品设计', 'obra/superpowers、ComposioHQ/awesome-claude-skills'),
  genSkill('02-09', '面试准备辅导', 'interview-prep-09', '面试、准备、模拟、辅导、行为面试、技术面试', '产品设计', 'obra/superpowers、ComposioHQ/awesome-claude-skills'),
  genSkill('02-10', '职业规划方案', 'career-plan-10', '职业规划、发展路径、转型、技能盘点、成长计划', '产品设计', 'obra/superpowers、ComposioHQ/awesome-claude-skills'),
  genSkill('02-11', 'PRD评审检查', 'prd-review-11', 'PRD评审、检查清单、质量、完整性、可行性', '产品设计', 'vercel-labs/agent-skills'),
  genSkill('02-12', '数据指标体系设计', 'data-metric-12', '数据指标、北极星、指标体系、AARRR、漏斗分析', '产品设计', 'vercel-labs/agent-skills'),
  genSkill('02-13', 'A/B测试方案', 'ab-test-13', 'A/B测试、实验设计、分流、显著性、样本量', '产品设计', 'vercel-labs/agent-skills'),
  genSkill('02-14', '用户故事编写', 'user-story-14', '用户故事、Agile、Scrum、验收标准、INVEST原则', '产品设计', 'vercel-labs/agent-skills'),
  genSkill('02-15', '产品路线图', 'product-roadmap-15', '路线图、Roadmap、版本规划、里程碑、优先级', '产品设计', 'vercel-labs/agent-skills'),
  genSkill('02-16', '行业调研报告', 'industry-research-16', '行业调研、深度研究、报告、产业链、竞争格局', '产品设计', 'vercel-labs/agent-skills、ComposioHQ/awesome-claude-skills'),
  genSkill('02-17', '商业模式画布', 'biz-model-17', '商业模式、画布、盈利、商业计划、价值主张', '产品设计', 'vercel-labs/agent-skills'),
  genSkill('02-18', '产品上线方案', 'product-launch-18', '上线、发布、灰度、发布计划、回滚方案', '产品设计', 'vercel-labs/agent-skills'),
];

// ========== 03-内容自媒体 ==========
const contentAll = [
  genSkill('03-01', '短视频脚本撰写', 'short-video-script-01', '短视频、脚本、抖音、快手、分镜、节奏', '内容创作', 'f/awesome-chatgpt-prompts、yigitkonuk/instagram-caption-generator'),
  genSkill('03-02', '小红书文案创作', 'xiaohongshu-02', '小红书、种草、笔记、文案、封面、标签', '内容创作', 'f/awesome-chatgpt-prompts、yigitkonuk/instagram-caption-generator'),
  genSkill('03-03', '公众号文章撰写', 'wechat-article-03', '公众号、微信、文章、推文、排版、阅读量', '内容创作', 'f/awesome-chatgpt-prompts'),
  genSkill('03-04', '选题策划', 'topic-selection-04', '选题、策划、热点、内容规划、日历、爆款', '内容创作', 'f/awesome-chatgpt-prompts'),
  genSkill('03-05', '标题优化', 'headline-write-05', '标题、优化、点击率、吸引力、数字、悬念', '内容创作', 'f/awesome-chatgpt-prompts'),
  genSkill('03-06', '内容日历规划', 'content-calendar-06', '内容日历、排期、发布计划、频率、主题分配', '内容创作', 'f/awesome-chatgpt-prompts'),
  genSkill('03-07', '流量数据分析', 'traffic-analysis-07', '流量、数据分析、转化率、ROI、归因分析', '内容创作', 'f/awesome-chatgpt-prompts'),
  genSkill('03-08', '图文排版设计', 'image-text-layout-08', '排版、图文、设计、美化、配图、视觉', '内容创作', 'f/awesome-chatgpt-prompts'),
  genSkill('03-09', '个人IP打造', 'ip-build-09', 'IP打造、个人品牌、人设、定位、差异化', '内容创作', 'f/awesome-chatgpt-prompts'),
  genSkill('03-10', '营销文案撰写', 'copywriting-10', '营销文案、广告、转化、销售、痛点、卖点', '内容创作', 'f/awesome-chatgpt-prompts'),
  genSkill('03-11', '故事脚本创作', 'script-storytelling-11', '故事、脚本、叙事、编剧、冲突、节奏', '内容创作', 'f/awesome-chatgpt-prompts'),
  genSkill('03-12', '直播脚本设计', 'live-stream-script-12', '直播、脚本、带货、互动、话术、节奏', '内容创作', 'f/awesome-chatgpt-prompts'),
  genSkill('03-13', '社群运营方案', 'community-ops-13', '社群、运营、私域、用户增长、活跃度、转化', '内容创作', 'f/awesome-chatgpt-prompts'),
  genSkill('03-14', '品牌调性定义', 'brand-voice-14', '品牌调性、Voice、风格指南、语言规范、一致性', '内容创作', 'f/awesome-chatgpt-prompts'),
  genSkill('03-15', '内容多平台改编', 'content-repurpose-15', '多平台、改编、内容复用、一鱼多吃、适配', '内容创作', 'f/awesome-chatgpt-prompts'),
  genSkill('03-16', 'SEO优化内容', 'seo-content-16', 'SEO、搜索引擎、优化、关键词、排名、收录', '内容创作', 'f/awesome-chatgpt-prompts'),
  genSkill('03-17', '邮件营销文案', 'email-marketing-17', '邮件营销、EDM、Newsletter、打开率、点击率', '内容创作', 'f/awesome-chatgpt-prompts'),
  genSkill('03-18', '新闻稿撰写', 'press-release-18', '新闻稿、PR、发布、媒体、通稿、新闻通气会', '内容创作', 'f/awesome-chatgpt-prompts'),
  genSkill('03-19', '播客脚本创作', 'podcast-script-19', '播客、Podcast、音频、脚本、访谈、串词', '内容创作', 'f/awesome-chatgpt-prompts'),
  genSkill('03-20', '内容审计优化', 'content-audit-20', '内容审计、优化、质量检查、更新、归档', '内容创作', 'f/awesome-chatgpt-prompts'),
];

// ========== 04-经济学 ==========
const econAll = [
  genSkill('04-01', '统计学习刷题', 'stat-practice-01', '统计、刷题、概率、假设检验、回归分析、置信区间', '经济学', 'akshare/akshare、fredapi、pandas-datareader'),
  genSkill('04-02', '经济学论文写作', 'paper-write-02', '论文写作、经济学、学术、摘要、文献引用、实证分析', '经济学', 'akshare/akshare、fredapi'),
  genSkill('04-03', '宏观经济分析', 'macro-analysis-03', '宏观经济、GDP、通胀、政策、利率、货币政策', '经济学', 'akshare/akshare、fredapi、pandas-datareader'),
  genSkill('04-04', '微观经济分析', 'micro-analysis-04', '微观经济、供需、弹性、市场、消费者行为、厂商理论', '经济学', 'akshare/akshare、fredapi'),
  genSkill('04-05', '经济数据推演', 'data-derive-05', '数据推演、预测、趋势、建模、时间序列、指标解读', '经济学', 'akshare/akshare、fredapi、pandas-datareader'),
  genSkill('04-06', '经济报告撰写', 'econ-report-06', '经济报告、分析报告、研判、数据解读、政策建议', '经济学', 'akshare/akshare、fredapi'),
  genSkill('04-07', '经济模型解读', 'econ-model-07', '经济模型、IS-LM、AD-AS、Solow、模型假设、适用条件', '经济学', 'fredapi、pandas-datareader'),
  genSkill('04-08', '政策效应分析', 'policy-analysis-08', '政策分析、效应评估、影响、传导机制、时滞', '经济学', 'fredapi、akshare/akshare'),
  genSkill('04-09', '财务报表分析', 'fin-statement-09', '财务报表、三表分析、财务指标、偿债能力、盈利能力', '经济学', 'akshare/akshare、tushare'),
  genSkill('04-10', '计量经济学方法', 'econometrics-10', '计量经济学、回归、面板数据、工具变量、因果推断', '经济学', 'fredapi、pandas-datareader'),
  genSkill('04-11', '经济文献综述', 'econ-literature-11', '文献综述、经济学、学术梳理、研究脉络、前沿', '经济学', 'fredapi、akshare/akshare'),
  genSkill('04-12', '经济学演示文稿', 'econ-presentation-12', '演示文稿、PPT、经济学展示、数据可视化、汇报', '经济学', 'akshare/akshare、fredapi'),
  genSkill('04-13', '经济学术语表', 'econ-glossary-13', '术语表、经济学、专业词汇、定义、英中对照', '经济学', 'fredapi、akshare/akshare'),
  genSkill('04-14', '经济案例分析', 'econ-case-study-14', '案例分析、经济学、实例、理论应用、政策效果', '经济学', 'akshare/akshare、fredapi'),
  genSkill('04-15', '经济学备考提纲', 'econ-exam-prep-15', '备考、提纲、经济学考试、知识点、真题解析', '经济学', 'fredapi、akshare/akshare'),
];

// ========== 05-人文社科 ==========
const humanAll = [
  genSkill('05-01', '哲学文本解读', 'philo-text-01', '哲学、文本解读、经典、诠释、概念分析、论证重构', '人文社科', 'dair-ai/Prompt-Engineering-Guide、obra/superpowers'),
  genSkill('05-02', '社会学调研设计', 'soci-survey-02', '社会学、调研、问卷、方法、抽样、信效度', '人文社科', 'dair-ai/Prompt-Engineering-Guide、obra/superpowers'),
  genSkill('05-03', '政治理论分析', 'polit-theory-03', '政治理论、分析、思想、比较、意识形态、权力', '人文社科', 'dair-ai/Prompt-Engineering-Guide、obra/superpowers'),
  genSkill('05-04', '思辨写作指导', 'critical-write-04', '思辨、写作、批判性思维、论证、逻辑、反驳', '人文社科', 'dair-ai/Prompt-Engineering-Guide、obra/superpowers'),
  genSkill('05-05', '学术书单梳理', 'book-list-05', '书单、学术、推荐、梳理、经典、前沿', '人文社科', 'obra/superpowers、ComposioHQ/awesome-claude-skills'),
  genSkill('05-06', '哲学思维训练', 'philo-think-06', '哲学思维、训练、逻辑、辩证、苏格拉底、思想实验', '人文社科', 'dair-ai/Prompt-Engineering-Guide'),
  genSkill('05-07', '社会案例分析', 'soci-case-07', '社会案例、分析、现象、解读、理论框架、田野观察', '人文社科', 'dair-ai/Prompt-Engineering-Guide、obra/superpowers'),
  genSkill('05-08', '政治制度比较', 'polit-compare-08', '政治制度、比较、体制、分析、民主、威权', '人文社科', 'dair-ai/Prompt-Engineering-Guide'),
  genSkill('05-09', '学术论文写作', 'academic-write-09', '学术论文、写作、规范、人文、注释、引用', '人文社科', 'dair-ai/Prompt-Engineering-Guide、obra/superpowers'),
  genSkill('05-10', '文献综述撰写', 'literature-review-10', '文献综述、综述、梳理、总结、研究脉络、gap', '人文社科', 'dair-ai/Prompt-Engineering-Guide、obra/superpowers'),
  genSkill('05-11', '伦理学分析', 'ethics-analysis-11', '伦理学、道德、分析、应用、功利主义、义务论', '人文社科', 'dair-ai/Prompt-Engineering-Guide'),
  genSkill('05-12', '历史语境解读', 'history-context-12', '历史语境、解读、背景、脉络、时代精神、史料', '人文社科', 'dair-ai/Prompt-Engineering-Guide'),
  genSkill('05-13', '社会统计分析', 'social-stat-13', '社会统计、分析、数据、社科、SPSS、问卷分析', '人文社科', 'obra/superpowers、dair-ai/Prompt-Engineering-Guide'),
  genSkill('05-14', '人文学科演示', 'humanities-present-14', '演示、人文、展示、汇报、学术报告、海报', '人文社科', 'obra/superpowers'),
  genSkill('05-15', '论文答辩准备', 'thesis-defense-15', '论文答辩、准备、PPT、陈述、问答、技巧', '人文社科', 'obra/superpowers'),
];

// ========== 06-学生工具 ==========
const studentAll = [
  genSkill('06-01', '笔记整理', 'note-organize-01', '笔记、整理、归纳、结构化、康奈尔、大纲', '学生工具', 'obra/superpowers、ComposioHQ/awesome-claude-skills'),
  genSkill('06-02', '思维导图生成', 'mindmap-02', '思维导图、脑图、结构化、知识梳理、Mermaid', '学生工具', 'obra/superpowers、ComposioHQ/awesome-claude-skills'),
  genSkill('06-03', '考点背诵提纲', 'exam-outline-03', '考点、背诵、提纲、复习、重点、记忆法', '学生工具', 'obra/superpowers'),
  genSkill('06-04', '文献批量总结', 'lit-summary-04', '文献、批量总结、摘要、综述、PDF、提取', '学生工具', 'obra/superpowers、ComposioHQ/awesome-claude-skills'),
  genSkill('06-05', '日程规划', 'schedule-plan-05', '日程、规划、时间管理、计划、番茄钟、优先级', '学生工具', 'obra/superpowers'),
  genSkill('06-06', '学习计划制定', 'study-plan-06', '学习计划、制定、目标、执行、里程碑、复盘', '学生工具', 'obra/superpowers'),
  genSkill('06-07', '论文查重修改', 'essay-check-07', '论文查重、修改、降重、优化、改写、引用规范', '学生工具', 'obra/superpowers、dair-ai/Prompt-Engineering-Guide'),
  genSkill('06-08', '词汇积累', 'vocab-build-08', '词汇、积累、背诵、记忆、词根、语境', '学生工具', 'obra/superpowers'),
  genSkill('06-09', '数学题解题', 'math-solve-09', '数学、解题、步骤、讲解、公式、思路', '学生工具', 'obra/superpowers、dair-ai/Prompt-Engineering-Guide'),
  genSkill('06-10', '演示文稿制作', 'presentation-10', 'PPT、演示文稿、制作、汇报、设计、排版', '学生工具', 'obra/superpowers、ComposioHQ/awesome-claude-skills'),
];

// ========== 07-健身健康 ==========
const fitnessAll = [
  genSkill('07-01', '减脂热量计算', 'calorie-calc-01', '热量、计算、TDEE、减脂、基础代谢、热量缺口', '健身健康', 'wger-project/wger、openfoodfacts、myfitnesspal-api'),
  genSkill('07-02', '训练计划制定', 'training-plan-02', '训练计划、健身、力量、有氧、分化、渐进超负荷', '健身健康', 'wger-project/wger、openfoodfacts'),
  genSkill('07-03', '饮食搭配方案', 'diet-match-03', '饮食、搭配、营养、食谱、宏量营养素、备餐', '健身健康', 'openfoodfacts、myfitnesspal-api'),
  genSkill('07-04', '体脂管理', 'bodyfat-manage-04', '体脂、管理、监测、目标、体脂率、围度', '健身健康', 'wger-project/wger、myfitnesspal-api'),
  genSkill('07-05', '运动复盘分析', 'workout-review-05', '运动复盘、分析、进步、调整、训练日志、数据', '健身健康', 'wger-project/wger、myfitnesspal-api'),
];

// 写入所有文件
const domainMap = {
  'AI工程': '01-ai-engineering',
  '产品设计': '02-product-design',
  '内容创作': '03-content-media',
  '经济学': '04-economy-academy',
  '人文社科': '05-humanity-study',
  '学生工具': '06-student-tools',
  '健身健康': '07-fitness-health',
};

let count = 0;

function writeAll(skills, domain) {
  for (const s of skills) {
    const folder = `skill-${s.en}`;
    const content = skill(s.id, s.name, s.en, s.keywords, s.scenario, s.steps, s.bestPractice, s.outputFormat, s.exampleInput, s.exampleOutput, s.pitfalls, s.forbidden);
    writeSkill(domainMap[domain], folder, content);
    count++;
  }
}

writeAll([...aiSkills, ...aiRest], 'AI工程');
writeAll(productAll, '产品设计');
writeAll(contentAll, '内容创作');
writeAll(econAll, '经济学');
writeAll(humanAll, '人文社科');
writeAll(studentAll, '学生工具');
writeAll(fitnessAll, '健身健康');

console.log(`✅ 成功生成 ${count} 个技能文档`);
