---
name: ai-agent-security-permission-control
description: AI Agent 的安全防护与权限控制。当用户需要为 Agent 配置工具权限、构建代码执行沙箱、设计人在回路审批、做内容安全护栏、审计日志、多租户隔离，或提到 Agent沙箱、工具权限、人在回路、护栏机制、Agent安全、权限最小化时使用。覆盖 RBAC 权限模型、沙箱执行、审批流、护栏过滤。不负责 Agent 业务逻辑设计（属 17-07）或伦理分级（属 17-15）。
license: MIT
metadata:
  domain: 17-ai-multimodal
  category: agent-security
  skill_id: "17-08"
  version: "2.0"
  author: kealin
---

# AI Agent 安全与权限控制

目标是让 Agent 在受控边界内安全运行，既不越权搞破坏，也不被恶意输入绕过。核心是纵深防御：多层机制叠加，单一被突破不影响整体；默认拒绝，白名单优于黑名单。

## 核心约束

1. **最小权限**：Agent 只获完成任务所需最小权限，避免过度授权；新 Agent 从低权限起步渐进信任。
2. **默认拒绝**：未明确授权的操作一律拒绝，用白名单而非黑名单。
3. **高风险必须人在回路**：资金转账、数据删除、权限变更等不可逆操作须人工确认后执行。
4. **沙箱隔离代码执行**：任意代码执行必须 Docker 容器隔离，限 CPU/内存/网络，禁止访问宿主。
5. **全量审计可追溯**：所有工具调用和决策必须可审计，敏感参数脱敏后落日志。

## 执行步骤

### 1. RBAC 权限模型

每个工具定义 permission_level（read/write/execute/admin）、risk_level（low/medium/high/critical）、requires_approval、rate_limit、allowed_params（参数白名单）。Agent 安全画像绑定一组工具权限加会话调用上限加域名黑白名单。（工具权限字段、风险分级、沙箱配置见 `assets/agent-security-profile-template.md`）

示例：客服 Agent 配置——查订单/知识库（read/low 自动执行）、建工单（write/medium 自动）、退款（execute/high 需审批）、改账户（critical 完全禁止）。

### 2. 沙箱执行引擎

代码执行用 Docker 容器或受限子进程：超时 10s、内存 256-512MB、禁止网络（除白名单域名）、禁止创建子进程。代码预检扫描危险 import（os/subprocess/socket）和系统调用，命中即拒。

### 3. 人在回路审批

高风险工具调用前暂停，推送审批通知（Slack/邮件/ pagerduty），人工确认后才执行；超时（如 30 分钟）自动取消。金融场景单笔超阈值必走审批。

### 4. 内容安全护栏

- 输入过滤：注入检测（prompt injection）、PII 检测。
- 输出过滤：信息泄露检测（密钥/内网地址）、有害内容过滤。
- PII 脱敏：日志和返回中身份证/手机号/银行卡自动打码。

### 5. 审计日志

每次工具调用记录：时间、agent_id、tool_name、params（脱敏）、risk_assessment、审批状态、结果。保留 90 天以上，高风险调用实时告警。

## 高频踩坑点

| 问题 | 原因 | 解决方案 |
|------|------|----------|
| Agent 越权删数据 | 权限过大无审批 | 最小权限加高风险人在回路，默认拒绝 |
| 沙箱被逃逸 | 沙箱隔离不彻底 | Docker 隔离加资源限制，高危场景物理隔离 |
| prompt injection 绕过护栏 | 恶意输入操纵 Agent | 输入注入检测加指令边界隔离，关键操作二次确认 |
| 护栏误报正常请求 | 规则过严 | 持续调优规则，设白名单和误报反馈通道 |
| 权限逐渐膨胀 | 业务迭代不断加权限 | 定期审查收敛权限，审计权限变更 |
| 审计日志缺关键信息 | 只记结果不记决策链 | 记完整决策链路含 params 和审批状态 |

## 输出格式

> 完整可复用模板见 `assets/agent-security-profile-template.md`，复制后按项目场景填充。

`json
{
  "security_assessment": {
    "agent_id": "cs-agent-001",
    "profile": "customer_service",
    "risk_level": "medium",
    "sandbox_enabled": true,
    "approval_required_tools": ["refund_order", "modify_account"]
  },
  "permission_matrix": {
    "tools": [
      {"name": "search_knowledge_base", "permission": "read", "risk": "low", "approval_required": false, "rate_limit": 100},
      {"name": "refund_order", "permission": "execute", "risk": "high", "approval_required": true, "rate_limit": 5}
    ]
  },
  "guardrail_config": {
    "input_filters": ["injection_detection", "pii_detection"],
    "output_filters": ["info_leak_detection", "harmful_content"],
    "pii_redaction": true
  },
  "audit_config": {"log_all_calls": true, "retention_days": 90, "alert_on_high_risk": true}
}
`

## 验收清单

- [ ] 每个工具有 permission/risk 等级和参数白名单
- [ ] 不可逆操作有人在回路审批加超时取消
- [ ] 代码执行在 Docker 沙箱，限资源禁网络
- [ ] 输入输出有注入检测和 PII 脱敏
- [ ] 全量审计日志可追溯，高风险实时告警