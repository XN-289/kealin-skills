---
name: ai-vision-understanding-analysis
description: AI 视觉理解与图像结构化分析。当用户需要做图像分析、OCR 识别、图表数据提取、文档/票据解析、视觉问答、把图片转为结构化 JSON，或提到图像分析、OCR识别、图表理解、文档解析、视觉问答、图像结构化时使用。覆盖预处理、多引擎 OCR、视觉 LLM 补充、交叉验证。不负责视频流实时分析（属 17-09）或纯 PDF 全文管线（属 17-04）。
license: MIT
metadata:
  domain: 17-ai-multimodal
  category: vision-understanding
  skill_id: "17-02"
  version: "2.0"
  author: kealin
---

# AI 视觉理解与分析

目标是从图像中稳定提取可信的结构化信息。70% 的 OCR 错误源于图像质量问题，预处理投入产出比最高；视觉 LLM 负责理解，传统 OCR 负责召回，两者组合优于单引擎。

## 核心约束

1. **预处理优先**：先评估质量（模糊/亮度/对比度），不达标先做去模糊、CLAHE 增强、二值化、倾斜校正，再送识别。
2. **要求结构化输出**：始终让视觉 LLM 输出 JSON，给明确的字段模板，避免散文式返回难以消费。
3. **置信度门控**：低置信度结果必须标记人工复核，绝不能让错误数据静默流入业务系统。
4. **敏感数据脱敏**：处理身份证、银行卡、病历时确保传输加密、不用于训练、按需遮挡关键字段。
5. **手写识别设预期**：潦草手写识别率常低于 80%，定位为辅助而非替代人工。

## 执行步骤

### 1. 图像质量评估与预处理

```python
import cv2, numpy as np

def assess_quality(image):
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    blur = cv2.Laplacian(gray, cv2.CV_64F).var()   # 低于100视为模糊
    brightness = np.mean(gray)                      # 低于80或高于200需调
    contrast = np.std(gray)                         # 低于40需增强
    return blur, brightness, contrast

def enhance_for_ocr(image):
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8)).apply(gray)
    binary = cv2.adaptiveThreshold(clahe, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
                                   cv2.THRESH_BINARY, 11, 2)
    return cv2.fastNlMeansDenoising(binary, h=10)
```

倾斜校正：用 Canny + HoughLinesP 检测近水平线，取角度中位数做仿射旋转。

### 2. 通用视觉分析（GPT-4o / Claude）

```python
import base64, openai

def analyze_image(image_path, prompt, model="gpt-4o"):
    with open(image_path, "rb") as f:
        img = base64.b64encode(f.read()).decode()
    ext = image_path.rsplit(".", 1)[-1].lower()
    mime = "image/jpeg" if ext in ("jpg", "jpeg") else "image/" + ext
    return openai.OpenAI().chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": [
            {"type": "text", "text": prompt},
            {"type": "image_url", "image_url": {"url": "data:" + mime + ";base64," + img, "detail": "high"}}
        ]}],
        max_tokens=2000,
        response_format={"type": "json_object"}
    ).choices[0].message.content
```

### 3. 专业 OCR 管线（PaddleOCR 中文最强）

```python
from paddleocr import PaddleOCR
ocr = PaddleOCR(use_angle_cls=True, lang="ch")
result = ocr.ocr(image_path, cls=True)
blocks = [{"text": line[1][0], "bbox": line[0], "conf": line[1][1]}
          for line in result[0]]
```

### 4. 场景化结构化提取（发票 / 合同 / 图表）

给视觉 LLM 明确的 JSON 字段模板。发票示例字段：发票号、开票方（名称+税号）、购买方、明细（名称/数量/单价/金额/税率）、合计/税额/价税合计。合同字段：甲乙方、标的、金额、付款条件、起止日期、违约条款。（发票/合同/图表字段模板与交叉验证规则见 `assets/vision-extraction-templates.md`）

### 5. 多模型交叉验证

关键场景用 GPT-4o + Claude 双跑，计算字段一致性。一致率高于 0.8 取 GPT-4o 结果；否则标记需人工审核并附两份结果。

## 高频踩坑点

| 问题 | 原因 | 解决方案 |
|------|------|----------|
| OCR 大量错字 | 图像模糊/倾斜/光照不均 | 先 assess_quality，不达标走 enhance_for_ocr + deskew |
| 表格行列错乱 | 合并单元格/多级表头 | 用 table-transformer 或 pdfplumber 做版面分析，而非纯 OCR |
| LLM 编造字段值 | 模型倾向补全 | 强制 response_format=json_object + 字段必填校验 + 缺字段返回 null |
| 高分辨率图成本爆炸 | detail=high token 翻倍 | 批量任务用 detail=auto 或低清，关键图才用 high |
| 手写潦草识别率低 | 手写分布差异大 | 标注置信度，低于0.8转人工，不要承诺高准确率 |
| 多栏排版顺序乱 | OCR 按位置而非阅读顺序 | 用版面分析模型先分栏再逐栏 OCR |

## 输出格式

> 完整可复用模板见 `assets/vision-extraction-templates.md`，复制后按项目场景填充。

```json
{
  "analysis_result": {
    "image_info": {"width": 1920, "height": 1080, "format": "jpeg"},
    "ocr_blocks": [{"text": "...", "bbox": {}, "confidence": 0.95}],
    "structured_data": {"invoice_number": "12345678", "total": "1234.56"}
  },
  "quality_metrics": {"ocr_confidence": 0.94, "extraction_completeness": 0.90, "cross_validation_score": 0.88},
  "processing_info": {"model_used": "gpt-4o", "preprocessing_applied": ["deskew", "denoise"], "latency_ms": 1200, "token_cost": 850}
}
```

## 验收清单

- [ ] 图像质量已评估，不合格的已预处理
- [ ] 输出为结构化 JSON，字段模板明确
- [ ] 关键字段有置信度，低置信度标记人工复核
- [ ] 敏感图像（证件/病历）走加密通道且不用于训练
- [ ] 关键场景至少双模型交叉验证