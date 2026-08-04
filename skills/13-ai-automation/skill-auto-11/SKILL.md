---
name: ai-email-automation
description: 构建 AI 邮件自动化工作流（智能回复、邮件分类、跟进序列、模板管理）。当用户要做邮件自动分类与路由、AI 智能回复、销售跟进序列、邮件模板管理、或提到 邮件自动化/智能回复/邮件分类/跟进序列/邮件营销/SendGrid/Mailgun 时使用。覆盖 AI+规则分类、序列设计、合规认证、效果监控。不用于 CRM 线索评分（用 ai-crm-automation）或社交媒体（用 ai-social-media-automation）。
license: MIT
metadata:
  domain: 13-ai-automation
  category: email-automation
  skill_id: "13-11"
  version: "2.0"
  author: kealin
---

# AI 邮件自动化工作流

目标是自动化邮件分类、智能回复和跟进序列，同时保证合规与送达率。投诉邮件被 AI 自动回复激化，是邮件自动化最常见的事故。

## 核心约束

1. **AI+规则混合分类。** AI 做语义分类，规则做紧急关键词增强，两者结合准确率最高。
2. **邮件合规不可妥协。** 每封营销邮件含退订链接，配置 SPF/DKIM/DMARC 认证，符合 CAN-SPAM/GDPR。
3. **序列有时区与退出。** 按收件人时区选最佳时段，明确退出条件（回复/退订/转化）。
4. **关键邮件人工审核。** 投诉/紧急类不自动回复，转人工处理。
5. **监控送达健康度。** bounce rate >5% 或 complaint rate >0.1% 立即告警并暂停。

## 执行步骤

### 1. 邮件分类
AI 分类（gpt-4o-mini，temperature 0.1）+ 规则增强。类别见 `assets/email-categories.yaml`：sales_inquiry/support_request/complaint/partnership/job_application/newsletter/spam/urgent。紧急关键词（urgent/asap/紧急）强制提升优先级，规则作为 AI 的双保险，防误判。

### 2. 智能回复
按类别选模板，AI 填充个性化内容。**投诉/urgent 不自动回复，转人工**——这是红线。回复配置见 `examples/email-automation-config.json`。回复内容人工抽检关键类别，防模板与实际不符。

### 3. 跟进序列
欢迎/培育/挽回三类序列，按行为触发。按收件人时区最佳时段（上午 9-11 点）发送，退出条件：回复/退订/转化。

### 4. 合规配置
SPF + DKIM + DMARC 认证；一键退订 + 偏好中心；加密存储 + 访问控制。三项认证缺一项邮件就容易进垃圾箱。

### 5. 效果监控
监控 delivery_rate/open_rate/click_rate/conversion_rate/bounce_rate/unsubscribe_rate。bounce >5% 或 complaint >0.1% 告警并暂停发送排查。

## 高频踩坑点

| 问题 | 原因 | 解决方案 |
|------|------|----------|
| 邮件进垃圾箱 | 无 SPF/DKIM/DMARC | 配置三项认证 + 退订链接 |
| 投诉被自动回复激化 | 关键邮件无人审核 | complaint/urgent 转人工不自动回复 |
| 分类误判 | 纯 AI 无规则增强 | AI 分类 + 紧急关键词规则双保险 |
| 序列发送时段差 | 未处理时区 | 按收件人时区选最佳时段 |
| bounce 率高无告警 | 无监控 | bounce >5% 暂停发送并排查 |
| 回复内容不相关 | 模板与实际不符 | AI 填充 + 人工抽检关键类别 |

## 限制速查
- 邮件服务 API 有发送频率限制（SendGrid/Mailgun 按计划）。
- 营销邮件必须符合 CAN-SPAM/GDPR/个人信息保护法。
- bounce >5% 或 complaint >0.1% 需立即处理。

## 输出格式
交付：分类配置（类别+规则+路由）、回复配置、序列定义、合规配置、监控指标。分类类别见 `assets/email-categories.yaml`，配置见 `examples/email-automation-config.json`。

## 验收清单
- [ ] AI+规则混合分类（含紧急关键词双保险）
- [ ] 投诉/紧急转人工不自动回复
- [ ] SPF/DKIM/DMARC + 退订机制
- [ ] 序列按时区 + 退出条件
- [ ] bounce/complaint 告警阈值
- [ ] 效果指标监控（6 项核心指标）
