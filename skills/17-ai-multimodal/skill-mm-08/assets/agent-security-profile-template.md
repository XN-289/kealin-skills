# Agent 安全画像模板

> 复制本模板，按业务场景填充。核心原则：默认拒绝，白名单优先；高风险必人在回路；全量审计可追溯。

## 一、画像核心字段

```yaml
agent_id: cs-agent-001
profile: customer_service
sandbox_enabled: true
max_tool_calls_per_session: 50
allowed_domains: [api.example.com]
blocked_domains: [internal.db]
permissions:
  - tool_name: search_knowledge_base
    permission_level: read
    risk_level: low
    requires_approval: false
    rate_limit: 100
    allowed_params: [query, top_k]
  - tool_name: refund_order
    permission_level: execute
    risk_level: high
    requires_approval: true
    rate_limit: 5
    allowed_params: [order_id, amount]
```

## 二、风险分级与处置

| 风险 | 典型操作 | 自治等级 | 处置 |
|------|----------|----------|------|
| low | 只读查询 | 自动执行 | 审计即可 |
| medium | 写入操作（建工单） | 自动 + 审计 | 记录调用链 |
| high | 删除/改关键数据/退款 | 需人工审批 | 暂停等确认，超时取消 |
| critical | 资金/权限变更 | 双人审批 + 可回滚 | 强制审批，禁止单人执行 |

## 三、沙箱执行配置

代码执行用 Docker 容器或受限子进程，硬约束：

- 超时 10s、内存 256-512MB、禁止网络（除白名单域名）、禁止创建子进程。
- 代码预检扫描危险 import（os / subprocess / socket）和系统调用，命中即拒。

## 四、内容安全护栏

- 输入过滤：prompt injection 检测、PII 检测。
- 输出过滤：信息泄露检测（密钥/内网地址）、有害内容过滤。
- PII 脱敏：日志和返回中身份证/手机号/银行卡自动打码。

## 五、审计日志字段

每次工具调用记录：timestamp、agent_id、tool_name、params（脱敏）、risk_assessment、审批状态、结果。保留 90 天以上，高风险调用实时告警。

## 六、权限治理清单

- [ ] 每个工具有 permission/risk 等级和参数白名单
- [ ] 不可逆操作有人在回路审批 + 超时取消
- [ ] 代码执行在 Docker 沙箱，限资源禁网络
- [ ] 输入输出有注入检测和 PII 脱敏
- [ ] 全量审计可追溯，高风险实时告警
- [ ] 定期审查收敛权限，防权限膨胀
