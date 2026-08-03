---
name: api-interface-design
description: 设计 RESTful API：资源建模、URL/方法、状态码、分页、错误格式、版本、OpenAPI 文档。当用户要设计 API、写接口规范、做 RESTful 设计、出 OpenAPI 文档，或提到 API 设计 / RESTful / 接口规范 / OpenAPI / 接口文档时使用。不用于 GraphQL、gRPC 内部通信或实时 WebSocket 设计。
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

1. **资源导向。** URL 用名词复数（`/orders`），方法表动作（GET/POST/PUT/DELETE），别把动作塞进 URL（避免 `/createOrder`）。
2. **一致性优先。** 命名、分页、错误格式、鉴权、时间格式全库统一，别每个接口一套；先定全局约定再设计具体接口。
3. **版本化。** URL 或 header 带版本（`/v1`），破坏性变更走新版本，保护老客户端。
4. **幂等与状态码准确。** GET 幂等、PUT 幂等、POST 不幂等、DELETE 幂等；状态码别滥用 200，业务错误用对应 4xx。
5. **列表必分页。** 默认强制分页，禁止全量返回；即使现在数据少，将来增长会出事。

## 执行步骤

### 1. 资源建模
识别核心资源（名词），定义属性与关系（一对多/多对多）。关系决定嵌套与关联接口。

### 2. URL 与方法
- 列表 `GET /resources`，详情 `GET /resources/{id}`，创建 `POST`，整体更新 `PUT`，部分更新 `PATCH`，删除 `DELETE`。
- 子资源：`GET /orders/{id}/items`；非 CRUD 动作用动词子资源：`POST /orders/{id}/cancel`。

### 3. 全局一致约定（先于具体接口）
- 分页：`?page=&page_size=` 或 cursor（大数据量/实时用 cursor）。
- 过滤/排序：`?status=active&sort=-created_at`（- 表降序）。
- 错误：统一 `{code, message, details}`。
- 时间：ISO8601 UTC（`2026-08-04T10:00:00Z`）。
- 鉴权：统一 Bearer Token 或 API Key。

### 4. 状态码
- 2xx 成功：200 / 201（创建）/ 204（无内容）。
- 4xx 客户端错：400（参数错）/ 401（未认证）/ 403（无权限）/ 404（不存在）/ 409（冲突）/ 422（语义错）/ 429（限流）。
- 5xx 服务端错：500。注意业务错误用 4xx，别用 200 包业务错误码。

### 5. 文档
导出 OpenAPI，每个接口有请求/响应示例（含错误示例）；字段有说明。

## 高频踩坑点

| 问题 | 原因 | 解决方案 |
|------|------|----------|
| 接口风格不统一 | 没有约定文档 | 先定全局约定再设计具体接口 |
| 用 200 返回业务错误 | 滥用 200 | 业务错误用对应 4xx，别用 200 包 error code |
| 列表无分页 | 默认全量返回 | 强制分页，即使现在数据少 |
| 破坏性变更伤老客户端 | 没版本化 | 破坏性变更走 /v2 新版本 |
| 状态码乱用 | 不清楚幂等性 | GET/PUT/DELETE 幂等，POST 不幂等 |
| 时间格式混乱 | 时区/格式不统一 | 全库 ISO8601 UTC |

## 输出格式

交付 OpenAPI 片段 + 全局约定（分页/错误/鉴权/时间），见 `assets/api-design-conventions.md`。

```yaml
openapi: 3.0.0
paths:
  /v1/orders:
    get:
      parameters:
        - {name: page, in: query, schema: {type: integer, default: 1}}
        - {name: page_size, in: query, schema: {type: integer, default: 20}}
        - {name: status, in: query, schema: {type: string}}
      responses:
        '200': {description: 订单列表}
        '400': {$ref: '#/components/responses/BadRequest'}
```

## 验收清单

- [ ] 资源/方法语义清晰，URL 名词复数
- [ ] 分页/错误/鉴权/时间全局一致
- [ ] 版本化策略明确
- [ ] 状态码符合幂等性，业务错误用 4xx
- [ ] 列表强制分页
- [ ] 导出 OpenAPI 含请求/响应/错误示例