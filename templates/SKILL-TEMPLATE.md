# SKILL.md 标准模板（v2）

> 复制此模板创建新技能。完整规范见 [`docs/SKILL-PACKAGE-SPEC.md`](../docs/SKILL-PACKAGE-SPEC.md)。

---

## 目录结构

```
skill-name/            # 目录名 = frontmatter 的 name
├── SKILL.md           # 必需
├── examples/          # 推荐：真实输入输出样例
└── assets/            # 可选：可复用模板
```

## SKILL.md 模板

```markdown
---
name: skill-name
description: 一句话说明这个 skill 做什么、什么时候该用它。包含具体关键词帮助 agent 识别相关任务，并写明不适用边界。≤1024 字符。
license: MIT
metadata:
  domain: 01-ai-engineering
  skill_id: "01-XX"
  version: "2.0"
  author: kealin
---

# 技能标题

一句话点明核心目标与价值取向。

## 核心约束
1. **不可妥协的规则 1。** 简要说明。
2. **不可妥协的规则 2。** 简要说明。
3. **边界。** 不做什么。

## 执行步骤

### 1. 第一步
信息不足时主动问（最多 3 个关键问题）。

### 2. 第二步
动作 + 产出。

## 高频踩坑点

| 问题 | 原因 | 解决方案 |
|------|------|----------|
| 常见错误 | 根因 | 修正 |

## 输出格式

```yaml
# 用模板给出期望产出结构
field: <值>
```

## 验收清单

- [ ] 检查项 1
- [ ] 检查项 2
```

## 编写要点

- **description 是重中之重**：agent 靠它自动触发，要写清「做什么 + 何时用 + 边界 + 关键词」。
- **聚焦 agent 会做错的事**：砍掉模型已知的常识，保留领域专属的约定、踩坑、边界。
- **示例 > 描述**：关键格式用 Few-shot 示例，输出格式用模板。
- **每个 skill 配 examples/**：放 1 个真实输入输出 JSON 样例。

## 校验

```bash
python scripts/validate_skills.py
```