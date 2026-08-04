---
name: ai-multimodal-file-processing
description: 多格式文件的统一处理管线。当用户需要做 PDF 解析、文件 OCR、Excel/CSV 处理、Word 文档理解、发票/合同/简历批量结构化、文件格式转换、档案数字化，或提到 PDF解析、文件OCR、Excel处理、文档理解、文件格式转换、多格式处理时使用。覆盖文件路由、PDF 多模态管线、表格提取、批量并行。不负责单张图像的视觉问答（属 17-02）或知识库 RAG（属 17-14）。
license: MIT
metadata:
  domain: 17-ai-multimodal
  category: file-processing
  skill_id: "17-04"
  version: "2.0"
  author: kealin
---

# AI 文件处理多模态方案

目标是无论什么格式，统一入口路由到合适处理器，输出结构化结果。核心是管线化加质量门控加降级策略：每个步骤独立可替换，失败时降级到更简单方案（如 PDF 解析失败则 OCR）。

## 核心约束

1. **统一入口路由**：通过文件头或 MIME 路由到对应处理器，不要让调用方判断格式。
2. **质量门控**：每环节输出置信度，低置信度触发人工复核，避免错误数据入库。
3. **降级策略**：原生解析失败则 OCR，再不行视觉 LLM 兜底，保证总有产出。
4. **成本感知**：记录每个文件的处理成本（token、耗时、USD），支持预算上限熔断。
5. **加密与老旧格式特殊处理**：加密 PDF 需密码或人工解密；.doc/.xls 老格式先转新版。

## 执行步骤

### 1. 文件类型识别与路由

按文件头判断：百分号PDF 开头走 pdf，PK 开头走 office，PNG 头走 image，其余降级为 text。同时用 mimetypes 兜底。路由层要识别加密 PDF 并提前提示，而非静默失败。（格式路由表与降级链模板见 `assets/file-router-template.md`）

### 2. PDF 综合处理管线

文本提取用 PyMuPDF，表格提取用 pdfplumber，版面保留转 Markdown 用 marker，扫描件走 PaddleOCR。每页产出：文本块、表格、图片（过滤小于 1KB 的图标），关键图片再送视觉 LLM 分析。

### 3. 表格与图片处理

- 表格：pdfplumber 提取，合并单元格或多级表头用 table-transformer。
- 图片：提取后大于阈值的送视觉 LLM 做 general 分析，输出描述加结构化字段。

### 4. Excel 与 CSV 处理

pandas 读取，自动识别表头行、清洗空行、类型推断。多 sheet 全量处理，单元格公式取计算值而非公式串。

### 5. 批量并行处理

用 ThreadPoolExecutor 加 asyncio.Semaphore 控制并发（如 5），asyncio.gather 收集结果并容忍异常。汇总成功/失败数，失败项落 bad case 队列重试。

## 高频踩坑点

| 问题 | 原因 | 解决方案 |
|------|------|----------|
| 扫描件 PDF 提取不到文字 | 是图片型 PDF | 检测到文本为空则降级走 OCR |
| 表格合并单元格错乱 | pdfplumber 对复杂表无力 | 换 table-transformer 或 camelot，必要时人工校对 |
| 大文件超时或内存爆 | 单文件大于50MB | 分片处理，按页或按 sheet 拆分 |
| 加密 PDF 报错 | 有密码保护 | 需密码或人工解密，提前在路由层识别并提示 |
| 批量成本失控 | 每文件都调视觉 LLM | 设 token 预算熔断，简单文件只用 OCR 不调 LLM |
| 老格式 doc 或 xls 报错 | 新库不兼容 | 先用 libreoffice 转 docx 或 xlsx 再处理 |

## 输出格式

> 完整可复用模板见 `assets/file-router-template.md`，复制后按项目场景填充。

`json
{
  "file_info": {"name": "contract.pdf", "type": "pdf", "size_mb": 2.5, "pages": 15},
  "extraction_result": {
    "text_content": [{"page": 1, "text": "..."}],
    "tables": [{"page": 3, "rows": 5, "cols": 4, "data": [[]]}],
    "images": [{"page": 5, "description": "公司logo"}],
    "structured_data": {"parties": [], "amount": "", "clauses": []}
  },
  "quality_metrics": {"text_completeness": 0.98, "table_accuracy": 0.95, "ocr_confidence": 0.92},
  "processing_cost": {"llm_tokens": 5000, "time_seconds": 12, "estimated_usd": 0.08}
}
`

## 验收清单

- [ ] 文件经统一路由分发，无需调用方判断格式
- [ ] 每个环节有置信度，低置信度标记人工复核
- [ ] 原生解析失败有 OCR 或视觉 LLM 降级路径
- [ ] 批量处理有并发控制和成本熔断
- [ ] 加密或老旧格式有明确提示而非静默失败