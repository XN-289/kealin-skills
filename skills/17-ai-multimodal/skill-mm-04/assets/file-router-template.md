# 文件路由配置模板

> 复制本模板，按文件头判断优先于 MIME。路由层需处理：加密 PDF（提示需密码）、老格式（转新版）、未知格式（降级文本）。

## 一、格式路由表

| 格式 | 文件头/扩展 | 处理器 | 主工具 |
|------|-------------|--------|--------|
| PDF | %PDF 开头 | pdf | PyMuPDF + pdfplumber + marker |
| Office(docx/xlsx) | PK 开头 | office | python-docx / openpyxl |
| 老格式(.doc/.xls) | OLE 复合文档 | legacy | libreoffice 转 docx/xlsx |
| 图片 | PNG/JPG/GIF 头 | image | PaddleOCR + 视觉 LLM |
| 文本 | 其余 | text | 直接读取 |
| 加密 PDF | %PDF 但解密失败 | encrypted | 提示需密码或人工解密 |

## 二、降级链

每步记录置信度，低于阈值进人工复核队列：

```
原生解析(PyMuPDF/docx)
   |-- 失败/文本为空 --> OCR(PaddleOCR)
   |-- 仍不足 --> 视觉 LLM(GPT-4o) 兜底
```

## 三、PDF 管线分页产出

每页输出：文本块、表格、图片（过滤 <1KB 图标）。关键图片再送视觉 LLM 做 general 分析并输出结构化字段。表格遇合并单元格/多级表头时切换 table-transformer 或 camelot。

## 四、批量并行配置

- 并发：ThreadPoolExecutor + asyncio.Semaphore(5) 控制并发。
- 成本熔断：设 token 预算上限，简单文件只走 OCR 不调视觉 LLM。
- 容错：asyncio.gather 收集结果容忍异常，失败项落 bad case 队列重试。

## 五、质量门控清单

- [ ] 文件经统一路由分发，无需调用方判断格式
- [ ] 每环节有置信度，低置信度标记人工复核
- [ ] 原生解析失败有 OCR/视觉 LLM 降级路径
- [ ] 批量有并发控制和成本熔断
- [ ] 加密/老格式有明确提示而非静默失败
