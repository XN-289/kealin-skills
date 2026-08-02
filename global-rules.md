# 全局统一规范 v2.0

> 本规范基于 [Agent Skills 官方规范](https://agentskills.io/specification) 与 Anthropic skills 实践制定。
> 详细的技能包结构标准见 [`docs/SKILL-PACKAGE-SPEC.md`](docs/SKILL-PACKAGE-SPEC.md)。

---

## 一、技能包结构（v2）

每个技能是一个**自包含的包**，目录内至少含 `SKILL.md`：

```
skill-name/
├── SKILL.md          # 必需：YAML frontmatter + 指令正文
├── examples/         # 推荐：真实输入输出样例
├── assets/           # 可选：可复用模板、配置
├── scripts/          # 可选：可执行脚本（校验/生成）
└── references/       # 可选：深度参考资料
```

### SKILL.md 必须含 YAML frontmatter

```yaml
---
name: skill-name           # 必需，小写 kebab-case，≤64 字符
description: 做什么+何时用+边界  # 必需，≤1024 字符，agent 据此自动触发
license: MIT
metadata:
  domain: 01-ai-engineering
  skill_id: "01-01"
  version: "2.0"
---
```

`description` 是 agent 自动路由的核心依据——必须写清「做什么」「何时用」「不适用边界」，并包含触发关键词。

---

## 二、内容原则

### 2.1 加什么、删什么
- **加** agent 不靠这个 skill 就会做错的内容：领域约定、踩坑、非显而易见的边界、特定工具/API。
- **删** agent 本来就知道的常识（什么是 PDF、HTTP 怎么工作）。
- 每段都问：「没有这段 agent 会做错吗？」会则留，不会则删。

### 2.2 务实优先，反对八股
- 章节按技能性质增减，不强制固定模板。
- 示例 > 描述：关键格式优先用 Few-shot 示例示范，而非散文描述。
- 模板 > 描述：输出格式用模板给出，比散文可靠。

### 2.3 安全与诚实（跨领域红线）
- **不编造**数据、案例、API、法条、资质。
- **标注时效**：价格、法规、平台规则要注明核实日期。
- **专业边界**：法律/医疗/心理/财务类必须声明「不替代专业人士」并建议转介。
- **区分事实与观点**：尤其人文社科、商业分析。

---

## 三、质量检查清单

发布前必须通过（自动化校验脚本：`python scripts/validate_skills.py`）：

- [ ] frontmatter 含 `name` 和 `description`（≤1024 字符，含做什么+何时用+边界）
- [ ] description 覆盖核心触发关键词与场景
- [ ] 正文聚焦领域知识与踩坑，无空泛套话
- [ ] 至少 1 个 examples/ 真实样例
- [ ] 有可执行的输出模板或验收标准
- [ ] 高频踩坑点来自真实经验
- [ ] UTF-8 无 BOM 编码

---

## 四、组合与嵌套

- 每个领域根目录的 `README.md` 提供领域目标、技能清单表、组合链路。
- 顶层 `catalog.md` 提供全库总览与跨领域组合建议。
- 技能间通过 `description` 互相引用（如「不用于 X，见 skill-y」）。

---

## 五、版本管理

- 主版本.次版本.修订号（如 2.0.0）
- v2.0：全库迁移到 Agent Skills 规范（frontmatter + 包结构）
- 变更记录在 `README.md` 更新日志

---

*参考：https://agentskills.io/specification · https://agentskills.io/skill-creation/best-practices · https://github.com/anthropics/skills*