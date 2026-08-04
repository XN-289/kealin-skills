---
name: ai-crm-automation
description: 构建 AI 驱动的 CRM 销售自动化（线索评分、自动分配、邮件序列、客户旅程）。当用户要做线索自动评分与分配、销售跟进序列自动化、客户分群与培育、或提到 CRM/线索评分/lead scoring/销售自动化/Salesforce/HubSpot 时使用。覆盖评分模型设计、CRM 集成、邮件序列、数据合规。不用于纯邮件营销（用 ai-email-automation）或客服（用 ai-customer-service-automation）。
license: MIT
metadata:
  domain: 13-ai-automation
  category: crm-automation
  skill_id: "13-06"
  version: "2.0"
  author: kealin
---

# AI CRM 销售自动化

目标是用规则 + AI 自动化线索评分、分配与跟进，让销售聚焦高价值机会，而非全量平铺。评分模型的质量直接决定转化效率。

## 核心约束

1. **评分前先校验数据。** 脏数据（重复/缺失/格式错）进评分模型必然误判，评分前跑数据校验管道。
2. **规则评分优先于 ML。** 先用可解释的规则评分跑通，积累 3-6 个月数据后再引入 ML 模型，避免冷启动乱评分。
3. **高价值线索保留人工审核。** 全自动分配可能忽略上下文，大额/战略线索必须人工复核。
4. **邮件序列必须合规。** 含退订链接 + SPF/DKIM/DMARC，符合 CAN-SPAM/GDPR。
5. **保留人工介入点。** 复杂决策不完全自动化，避免过度自动化损害客户体验。

## 执行步骤

### 1. 线索数据校验
评分前跑校验：去重（业务键）、补全缺失关键字段、标准化（日期/电话/公司名）。校验不通过的标记修复而非直接评分。

### 2. 多维度评分模型
设计 0-100 加权评分，维度权重见 `assets/lead-scoring-rules.yaml`：
- **人口属性**（job_level/company_size/industry_match）
- **行为数据**（website_visits/content_downloads/email_engagement/demo_request）
- **企业属性**（revenue_fit/tech_stack_match）
分数分级：≥80 热线索立即跟进；60-79 暖线索优先；40-59 冷线索培育；<40 低优先。

### 3. CRM 集成与自动分配
通过 HubSpot/Salesforce API 同步评分与分配。注意 API 限流（HubSpot 100 次/10 秒），实现限速队列。高价值线索（金额>阈值）分配前人工审核。

### 4. 邮件跟进序列
按分数级别设计序列：欢迎/培育/挽回。序列配置见 `examples/crm-automation-workflow.json`。按时区选最佳时段（上午 9-11 点），设退出条件（回复/退订/转化）。

### 5. 效果监控与迭代
监控转化率、序列响应率、评分准确率（高分配是否能转化）。每月回顾模型精度，偏差大时调整权重或引入新特征。

## 高频踩坑点

| 问题 | 原因 | 解决方案 |
|------|------|----------|
| 评分乱跳 | 脏数据未校验 | 评分前跑去重+补全+标准化 |
| ML 模型不准 | 冷启动无数据 | 先规则评分，积累 3-6 个月再上 ML |
| 邮件被判垃圾 | 无退订/无 SPF/DKIM | 配置三项认证 + 一键退订 |
| API 被限流 | 未做请求队列 | 实现限速队列，HubSpot 100次/10秒 |
| 高价值线索被漏 | 全自动分配忽略上下文 | 大额/战略线索保留人工审核 |
| 过度自动化 | 全流程无人工 | 复杂决策保留人工介入点 |

## 限制速查
- HubSpot 免费版 100 次/10 秒；Salesforce 因版本而异。
- 邮件序列必须符合 CAN-SPAM/GDPR/个人信息保护法。
- AI 预测模型需 3-6 个月数据积累才能达可用精度。

## 输出格式
交付：评分规则配置、CRM 集成工作流、邮件序列定义、监控仪表盘指标。评分规则见 `assets/lead-scoring-rules.yaml`，工作流见 `examples/crm-automation-workflow.json`。

## 验收清单
- [ ] 评分前有数据校验机制（去重+补全+标准化）
- [ ] 先规则评分，数据充足后再引入 ML
- [ ] 高价值线索保留人工审核
- [ ] 邮件含退订链接 + SPF/DKIM/DMARC
- [ ] API 限流已处理（限速队列）
- [ ] 每月回顾模型精度并调整
