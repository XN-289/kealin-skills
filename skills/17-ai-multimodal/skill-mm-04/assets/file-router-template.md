# 文件路由配置模板

按文件头判断优先于 MIME。路由层需处理：加密 PDF（提示需密码）、老格式（转新版）、未知格式（降级文本）。

| 格式 | 文件头/扩展 | 处理器 | 主工具 |
|------|-------------|--------|--------|
| PDF | 百分号PDF 开头 | pdf | PyMuPDF + pdfplumber + marker |
| Office | PK 开头 | office | python-docx / openpyxl |
| 图片 | PNG/JPG 头 | image | PaddleOCR + 视觉 LLM |
| 文本 | 其余 | text | 直接读取 |

降级链：原生解析 -> OCR -> 视觉 LLM。每步记录置信度，低于阈值进人工复核队列。