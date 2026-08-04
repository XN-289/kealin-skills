# 视觉结构化提取模板

> 复制本模板替换字段。核心原则：始终要求视觉 LLM 输出 JSON 并给明确字段模板，绝不接受散文式返回。

## 一、图像质量评估阈值

预处理投入产出比最高——70% 的 OCR 错误源于图像质量。先评估再决定是否增强。

| 指标 | 计算方法 | 达标阈值 | 不达标处理 |
|------|----------|----------|------------|
| 清晰度 | Laplacian 方差 | ≥ 100 | 去模糊/超分 |
| 亮度 | 灰度均值 | 80-200 | CLAHE 增强 |
| 对比度 | 灰度标准差 | ≥ 40 | 自适应二值化 |
| 倾斜 | Hough 直线角度 | ≤ 2° | 仿射旋转校正 |

## 二、场景化字段模板

### 发票
```json
{"invoice_number":"", "issuer":{"name":"","tax_id":""}, "buyer":"",
 "items":[{"name":"","qty":0,"unit_price":0,"amount":0,"tax_rate":0}],
 "total":0, "tax":0, "grand_total":0}
```

### 合同
```json
{"parties":{"party_a":"","party_b":""}, "subject":"", "amount":0,
 "payment_terms":"", "start_date":"", "end_date":"", "breach_clause":""}
```

### 图表
```json
{"chart_type":"", "title":"", "x_axis":"", "y_axis":"",
 "data_points":[{"label":"","value":0}], "trend":""}
```

## 三、双模型交叉验证规则

关键场景用 GPT-4o + Claude 双跑，比对字段一致性决定是否放行：

| 一致率 | 处理 |
|--------|------|
| ≥ 0.8 | 取 GPT-4o 结果放行 |
| 0.5-0.8 | 标记「需人工审核」并附两份结果 |
| < 0.5 | 判定图像质量差，重做预处理后重试 |

## 四、置信度门控

```json
{"ocr_confidence": 0.94, "extraction_completeness": 0.90,
 "needs_human_review": false, "review_reason": null}
```

低于 0.8 的字段自动置 `needs_human_review=true` 并填 `review_reason`，绝不让低置信结果静默流入业务系统。
