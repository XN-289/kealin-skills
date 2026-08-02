---
name: mcp-server-development
description: 开发 MCP（Model Context Protocol）服务器：工具、资源、传输（stdio/SSE）。当用户要开发 MCP Server、做 MCP 工具协议、stdio/SSE 传输，或提到 MCP / 服务器开发 / 工具协议时使用。覆盖工具定义、传输选型、测试。不用于通用 API 开发（见 api-interface-design）。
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

1. **协议优先。** 严格按 MCP 规范定义 tools/resources，别自创协议。
2. **工具描述清晰。** MCP 工具被 Agent 调用，描述要含"做什么+何时用+边界"（同 agent-tool-orchestration）。
3. **传输按场景选。** 本地集成用 stdio，远程/多客户端用 SSE/HTTP。
4. **错误结构化。** 返回 MCP 标准错误，别抛裸异常。

## 执行步骤

### 1. 定义能力
列出要暴露的 tools（可执行）和 resources（可读数据）。

### 2. 选择 SDK 与传输
Python/TypeScript MCP SDK；本地用 stdio，远程用 SSE。

### 3. 实现工具/资源
每个工具有 name/description/inputSchema，内部逻辑健壮（参数校验、错误处理）。

### 4. 测试
用 MCP inspector 或客户端实测工具调用与参数校验。

### 5. 文档与部署
写清依赖、启动命令、权限要求。

## 高频踩坑点

| 问题 | 原因 | 解决方案 |
|------|------|----------|
| Agent 调用失败 | 工具描述/schema 不清 | 完善 description + JSON Schema |
| stdio 卡死 | stdout 被业务日志污染 | 业务日志只写 stderr |
| 远程连接不稳 | SSE 心跳/超时配置错 | 加心跳与重连 |

## 输出格式

交付：MCP server 代码 + 工具定义清单 + 启动/测试说明。

## 验收清单

- [ ] 工具描述含做什么+何时用+边界
- [ ] 传输选型匹配场景
- [ ] 错误结构化返回
- [ ] 已用 inspector/客户端实测
