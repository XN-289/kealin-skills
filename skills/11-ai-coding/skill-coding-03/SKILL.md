---
name: claude-code-engineering
description: 指导 Claude Code 的工程化使用。当用户配置 CLAUDE.md、跑 headless/非交互模式、集成 MCP、配 Hooks、把 Claude Code 接入 CI/CD、写自动化脚本、或提到"Claude Code""CLAUDE.md""MCP 集成""headless 模式""CI/CD 集成""Hooks"时使用。覆盖项目记忆文件、权限与沙箱、MCP 工具接入、CI 中的 headless 调用、Hook 钩子自动化。不用于 Cursor（见 cursor-mastery），不用于多 Agent 框架编排（见 multi-agent-coding-collaboration）。
license: MIT
metadata:
  domain: 11-ai-coding
  category: tool-usage
  skill_id: "11-03"
  version: "2.0"
  author: kealin
---

# Claude Code 工程化使用

目标是把 Claude Code 当成一个可脚本化、可审计、可接入流水线的工程工具，而不是只当聊天框。

## 核心约束

1. **CLAUDE.md 是项目记忆。** 不写它，每次会话都要重新解释约定、目录结构、测试命令。优先把"不变的项目事实"写进去。
2. **权限即安全边界。** 文件系统/网络/命令执行权限按最小化授予；CI 中尤其要限制可写路径，禁止递归删除等危险操作。
3. **headless 必须可复现。** CI 调用要固定模型版本、固定输入、固定输出校验，不能依赖交互式追问。
4. **Hook 不要做静默破坏性操作。** 钩子里的删除/移动/提交必须可审计、可回滚。

## 执行步骤

1. **写 CLAUDE.md**：项目目标、目录结构、关键命令（构建/测试/lint）、约定、已知坑。
2. **权限与沙箱**：明确允许/拒绝的路径与命令；CI 用只读 + 指定输出目录。
3. **MCP 接入**：按需挂载工具服务器（数据库、搜索、浏览器），优先官方/可信实现，验证其权限范围。
4. **headless/CI 集成**：用非交互模式，传入明确任务，输出结构化结果（diff/报告），流水线做验收。
5. **Hooks 自动化**：在提交/合并等节点挂钩子（格式化、测试、生成文档），保持幂等。
6. **审计与回滚**：所有自动改动落 diff，可 review、可 revert。

## 判断与边界

- 何时用：用 Claude Code 做项目级开发、CI 自动化、工具扩展。
- 何时不用：用 Cursor（见 cursor-mastery）；要编排多个 Agent（见 multi-agent-coding-collaboration）。
- 边界：Claude Code 的具体 CLI 参数/版本特性会变，引用时标"截至 YYYY-MM"，让用户以本地 --help 为准。

## 高频踩坑点

| 问题 | 原因 | 解决方案 |
|------|------|----------|
| 每次会话重复解释项目 | 没写 CLAUDE.md | 写项目目标/目录/命令/约定/已知坑 |
| CI 里误删文件 | 权限过大 | 最小化权限，禁止递归删除，限定输出目录 |
| headless 输出不稳定 | 依赖交互追问 | 固定输入与模型版本，输出结构化结果并校验 |
| MCP 工具越权 | 未审查权限范围 | 只挂可信实现，验证其可访问的资源 |
| Hook 静默改代码无法回滚 | 没落 diff | 所有自动改动可审计、可 revert |

## 输出格式

```markdown
## CLAUDE.md 要点
- 项目目标 / 目录结构 / 构建测试命令 / 约定 / 已知坑

## 权限配置
- 可写：<目录>
- 禁止：<递归删除、网络外联>

## CI 集成（headless）
- 命令：<claude-code 非交互调用>
- 模型：<截至 YYYY-MM>
- 输出：<diff / 报告>，流水线做验收

## Hooks
- 触发点：<提交/合并>
- 动作：<格式化/测试，幂等>
```

## CLAUDE.md 写作要点

只写"不变的、AI 不读就会做错的项目事实"：

- 构建与测试命令（具体到 `pnpm test --filter` 这种级别）。
- 目录约定（哪放业务、哪放工具、哪放测试）。
- 禁止项（不改 lockfile、不动 generated 文件、不提交 secrets）。
- 已知坑（某依赖在某 Node 版本有 bug、某接口需特殊鉴权）。

不要写会被频繁改的临时状态，也不要写 AI 本来就知道的通用编程常识。

## CI 中的可观测性

headless 运行要落结构化日志：任务、模型版本、耗时、改动文件、是否通过自检。失败时能从日志复现，而不是"CI 红了不知道为什么"。

## 验收清单

- [ ] 项目有 CLAUDE.md 且内容是"不变的项目事实"
- [ ] 权限最小化，危险操作显式禁止
- [ ] headless 调用固定输入/模型/输出校验
- [ ] Hooks 幂等、可审计、可回滚
