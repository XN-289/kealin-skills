# Skill 包结构规范 v2.0

> 本规范基于 [Agent Skills 官方规范](https://agentskills.io/specification) 与 Anthropic skills 仓库实践制定。
> 这是 kealin-skills 全库统一的技能打包标准，所有技能必须遵守。

---

## 一、设计哲学

一个 skill = 一个自包含的、可被 AI agent 自动加载的**能力包**。它要回答三个问题：

1. **我做什么、何时启用**（写在 frontmatter 的 `description` 里，agent 据此自动触发）
2. **怎么做**（写在 SKILL.md 正文里，给出务实、可执行的步骤与边界）
3. **做到什么程度算好**（用 examples / showcase 给出真实输入输出样例）

### 与旧版的根本区别

| 维度 | 旧版（v1 脚本批量生成） | 新版（v2 规范化包） |
|------|------------------------|---------------------|
| 元数据 | 散落在正文 `## 全局唯一编号` 等 | YAML frontmatter（name/description/metadata） |
| 触发机制 | 无，靠人记忆关键词 | agent 根据 description 自动匹配触发 |
| 内容来源 | 模板填充，同质化 | 领域真实经验 + 踩坑修正 |
| 包结构 | 单文件 SKILL.md | SKILL.md + scripts/ + examples/ + assets/ + showcase/ |
| 组合关系 | 无 | 领域 README 描述技能间组合与链路 |
| 可执行性 | 纯文字流程 | 可附带校验/生成脚本 |

---

## 二、目录结构

每个技能是一个独立目录，目录名 = frontmatter 的 `name`：

```
skill-name/                  # 目录名必须与 name 字段一致，小写 kebab-case
├── SKILL.md                 # 必需：frontmatter + 指令正文
├── scripts/                 # 可选：可执行脚本（校验、生成、转换）
│   └── *.py / *.js
├── examples/                # 推荐：真实输入输出样例（JSON/MD）
│   └── *.json
├── assets/                  # 可选：模板、引用资料、配置
│   └── template.md
├── showcase/                # 可选：完整成品样例
│   └── sample-output.md
└── references/              # 可选：深度参考资料（按需加载，避免撑爆上下文）
    └── *.md
```

**最小可用包**：只需要 `SKILL.md`。其它目录按需添加——当一个能力确实需要脚本或样例时再加，不要为了形式而空建目录。

---

## 三、SKILL.md 格式

### 3.1 必需的 YAML frontmatter

```markdown
---
name: skill-name
description: 一句话说明这个 skill 做什么、什么时候该用它。包含具体关键词帮助 agent 识别相关任务。≤1024 字符。
license: MIT
metadata:
  domain: 01-ai-engineering
  category: prompt-engineering
  version: "2.0"
  author: kealin
---
```

字段要求（遵循官方 spec）：

- **`name`**（必需）：1-64 字符，小写字母/数字/连字符，不得以连字符开头或结尾，不得有连续连字符，**必须等于目录名**。
- **`description`**（必需，≤1024 字符）：必须同时说明「做什么」和「何时用」，包含能触发该技能的关键词与场景。这是 agent 自动路由的核心依据，要写得具体而非空泛。明确写出**不适用**的边界，避免误触发。
- **`license`**（可选）：许可证。
- **`compatibility`**（可选，≤500 字符）：环境要求（如需要 Python 3.10+、需要网络）。
- **`metadata`**（可选）：键值对，用于分类、版本等。

### 3.2 正文结构（务实优先，反对模板八股）

正文应当聚焦「agent 不靠这个 skill 就会做错、或做不好的事」。砍掉 agent 本来就知道的内容。推荐章节：

```markdown
# 技能标题

一句话点明核心目标与价值取向（例：目标是帮助真实读者完成任务，而不是机械堆词）。

## 基本原则 / 核心约束
3-5 条不可妥协的规则。优先写「不做什么」边界。

## 执行步骤
分步骤的工作流，每步说明输入、动作、产出。信息不足时主动问 ≤3 个关键问题。

## 判断与边界
何时用 / 何时不用本技能；与相邻技能的分工。

## 高频踩坑点（Gotchas）
表格或列表：常见错误 → 原因 → 修正。这是 skill 最有价值的部分。

## 输出格式
用模板给出期望产出结构（模板比散文描述更可靠）。

## 校验 / 验收
执行完如何自检（脚本、清单、或对照参考）。
```

> 章节可按技能性质增减。原则：**每一段都问「没有这段 agent 会做错吗」，会则留，不会则删。**

---

## 四、质量检查清单

发布前必须通过：

- [ ] frontmatter 含 `name`（=目录名）和 `description`（≤1024 字符，含做什么+何时用+边界）
- [ ] description 覆盖核心触发关键词与场景
- [ ] 正文聚焦 agent 不知道的领域知识与踩坑，无空泛套话
- [ ] 至少 1 个 examples/ 真实样例（推荐）
- [ ] 有可执行的输出模板或验收标准
- [ ] 高频踩坑点来自真实经验，非臆造
- [ ] 如有可复用逻辑，提供 scripts/ 脚本

---

## 五、组合与嵌套关系

技能不应孤立。每个领域根目录的 `README.md` 提供：

1. **领域目标**：这个领域解决什么大问题。
2. **技能地图**：技能间的链路与组合（哪个先做、哪个承接、哪个可并行）。
3. **技能清单表**：name、一句话职责、关键触发词。

跨领域组合在顶层 `catalog.md` 用「推荐组合」段落描述。

---

*参考：https://agentskills.io/specification · https://agentskills.io/skill-creation/best-practices · https://github.com/anthropics/skills*
