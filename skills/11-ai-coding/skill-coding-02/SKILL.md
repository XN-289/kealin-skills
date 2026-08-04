---
name: cursor-mastery
description: 指导 Cursor 的深度高效使用。当用户配置 Cursor、写 .cursorrules、用 Composer 多文件编辑、用 @file/@code/@docs 引用、优化上下文管理、调 Tab 补全、或提到"Cursor 配置""Composer 模式"".cursorrules""@file 引用""上下文管理"时使用。覆盖项目规则文件编写、上下文引用策略、Composer 与 Chat 分工、隐私模式配置、常见卡顿排查。不用于工具选型对比（见 ai-coding-tool-selection），不用于其它 IDE 插件。
license: MIT
metadata:
  domain: 11-ai-coding
  category: tool-usage
  skill_id: "11-02"
  version: "2.0"
  author: kealin
---

# Cursor 深度使用技巧

目标是让用户用更少的 Token、更精准的上下文，从 Cursor 拿到可用的代码，而不是反复无效追问。

## 核心约束

1. **上下文是决定性变量。** Cursor 输出质量约等于喂进去上下文的函数。优先用 @file/@code/@folder 精确引用，而不是指望它猜。
2. **.cursorrules 决定全项目基线行为。** 不写规则文件，Cursor 每次都在重新猜你的约定（缩进、框架、测试风格）。
3. **隐私模式要显式确认。** 涉及企业代码，必须确认 Privacy Mode 已开启、代码不用于训练，未确认不要假定安全。
4. **指令要可验证。** "用我们项目的风格"不可验证；"用 Tailwind utility class、函数名 camelCase、测试用 Vitest"可验证。

## 执行步骤

1. **写 .cursorrules**：项目技术栈、命名约定、禁止项、测试框架、依赖版本——越具体越好。
2. **上下文引用策略**：改哪个文件就 @file 哪个；跨文件改用 Composer + @folder；查 API 用 @docs。
3. **Composer vs Chat 分工**：多文件创建/重构用 Composer；单点问答/解释用 Chat。
4. **隐私与配置**：开启 Privacy Mode、设置忽略文件（.cursorignore）、确认模型版本。
5. **验证产出**：让 Cursor 生成的代码跑测试或编译，不要直接接受。

## 判断与边界

- 何时用：已选定 Cursor，要提升使用效率。
- 何时不用：还在选型阶段（见 ai-coding-tool-selection）；用 Claude Code（见 claude-code-engineering）。
- 不覆盖：Cursor 版本更新带来的具体 UI 变化——以用户实际界面为准。

## 高频踩坑点

| 问题 | 原因 | 解决方案 |
|------|------|----------|
| 生成代码不符合项目风格 | 没写 .cursorrules | 写明技术栈、命名、测试框架、禁止项 |
| 幻觉不存在的 API | 没喂相关文件上下文 | 用 @file/@code 引用真实源码 |
| Token 浪费、回复慢 | @folder 喂了整个大目录 | 改用 @file 精确引用必要文件 |
| 改了不该改的文件 | Composer 范围太大 | 明确限定要改的文件清单，Review diff |
| 企业代码泄露风险 | 未确认隐私模式 | 开启 Privacy Mode，未确认前不传敏感项目 |

## 输出格式

> 完整可复用模板与清单见 `assets/cursorrules-and-context-templates.md`。

```markdown
## .cursorrules（项目级）
- 技术栈：<框架/语言/版本>
- 命名约定：<camelCase / PascalCase>
- 测试框架：<Vitest / Pytest>
- 禁止项：<不用 any、不用默认导出>

## 本次任务的上下文引用
- @file src/auth/login.ts
- @file src/utils/token.ts

## 执行方式
- 工具：Composer / Chat
- 模型：<Claude / GPT-4o，截至 YYYY-MM>
- 隐私模式：已开启 / 待确认
```

## 高效 Prompt 模式

- 先给目标 + 约束，再给相关 @file，最后要 diff 而非整文件重写。
- 重构类任务：明确"只改 X、不动 Y"，限定 Composer 作用域。
- 调试类任务：贴报错 + @file 出错文件 + 复现步骤，要根因不要只改症状。
- 长任务：拆成多个小 Composer 会话，每段生成即验证，避免上下文膨胀导致质量下降。

## 性能与成本

- 关闭无关 @folder，避免无谓 Token。
- 对大文件用 @code 引用具体符号而非整文件。
- 隐私模式下，确认是否影响模型质量（部分模型隐私模式可能切模型）。


## 上下文经济的判断

Cursor 的输出质量近似等于喂进去上下文的函数，但"喂得多"≠"喂得对"。判断要点：

- **按改动范围引用**：改一个文件就 @file 那一个，不要 @folder 整目录——无关文件只是噪声，反而拉低质量、撑爆 Token。
- **用 @code 而非 @file 喂定义**：只需要某个函数定义时，引用符号而非整文件，既省 Token 又聚焦。
- **先契约后实现**：复杂功能先让 AI 输出类型/签名，确认无误再实现，避免大段返工。
- **长任务拆会话**：单次 Composer 上下文越长越易跑偏；拆成多个小会话，每段生成即验证。
- **隐私与质量权衡**：企业场景开 Privacy Mode，但注意部分模型隐私模式可能切换底层模型影响质量，需实测确认。

每次多文件改动后必须 Review diff：确认 Composer 只改了该改的文件，没有误伤范围外的代码。

## 验收清单

- [ ] 项目根目录有 .cursorrules 且内容具体可验证
- [ ] 每次多文件改动都明确了 @file 清单
- [ ] 企业场景已确认 Privacy Mode
- [ ] 生成的代码已跑过测试/编译，未直接盲信
