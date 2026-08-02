---
name: prompt-security-defense
description: 防护提示词注入与越狱：输入清洗、系统提示隔离、内容过滤。当用户要防 Prompt Injection / Jailbreak、做提示词安全防护、输入校验，或提到安全防护 / 注入攻击 / 越狱时使用。配合 llm-application-architecture。
license: MIT
metadata:
  domain: 01-ai-engineering
  skill_id: "01-20"
  version: "2.0"
  author: kealin
---

# 提示词安全防护

目标是降低 Prompt 注入与越狱风险，不能指望单点防御。

## 核心约束

1. **纵深防御。** 没有银弹：输入清洗 + 系统提示隔离 + 输出过滤 + 权限最小化，多层叠加。
2. **不信任不可控输入。** RAG 检索到的外部文本、用户输入都可能含注入，必须当不可信数据处理。
3. **权限最小化。** Agent 工具能不给就不给，能限权就限权（只读 > 读写）。
4. **安全要测。** 准备注入/越狱测试集，回归验证。

## 执行步骤

### 1. 威胁建模
识别注入面：用户输入、检索内容、工具返回、外部网页。

### 2. 输入层防护
- 限长、去控制字符、过滤已知注入模式。
- 把不可信数据用分隔符明确标记为"数据"而非"指令"。

### 3. 系统提示隔离
- 系统指令与数据分开放不同区块；要求模型只执行系统指令区块的指令。

### 4. 输出与工具层
- 输出内容过滤（敏感/违规）。
- 工具调用加确认或白名单，高危操作需人工确认。

### 5. 测试
用注入/越狱测试集攻防，纳入回归。

## 高频踩坑点

| 问题 | 原因 | 解决方案 |
|------|------|----------|
| 检索内容含注入 | 把检索文本当可信 | 标记为数据 + 分隔符隔离 |
| 工具被诱导滥用 | 权限过大 | 最小权限 + 高危确认 |
| 单点被绕过 | 只做了一层防护 | 纵深防御多层叠加 |

## 输出格式

```yaml
input: {max_length, strip_control_chars, injection_patterns: [..]}
isolation: {system_block, data_block, delimiter: "<data>"}
output: {content_filter: [...]}
tools: {least_privilege, high_risk_confirm: true}
test: injection_jailbreak_set.jsonl
```

## 验收清单

- [ ] 不可信输入被标记隔离
- [ ] 系统提示与数据分区
- [ ] 工具最小权限
- [ ] 有注入/越狱回归测试集
