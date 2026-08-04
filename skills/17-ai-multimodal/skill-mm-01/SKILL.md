---
name: multimodal-ai-capability-landscape
description: 多模态 AI 模型选型与能力对比。当用户需要为项目选择视觉/音频/视频模型、对比 GPT-4o / Gemini / Claude / Qwen-VL 能力、做成本效益分析、设计混合模型架构，或提到多模态模型对比、视觉能力评测、音频模型选择、视频理解能力、模型能力矩阵时使用。不负责具体调用代码实现（属 17-02 等）或纯文本模型选型。
license: MIT
metadata:
  domain: 17-ai-multimodal
  category: multimodal-model-selection
  skill_id: "17-01"
  version: "2.0"
  author: kealin
---

# 多模态 AI 能力全景与选型

目标是根据具体任务选最合适的多模态模型，而不是盲目追求"最强模型"。模型能力矩阵快速演进，公开排名仅供参考，必须在自己的数据上验证。

## 核心约束

1. **任务优先选型**：先拆解子任务（OCR / 图表 / 长视频 / 实时语音），再按子任务选模型，单一模型很难全场景最优。
2. **成本感知路由**：高频低价值任务用小模型，低频高价值任务用大模型；选型前必须算 token 预算，避免上线即超支。
3. **必须有降级兜底**：主模型不可用或超时时自动切备用模型，保证服务连续性。
4. **模型会幻觉**：多模态模型可能"看到"图中不存在的内容，关键场景（医疗、金融）必须人工复核。
5. **能力随时变化**：模型定价和能力每季度都在变，选型决策要定期重测，不要写死结论。

## 执行步骤

### 1. 需求场景分类

把多模态需求拆成视觉、音频、视频三类，定位到最细的子任务：

| 大类 | 子任务示例 |
|------|-----------|
| 视觉 | 图像理解、OCR、图表分析、文档解析 |
| 音频 | 语音识别、说话人分离、情感分析、TTS |
| 视频 | 视频摘要、时间定位问答、异常检测、视频生成 |

### 2. 视觉模型能力对比

| 模型 | 强项 | 定价（input/1M tokens） | 备注 |
|------|------|--------------------------|------|
| GPT-4o / 4o-mini | 通用图像理解、图表、数学公式 | $2.50 / $0.15 | 首 token ~500ms |
| Gemini 2.0 Flash/Pro | 长视频、多图对比、原生多模态 | $0.10 / $1.25 | 1M context window |
| Claude 3.5 Sonnet/Haiku | 文档理解、代码截图、长文档 | $3 / $0.25 | PDF 原生解析 |
| Qwen-VL-Max/Plus | 中文 OCR、细粒度定位、Grounding | 0.02/千 / 0.008/千 | 支持 bounding box 输出 |

> 定价仅为参考，实际以厂商最新价目为准。

### 3. 音频能力对比

| 方案 | ASR 准确率 | 定价 | 延迟 | 适用 |
|------|-----------|------|------|------|
| Whisper v3 | 95%+（多语言） | $0.006/分钟 | ~2s（30s 音频） | 批量转写、专业术语 |
| GPT-4o-audio | 97%+（英语） | $0.06/分钟 | ~1s | 实时对话、情感理解 |
| Gemini 2.0 Flash | 94%+（多语言） | $0.10/1M tokens | ~1.5s | 长音频、多模态融合 |

### 4. 视频理解帧采样策略

- **Gemini 原生上传**：2.0 支持直接传视频文件（最长 2 小时），无需手动抽帧，长视频首选。
- **通用抽帧**（适用 GPT-4o 等）：均匀采样 1fps、上限 20 帧；或关键帧检测（场景变化阈值 0.3）；运动自适应用于动作识别。

```python
# 通用抽帧（GPT-4o 等），Gemini 用 native 上传更优
def extract_frames(video_path, fps=1, max_frames=20):
    import cv2, base64
    cap = cv2.VideoCapture(video_path)
    interval = int(cap.get(cv2.CAP_PROP_FPS) / fps)
    frames, i = [], 0
    while cap.isOpened() and len(frames) < max_frames:
        ret, frame = cap.read()
        if not ret: break
        if i % interval == 0:
            _, buf = cv2.imencode(".jpg", frame, [cv2.IMWRITE_JPEG_QUALITY, 85])
            frames.append(base64.b64encode(buf).decode())
        i += 1
    cap.release()
    return frames
```

### 5. 构建能力矩阵并按任务路由

把子任务映射到模型，配合成本预算给出推荐组合。示例路由规则：中文 OCR -> qwen-vl-max；图表/通用 VQA -> gpt-4o-mini（低成本）；代码截图 -> claude-3.5-sonnet；长视频 -> gemini-2.0-flash；实时音频 -> gpt-4o-audio。（能力矩阵与成本路由模板见 `assets/multimodal-capability-matrix.md`）

## 高频踩坑点

| 问题 | 原因 | 解决方案 |
|------|------|----------|
| 英文模型在中文场景掉点 | 训练数据偏向英文 | 中文任务优先 Qwen-VL，并在自有数据上 benchmark |
| 实时场景延迟超标 | 大模型首 token 慢 | 实时语音控制在 500ms 内，必要时降级到流式小模型 |
| 图像分辨率超限被拒 | 多数模型上限约 4096x4096 | 上传前压缩/裁剪，关键区域单独裁切送检 |
| 幻觉标注不存在内容 | 模型倾向补全合理细节 | 关键结果多模型交叉验证 + 人工复核 |
| 批量调用成本失控 | 高分辨率图 token 消耗大 | 实现 token 预算管理，低价值任务路由小模型 |

## 输出格式

> 完整可复用模板见 `assets/multimodal-capability-matrix.md`，复制后按项目场景填充。

```json
{
  "capability_assessment": {
    "task_type": "chinese_ocr",
    "recommended_model": "qwen-vl-max",
    "confidence": 0.92,
    "alternatives": ["gpt-4o", "claude-3.5-sonnet"]
  },
  "cost_estimate": {"per_1k_calls": 12.5, "currency": "USD",
    "breakdown": {"input_tokens": 8.0, "output_tokens": 4.5}},
  "performance_benchmark": {"accuracy": 0.95, "avg_latency_ms": 800, "p99_latency_ms": 2100},
  "model_matrix": {"vision": ["gpt-4o", "gemini-2.0-flash"],
    "audio": ["whisper-v3", "gpt-4o-audio"], "video": ["gemini-2.0-flash"]}
}
```

## 验收清单

- [ ] 子任务已拆解到最细粒度并映射到模型
- [ ] 给出 token 预算估算和成本路由建议
- [ ] 关键任务有降级兜底模型
- [ ] 高风险场景（医疗/金融）标注"需人工复核"
- [ ] 引用的定价/能力有"以最新价目为准"提示