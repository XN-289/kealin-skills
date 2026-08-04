# API 设计规范模板

> 契约先行、错误模型一致、不编造端点、敏感操作标权限。复制替换 `<...>`。

## OpenAPI 片段模板

```yaml
openapi: 3.0.x
info:
  title: <API 名>
  version: "1.0"  # 破坏性变更升 /v2
paths:
  /v1/orders:
    post:
      summary: 创建订单
      security:
        - bearerAuth: []   # 必须标注鉴权
      requestBody: { $ref: "#/components/schemas/CreateOrderRequest" }
      responses:
        "201": { $ref: "#/components/responses/OrderCreated" }
        "400": { $ref: "#/components/responses/BadRequest" }
        "409": { $ref: "#/components/responses/Conflict" }
components:
  securitySchemes:
    bearerAuth: { type: http, scheme: bearer }
  responses:
    BadRequest: { description: 参数错误, content: { application/json: { schema: { $ref: "#/components/schemas/Error" } } } }
  schemas:
    Error:
      type: object
      required: [error]
      properties:
        error:
          type: object
          required: [code, message]
          properties:
            code: { type: string }       # 业务错误码，全 API 统一枚举
            message: { type: string }
            details: { type: object }    # 可选，结构化补充
```

## 统一错误模型 + 错误码表

全局统一结构（不要每端点自定义）：
```json
{ "error": { "code": "INVALID_PARAM", "message": "amount must be > 0", "details": { "field": "amount" } } }
```
错误码表集中维护：INVALID_PARAM / UNAUTHORIZED / FORBIDDEN / NOT_FOUND / CONFLICT / RATE_LIMITED / INTERNAL。HTTP 状态码与业务码语义对应，不随意混搭。

## 分页/过滤/排序约定

- 优先游标分页（cursor/nextCursor）over 偏移分页（大数据量偏移慢）。
- 统一包装：`{ data: [...], pagination: { nextCursor, hasMore } }`
- 过滤/排序/字段裁剪统一 query 规范：`filter[status]=paid&sort=-created_at&fields=id,total`

## 幂等性（写操作必加）

创建/支付等写操作支持客户端传幂等键（如 `Idempotency-Key` header），服务端去重，避免重试导致重复。这是生产 API 常被忽略但极重要的项。

## 版本化策略

- URI 版本（/v1、/v2）：最直观、CDN/网关友好，默认推荐。
- 破坏性变更必须升版本；非破坏性变更在原版本内兼容追加。
- 保留旧版要有明确下线时间表，否则维护成本无限增长。

## 敏感操作权限标注（强制人工确认）

| 操作 | 所需权限 | 人工确认 |
|------|----------|----------|
| DELETE /v1/orders/{id} | order:write | 是（删除/退款类） |
| POST /v1/payments | payment:charge | 是（资金类） |
| GET /v1/users/export | user:export | 是（数据导出） |

## 端点真实性核对
- [ ] 每个生成的端点与真实路由一一对应
- [ ] 可疑端点标注 <待核实>
- [ ] OpenAPI 与实现双向同步（改任一方同步另一方）
