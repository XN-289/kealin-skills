---
name: ai-automation-security-compliance
description: 构建 AI 自动化系统的安全与合规体系（数据隐私、访问控制、审计日志、密钥管理、合规框架）。当用户要设计 AI 安全架构、实现 GDPR/PIPL 合规、做密钥管理、构建审计日志、或提到 数据隐私/访问控制/审计日志/GDPR/PIPL/密钥管理/Prompt注入/RBAC/纵深防御时使用。覆盖四层纵深防御、RBAC+ABAC、密钥管理、AI 特有防护（Prompt 注入）。不用于通用监控（用 ai-workflow-monitoring-optimization）或企业战略（用 enterprise-ai-implementation）。
license: MIT
metadata:
  domain: 13-ai-automation
  category: security-compliance
  skill_id: "13-16"
  version: "2.0"
  author: kealin
---

# AI 自动化安全与合规

目标是构建覆盖网络、应用、数据、AI 模型四层的纵深防御，实现合规且不阻碍创新。密钥硬编码进代码，是 AI 自动化项目最常见、后果最严重的安全事故。

## 核心约束

1. **安全左移。** 安全尽早融入：设计阶段威胁建模、编码阶段密钥/依赖扫描、CI/CD 自动化安全测试。越早发现修复成本越低。
2. **纵深防御。** 不依赖单一措施，构建网络层+应用层+数据层+AI 层多层防御，一层被突破仍有保护。
3. **RBAC+ABAC 结合。** RBAC 做角色基础权限，ABAC 做属性条件覆盖（如时间/IP/数据敏感度）。
4. **密钥不入代码。** 用 Vault 等密钥管理系统，动态密钥 + 自动轮换 + 审计日志，绝不硬编码。
5. **AI 特有威胁需防护。** Prompt 注入、数据泄露、越权工具调用需专门检测（Guardrails）。

## 执行步骤

### 1. 四层纵深防御设计
- **网络层**：TLS 加密传输、VPC 隔离、WAF、零信任网络（分阶段推进）。
- **应用层**：输入验证、RBAC+ABAC、API 鉴权、速率限制。
- **数据层**：静态加密（AES-256）、动态脱敏、数据分类分级、备份。
- **AI 层**：Prompt 注入检测、输出过滤、工具调用权限、模型访问控制。
架构见 `assets/security-architecture.yaml`。

### 2. 访问控制（RBAC+ABAC）
默认角色：viewer（只读脱敏）/ operator（执行）/ developer（读写）/ admin（全权限）。ABAC 策略按资源+条件覆盖（如仅工作时间+办公 IP 可访问敏感数据）。配置见 `examples/access-control-config.json`。遵循最小权限原则，角色权限过粗必然越权。

### 3. 密钥管理
HashiCorp Vault：动态密钥生成、自动轮换、租约管理、全量审计。CI/CD 用 gitleaks 扫描密钥泄露。**绝不硬编码**——哪怕「临时测试」也不要写进代码。

### 4. 审计日志
记录所有敏感操作：谁、何时、做了什么、结果。高 QPS 系统每天 GB 级日志，需归档策略（冷热分层）。

### 5. 合规框架适配
GDPR（欧盟）/ PIPL（中国）/ SOC 2 / 等保三级，按业务范围选择适用框架。PII 检测用 Presidio 脱敏。

### 6. AI 安全防护
用 NeMo Guardrails / Guardrails AI 做 Prompt 注入检测和输出验证。模型访问按角色限制。

## 高频踩坑点

| 问题 | 原因 | 解决方案 |
|------|------|----------|
| 密钥硬编码泄露 | 写进代码/配置 | Vault 管理 + gitleaks 扫描 + 禁止提交密钥 |
| Prompt 注入攻击 | 无 AI 层防护 | Guardrails 检测注入 + 输出过滤 + 工具权限 |
| 审计日志撑爆存储 | 高 QPS 无归档 | 合理保留策略 + 冷热分层存储 |
| 加密影响功能 | 加密后无法模糊搜索 | 加密前评估功能影响（搜索/分析）|
| 合规认证耗时 | 等保三级需 3-6 月 | 提前规划，分阶段认证 |
| RBAC 过粗越权 | 角色权限过大 | 最小权限原则 + ABAC 细粒度覆盖 |

## 限制速查
- 安全措施（加密/审计）增加延迟，需平衡。
- 合规因地区/行业差异大（GDPR 欧盟/PIPL 中国），按业务选。
- 审计日志高 QPS 每天 GB 级，需存储规划。
- 等保三级认证通常需 3-6 个月。

## 输出格式
交付：四层防御架构图、RBAC+ABAC 角色策略、密钥管理方案、审计日志策略、合规适配清单、AI 防护配置。架构见 `assets/security-architecture.yaml`，访问控制见 `examples/access-control-config.json`。

## 验收清单
- [ ] 四层纵深防御（网络/应用/数据/AI）
- [ ] RBAC+ABAC 最小权限
- [ ] 密钥用 Vault 管理（无硬编码）+ gitleaks 扫描
- [ ] 审计日志覆盖敏感操作 + 归档策略
- [ ] AI 层 Prompt 注入防护（Guardrails）
- [ ] 合规框架适配（GDPR/PIPL/SOC2/等保）
