# AI 编程助手

> 本领域共 **18** 个技能，每个技能是一个自包含的包（SKILL.md + examples/）。

## 领域目标

提供「AI 编程助手」相关的一组原子能力，供 AI agent 按需自动加载。每个技能聚焦单一垂直任务，技能间可组合串联。

## 技能清单

| 编号 | 技能 (name) | 目录 | 何时使用 |
|------|-------------|------|----------|
| 11-01 | `ai-coding-tool-selection` | `skill-coding-01` | 选型与对比主流 AI 编程工具（Cursor、Claude Code、Windsurf、GitHub Copilot、Devin 等）。当用户要做团队/个人 A… |
| 11-02 | `cursor-mastery` | `skill-coding-02` | 指导 Cursor 的深度高效使用。当用户配置 Cursor、写 .cursorrules、用 Composer 多文件编辑、用 @file/@code/@do… |
| 11-03 | `claude-code-engineering` | `skill-coding-03` | 指导 Claude Code 的工程化使用。当用户配置 CLAUDE.md、跑 headless/非交互模式、集成 MCP、配 Hooks、把 Claude C… |
| 11-04 | `ai-code-generation-practices` | `skill-coding-04` | AI 辅助代码生成的最佳实践。当用户用 AI 写代码、设计代码生成 Prompt、做增量生成、TDD 式 AI 编程、或提到"AI 代码生成""Prompt 模… |
| 11-05 | `ai-code-refactoring` | `skill-coding-05` | AI 驱动的代码重构。当用户重构遗留代码、还技术债、做代码现代化、拆大函数/大类、提取抽象、或提到"代码重构""技术债务""遗留代码""重构策略""代码现代化"… |
| 11-06 | `ai-debugging-diagnostics` | `skill-coding-06` | AI 辅助 Debugging 与错误诊断。当用户调试 bug、分析错误、读堆栈追踪、做根因分析、排查崩溃/异常/报错、或提到"AI 调试""错误诊断""Bug… |
| 11-07 | `ai-code-review-automation` | `skill-coding-07` | AI 代码审查自动化。当用户做 PR Review、配 Code Review Bot、自动化代码质量门禁、集成安全扫描到审查流程、或提到"AI 代码审查""P… |
| 11-08 | `ai-system-design` | `skill-coding-08` | AI 辅助系统设计。当用户做架构设计、技术选型、选设计模式、画架构图、写架构决策记录（ADR）、或提到"系统设计""架构设计""技术选型""设计模式""架构文档… |
| 11-09 | `ai-test-generation` | `skill-coding-09` | AI 驱动测试生成。当用户生成单元测试/集成测试、提升测试覆盖、生成测试数据、写边界用例、或提到"AI 测试生成""单元测试""集成测试""测试覆盖""测试数据… |
| 11-10 | `ai-api-development` | `skill-coding-10` | AI 辅助 API 开发。当用户设计 REST/GraphQL API、写 OpenAPI/Swagger 规范、生成 API 文档、生成 SDK/客户端、配 … |
| 11-11 | `ai-rapid-prototyping` | `skill-coding-11` | AI 全栈应用快速原型。当用户用 v0.dev、Bolt.new、Lovable、Replit Agent 等做 Prompt-to-App、快速搭 MVP、验… |
| 11-12 | `ai-database-design` | `skill-coding-12` | AI 辅助数据库设计。当用户做数据库 Schema 设计、写 SQL、做查询优化、写迁移脚本、生成 ORM 模型、或提到"数据库设计""Schema 设计""S… |
| 11-13 | `ai-workflow-automation` | `skill-coding-13` | AI 编程工作流自动化。当用户配 Git Hooks、写 CI/CD、配 GitHub Actions、做自动化部署、编排开发工作流、或提到"Git Hooks… |
| 11-14 | `ai-performance-optimization` | `skill-coding-14` | AI 辅助性能优化。当用户做性能优化、瓶颈分析、配缓存策略、优化查询/SQL、做 Profiling、降延迟/提吞吐、或提到"性能优化""瓶颈分析""缓存策略"… |
| 11-15 | `ai-documentation-generation` | `skill-coding-15` | AI 驱动文档生成。当用户生成 README、写 API 文档、写架构决策记录（ADR）、生成代码注释、做文档自动化、或提到"README 生成""API 文档… |
| 11-16 | `ai-coding-learning-path` | `skill-coding-16` | AI 编程学习路径规划。当用户规划编程学习、做技能评估、求学习路径、找项目实战、要资源推荐、或提到"编程学习""技能评估""学习路径""项目实战""资源推荐"时… |
| 11-17 | `multi-agent-coding-collaboration` | `skill-coding-17` | 多 Agent 编程协作。当用户用 CrewAI、AutoGen、LangGraph 等编排多个 AI Agent、做任务分解与 Agent 分工、或提到"Cr… |
| 11-18 | `ai-coding-security-compliance` | `skill-coding-18` | AI 编程安全与合规。当用户做代码安全审查、漏洞扫描、许可证合规、密钥泄露检测、配 SAST/DAST、或提到"代码安全""漏洞扫描""许可证合规""密钥检测"… |

## 组合使用

- 技能按需独立加载，agent 根据任务自动选择。
- 同领域内多个技能可串联（如先调研→再设计→再评估）。
- 跨领域组合见顶层 `catalog.md`。

---

*符合 [kealin-skills v2 包规范](../../docs/SKILL-PACKAGE-SPEC.md)*