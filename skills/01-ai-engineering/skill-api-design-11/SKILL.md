---
name: api-interface-design
description: 设计 RESTful API：资源建模、URL/方法、状态码、版本、OpenAPI 文档。当用户要设计 API、写接口规范、做 RESTful 设计、出 OpenAPI 文档，或提到 API 设计 / RESTful / 接口规范 / OpenAPI 时使用。不用于 GraphQL 或 gRPC 内部通信设计。
license: MIT
metadata:
  domain: 01-ai-engineering
  skill_id: "01-11"
  version: "2.0"
  author: kealin
---

# API 接口设计

目标是设计一组语义清晰、一致、可演进的 RESTful 接口。

## 核心约束

1. **资源导向。** URL 名词复数（/orders），方法表动作（GET/POST/PUT/DELETE），别把动作塞进 URL。
2. **一致性优先。** 命名、分页、错误格式、鉴权全库统一，别每个接口一套。
3. **版本化。** URL 或 header 带版本（/v1），破坏性变更走新版本。
4. **幂等与状态码准确。** GET 幂等、PUT 幂等、POST 不幂等；状态码别滥用 200。

## 执行步骤

### 1. 资源建模
识别核心资源（名词），定义属性与关系。

### 2. URL 与方法
- 列表 GET /resources，详情 GET /resources/{id}，创建 POST，整体更新 PUT，部分更新 PATCH，删除 DELETE。
- 子资源：GET /orders/{id}/items。

### 3. 一致约定
- 分页：?page=&page_size= 或 cursor。
- 过滤/排序：?status=active&sort=-created_at。
- 错误：统一 {code, message, details}。
- 时间：ISO8601 UTC。

### 4. 状态码
2xx 成功、4xx 客户端错、5xx 服务端错；常见：200/201/204/400/401/403/404/409/422/429/500。

### 5. 文档
导出 OpenAPI，每个接口有请求/响应示例。

## 高频踩坑点

| 问题 | 原因 | 解决方案 |
|------|------|----------|
| 接口风格不统一 | 没有约定文档 | 先定全局约定再设计 |
| 用 200 返回业务错误 | 滥用 200 | 业务错误用对应 4xx |
| 列表无分页 | 默认全量返回 | 强制分页 |
| 破坏性变更伤老客户端 | 没版本化 | 走 /v2 新版本 |

## 输出格式

交付 OpenAPI 片段 + 全局约定（分页/错误/鉴权）。

```yaml
openapi: 3.0.0
paths:
  /v1/orders:
    get:
      parameters: [page, page_size, status]
      responses:
        '200': {description: 订单列表}
        '400': {$ref: '#/components/responses/BadRequest'}
```

## 验收清单

- [ ] 资源/方法语义清晰
- [ ] 分页/错误/鉴权全局一致
- [ ] 版本化策略明确
- [ ] 导出 OpenAPI 含示例
