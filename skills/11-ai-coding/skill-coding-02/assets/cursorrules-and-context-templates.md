# Cursor 规则与上下文模板

> 复制对应模板替换 `<...>`。规则文件要具体可验证，上下文引用要精确到文件/符号。

## 项目级 .cursorrules 模板

```markdown
# 项目规则（本文件所有条目必须可验证，AI 与人共用）

## 技术栈
- 语言/版本：<TypeScript 5.x / Python 3.11>
- 框架/版本：<Next.js 14 App Router / FastAPI 0.110>
- 包管理：<pnpm / uv>
- 测试框架：<Vitest / Pytest>

## 命名与风格
- 函数/变量：<camelCase>；组件：<PascalCase>；常量：<UPPER_SNAKE>
- 禁止：<any、默认导出、any-ts-comment>
- 用 Tailwind utility class，不写自定义 CSS（除非设计系统级）

## 目录约定
- 业务逻辑：<src/features/*>；共享工具：<src/utils/*>；测试：<同目录 __tests__>

## 禁止项（AI 不得违反）
- 不改 lockfile / 不动 generated 文件（*.gen.ts）/ 不提交 secrets
- 不引入未在 package.json 的新依赖（先问）

## 已知坑
- <某依赖在 Node 18 有 bug，需 20+>
- <某接口需特殊鉴权 header X-Trace-Id>
```

## 上下文引用速查

| 场景 | 用什么 | 原因 |
|------|--------|------|
| 改单个文件 | @file path/to/x.ts | 精确，省 Token |
| 用到某函数定义 | @code SymbolName | 不喂整文件 |
| 多文件创建/重构 | Composer + @file 清单 | 限定作用域 |
| 查第三方 API | @docs（官方文档） | 防幻觉签名 |
| 浏览大目录结构 | @folder（仅结构） | 慎用，易撑爆上下文 |

## 任务型 Prompt 模式

### 重构类（限定作用域）
```
目标：<把 X 抽成独立函数>
约束：只改 src/a.ts，不动 src/b.ts 与所有测试
上下文：@file src/a.ts @file src/types.ts
要求：输出 diff，不重写整文件；保持现有测试通过
```

### 调试类（要根因不要症状）
```
报错：<完整报错+堆栈>
复现：<步骤>
上下文：@file src/auth/login.ts @file src/utils/token.ts
要求：先给根因假设+证据，再给最小修复，不要只加 try-catch 吞错
```

### 新功能类（先契约后实现）
```
目标：<POST /v1/orders 创建订单>
上下文：@file src/types.ts @file src/db/schema.ts
约束：按现有错误模型、带输入校验、补 Vitest 测试
要求：先输出函数签名+类型，确认后再实现
```

## 检查点
- [ ] .cursorrules 每条可验证、无模糊偏好
- [ ] 每次改动明确了 @file 清单，未整目录 @folder
- [ ] 企业场景已确认 Privacy Mode
- [ ] 生成代码已跑测试/编译，未盲信
