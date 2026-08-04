---
name: ai-agent-market-analysis
description: AI Agent 市场与竞争分析。当用户需要研判 Agent 市场趋势、分析竞争格局、做投资决策支持、产品定位、行业采用评估、商业模型设计，或提到 Agent市场趋势、Gartner预测、竞争格局、采用曲线、Agent商业价值、行业分析时使用。覆盖市场规模预测、竞争图谱、成熟度曲线、商业模型。不负责具体技术选型（属 17-05）或伦理合规（属 17-15）。注意市场数据时效性强，须标注数据日期。
license: MIT
metadata:
  domain: 17-ai-multimodal
  category: market-analysis
  skill_id: "17-12"
  version: "2.0"
  author: kealin
---

# AI Agent 市场分析

目标是基于可验证的公开数据做市场研判，落到具体商业决策。核心警示：AI Agent 市场变化极快，数据 3-6 个月就过时，过时的分析比没有分析更危险——所有结论必须标注数据日期和来源。

## 核心约束

1. **数据驱动**：基于可验证的公开数据（Gartner/CB Insights/PitchBook），避免主观臆断。
2. **多源交叉**：单一数据源有偏差，综合多源交叉验证。
3. **标注时效**：所有数据和预测必须标注日期，明确"截至某时点"。
4. **中国视角**：特别关注中国生态（Coze/Dify/通义千问），不简单复制美国结论。
5. **风险意识**：在看好增长同时充分披露不确定性，预测仅供参考。

## 执行步骤

### 1. 市场规模与增长预测

综合多源数据估算当前规模、增长率、CAGR、关键驱动因素。例（2024-2028 区间，需以最新数据校准）：2024 约 \，2028 预计 \+，CAGR 约 50%+。驱动因素：企业 AI 投入、Agent 框架成熟、多模态突破、垂直场景落地。（数据来源时效表、市场规模模板、竞争图谱见 `assets/market-analysis-data-template.md`）

### 2. 细分市场分析

按应用分：客服、编码助手、数据分析、销售营销、金融法律、HR 招聘，各自份额和成熟度（emerging/early_growth/rapid_growth）。按企业规模分：大型企业采用率高、SMB 低，但 SMB 增长快。

### 3. 竞争格局

分三层：平台层（OpenAI/Anthropic/Google 提供模型和能力）、框架层（LangChain/Dify 提供开发工具）、应用层（Cursor/Coze 等垂直产品）。分析各家融资、产品、强项弱项、目标市场。注意非上市公司数据不公开，竞争分析有盲区。

### 4. 成熟度曲线

- 现在主流：单 Agent 系统、Agent 平台。
- 2-5 年：多 Agent 协作、Computer Use Agent。
- 5 年+：自主 Agent、Agent 安全标准化。

### 5. 商业模型建议

按产品类型推荐：通用工具用订阅制（月费）、垂直应用用按结果计费（任务完成量）、平台用按量计费（token/调用）。参考 benchmark：编码类 \/月、客服类 \/坐席/月、通用类 \/月。

## 高频踩坑点

| 问题 | 原因 | 解决方案 |
|------|------|----------|
| 数据 3 个月就过时 | 市场变化极快 | 标注日期，至少每季度更新 |
| 预测严重偏离 | 技术路线不确定 | 给区间而非点预测，披露假设 |
| 忽略中国生态 | 照搬美国报告 | 单独分析 Coze/Dify/通义千问等 |
| 定义模糊致口径不一 | Agent 边界不统一 | 明确分析口径，不同机构数据不可直接比 |
| 幸存者偏差 | 只看成功案例 | 补充失败项目分析，关注墓地项目 |
| 把趋势当能力 | 高估当前技术成熟度 | 区分"炒作曲线"和真实落地能力 |

## 输出格式

> 完整可复用模板见 `assets/market-analysis-data-template.md`，复制后按项目场景填充。

`json
{
  "market_analysis": {
    "report_date": "2026-08-03",
    "data_sources": ["Gartner 2026Q2", "CB Insights", "PitchBook"],
    "market_size": {"current_2026": "约13B（待校准）", "projected_2028": "约30B+", "cagr": "约50%（待校准）"},
    "maturity_curve": {
      "mainstream_now": ["单Agent系统", "Agent平台"],
      "2_5_years": ["多Agent协作", "Computer Use Agent"],
      "5_plus_years": ["自主Agent", "Agent安全标准化"]
    },
    "competitive_landscape": {
      "platform_leaders": ["OpenAI", "Anthropic", "Google"],
      "framework_leaders": ["LangChain", "Dify"],
      "emerging_challengers": ["Cursor", "Coze"]
    },
    "disclaimer": "数据截至上述日期，市场变化快，结论需定期更新"
  }
}
`

## 验收清单

- [ ] 所有数据标注日期和来源
- [ ] 多源数据交叉验证，未单源下结论
- [ ] 单独分析中国市场生态
- [ ] 区分炒作曲线与真实落地能力
- [ ] 充分披露不确定性和风险