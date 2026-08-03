---
name: mcp-server-development
description: 开发 MCP（Model Context Protocol）服务器：工具(tools)、资源(resources)、传输(stdio/SSE/HTTP)、错误处理。当用户要开发 MCP Server、做 MCP 工具协议、配置 stdio/SSE 传输，或提到 MCP / Model Context Protocol / 服务器开发 / 工具协议时使用。覆盖工具定义、传输选型、stdout 污染避坑、inspector 测试。不用于通用 REST API 开发（见 api-interface-design）或 Agent 整体架构（见 agent-architecture-design）。
license: MIT
metadata:
  domain: 01-ai-engineering
  skill_id: "01-12"
  version: "2.0"
  author: kealin
---

# MCP 服务器开发

目标是开发一个符合 MCP 协议、可被多种 Agent 客户端复用的工具/资源服务。

## 核心约束

1. **协议优先。** 严格按 MCP 规范定义 tools/resources，用官方 SDK 的类型，别自创协议字段；自创协议会被客户端拒收。
2. **工具描述清晰。** MCP 工具被 Agent 调用，描述要含「做什么 + 何时用 + 边界」（同 agent-tool-orchestration），这是 Agent 选工具的唯一依据。
3. **传输按场景选。** 本地集成用 stdio（最快最简），远程/多客户端共享用 SSE/HTTP；选错会导致卡死或连不上。
4. **stdio 下 stdout 是协议通道。** 业务日志绝不能写 stdout（会污染协议流导致客户端解析失败崩溃），只能写 stderr 或文件。
5. **错误结构化。** 返回 MCP 标准错误格式，别抛裸异常让客户端断连。

## 执行步骤

### 1. 定义能力
列出要暴露的 tools（可执行动作）和 resources（可读数据）。区分清楚：tool 是「做某事」，resource 是「读某数据」。

### 2. 选择 SDK 与传输
- SDK：官方 Python 或 TypeScript MCP SDK。
- 传输：本地集成（CLI/单客户端）用 stdio；远程/多客户端/跨机器用 SSE 或 streamable HTTP。

### 3. 实现工具/资源
每个工具有 `name`/`description`/`inputSchema`（JSON Schema）。内部逻辑要健壮：参数校验、异常捕获返回结构化错误、超时保护。description 写满四要素（见 agent-tool-orchestration）。

### 4. 测试
用 MCP inspector 工具或真实客户端实测：工具是否被列出、参数校验是否生效、错误是否结构化返回、stdio 模式下 stdout 是否干净。

### 5. 文档与部署
写清依赖、启动命令、权限要求（如需文件/网络访问）、传输配置；给一个最小调用示例。

## 高频踩坑点

| 问题 | 原因 | 解决方案 |
|------|------|----------|
| Agent 调用失败 | 工具描述/schema 不清 | 完善 description（四要素）+ JSON Schema |
| stdio 模式卡死/崩溃 | 业务日志写 stdout 污染协议 | 业务日志只写 stderr，stdout 只留给协议 |
| 远程连接不稳 | SSE 心跳/超时配置错 | 加心跳保活与重连机制 |
| 客户端拒收工具 | 字段不符合 MCP 规范 | 用官方 SDK 类型，不自创字段 |
| 工具执行超时拖垮 | 无超时保护 | 工具内部设超时，超时返回结构化错误 |
| 参数校验不生效 | 没用 inputSchema 或校验不严 | 用 JSON Schema 严格校验类型/范围/必填 |

## 输出格式

交付：MCP server 代码 + 工具定义清单 + 启动/测试说明（见 `assets/mcp-server-template.md`）。

## 验收清单

- [ ] 工具描述含「做什么 + 何时用 + 边界」
- [ ] 传输选型匹配场景（本地 stdio / 远程 SSE）
- [ ] stdio 模式下 stdout 无业务日志污染
- [ ] 错误结构化返回，不抛裸异常
- [ ] 已用 inspector 或客户端实测工具列出/参数校验/错误返回
- [ ] 文档含启动命令与权限要求