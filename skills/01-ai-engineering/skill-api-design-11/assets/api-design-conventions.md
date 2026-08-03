# API 设计全局约定模板

> 复制本模板替换 `<...>`。先定全局约定，再设计具体接口，保证全库一致。

## URL 与方法

```
GET    /v1/resources            # 列表（必分页）
GET    /v1/resources/{id}       # 详情
POST   /v1/resources            # 创建 → 201
PUT    /v1/resources/{id}       # 整体更新（幂等）
PATCH  /v1/resources/{id}       # 部分更新
DELETE /v1/resources/{id}       # 删除（幂等）→ 204
GET    /v1/resources/{id}/sub   # 子资源
POST   /v1/resources/{id}/cancel # 非 CRUD 动作用动词子资源
```

## 全局约定

```yaml
conventions:
  pagination:
    style: offset              # offset (?page=&page_size=) 或 cursor（大数据量）
    default_page_size: 20
    max_page_size: 100
  filtering: "?status=active"  # 等值过滤
  sorting: "?sort=-created_at"  # - 降序，多字段逗号分隔
  error_format:
    body: {code: "<ERROR_CODE>", message: "<人可读>", details: {}}
  datetime: ISO8601_UTC         # 2026-08-04T10:00:00Z
  auth: Bearer_Token            # 或 API Key
  versioning: url_path          # /v1, 破坏性变更走 /v2
```

## 状态码使用表

```
200 OK            GET 成功 / PUT/PATCH 更新成功
201 Created       POST 创建成功
204 No Content    DELETE 成功
400 Bad Request   参数缺失/格式错
401 Unauthorized  未认证（缺/失效 token）
403 Forbidden     无权限
404 Not Found     资源不存在
409 Conflict      唯一约束冲突
422 Unprocessable 语义错（格式对但值不合法）
429 Too Many      限流
500 Internal      服务端错
注意：业务错误用 4xx，不要用 200 包 {error:...}
```

## 错误响应示例

```json
{
  "code": "ORDER_ALREADY_CANCELLED",
  "message": "订单已取消，无法重复操作",
  "details": {"order_id": "123", "status": "cancelled"}
}
```

## OpenAPI 片段（含分页+错误）

```yaml
openapi: 3.0.0
paths:
  /v1/orders:
    get:
      parameters:
        - {name: page, in: query, schema: {type: integer, default: 1}}
        - {name: page_size, in: query, schema: {type: integer, default: 20, maximum: 100}}
        - {name: status, in: query, schema: {type: string, enum: [active, cancelled]}}
      responses:
        '200':
          description: 订单列表
          content:
            application/json:
              schema:
                type: object
                properties:
                  items: {type: array, items: {$ref: '#/components/schemas/Order'}}
                  page: {type: integer}
                  total: {type: integer}
        '400': {$ref: '#/components/responses/BadRequest'}
        '401': {$ref: '#/components/responses/Unauthorized'}
```