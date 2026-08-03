# AI 产品技术规格（TRD）模板

> 复制本模板替换 `<...>`。核心：能力可衡量、失败有兜底、风险成本透明。

## 能力定义（每项填一块）

```markdown
## 能力 N：<名称>
- 输入：<输入描述与示例>
- 输出：<输出描述与示例>
- 成功标准：<可测指标>，评测集 <eval.jsonl>，基线 <当前/竞品水平>
- 失败模式：
  - 情况 A（如置信度<0.6）→ 兜底：转人工
  - 情况 B（如检索为空）→ 兜底：回复"资料未找到"
- 边界：覆盖 <X>；不覆盖 <Y>
```

## 数据与依赖

```yaml
data:
  training_or_retrieval:
    source: <来源>
    coverage: <覆盖范围>
    update_frequency: <如每日>
dependencies:
  models: [<模型>]
  services: [<外部服务>]
  data_sources: [<数据源>]
```

## 风险与成本（如实，藏不得）

```yaml
risks:
  hallucination: "检索为空时可能编造 → 已加兜底"
  safety: "可能生成有害内容 → 输出过滤"
  compliance: "用户数据脱敏，符合 <规范>"
  latency: "p99 2s，长查询可能超时 → 流式"
cost:
  per_call: "¥X（输入 N token + 输出 M token）"
  monthly_estimate: "¥Y（按 Z 日均调用）"
  scaling_note: "QPS 翻倍时成本线性增长"
```

## 预期对齐（写给产品/业务方）

```
- 本能力上限：F1 约 0.9，非 100% 准确
- 已知会失败的情况：<列>，失败时走 <兜底>
- 不覆盖的场景：<列>，需人工或其他系统
- 单位成本 ¥X，大规模调用需评估预算
请业务方基于以上设定用户预期，避免过度承诺。
```