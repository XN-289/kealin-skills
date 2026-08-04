---
name: ai-realtime-interactive-applications
description: AI 实时交互应用设计。当用户需要构建实时语音助手、实时视频流分析、流式文本生成、实时翻译、会议实时纪要、直播互动 AI，或提到实时语音交互、实时视频分析、流式响应、低延迟AI、端到端语音、实时对话时使用。覆盖 WebSocket 实时架构、VAD 打断、流式管线、延迟优化。不负责离线批量处理（属 17-04）或非实时的语音转写（属 17-02）。
license: MIT
metadata:
  domain: 17-ai-multimodal
  category: realtime-interaction
  skill_id: "17-09"
  version: "2.0"
  author: kealin
---

# AI 实时交互应用

目标是构建低延迟的实时交互系统。核心铁律：延迟优先于质量——实时场景宁可降准确率也要保响应速度，全链路流式化，避免任何阻塞批处理。（端到端延迟预算分配与降级策略见 `assets/realtime-latency-budget-template.md`）

## 核心约束

1. **延迟优先**：实时语音端到端延迟须小于 1 秒（用户说完到 AI 出声），否则体验崩塌。
2. **全链路流式**：ASR、LLM、TTS 全部流式，边收边处理边输出，禁止等完整结果再传下一步。
3. **支持打断**：检测到用户开口立即取消当前 AI 输出（server_vad + response.cancel），切换聆听。
4. **优雅降级**：弱网自动降音频质量/视频帧率，保持基本可用，不能完全卡死。
5. **状态化会话**：实时会话有状态，妥善管理连接、对话上下文、重连恢复。

## 执行步骤

### 1. 实时语音架构（OpenAI Realtime API）

WebSocket 长连接 + 服务端 VAD + 流式 ASR/LLM/TTS。会话参数：modalities（text+audio）、voice、pcm16 格式、turn_detection（server_vad threshold 0.5、silence_duration 500ms）。并行处理音频收发：持续 input_audio_buffer.append 发送上行的同时接收 response.audio.delta 播放。

### 2. 打断处理

监听 input_audio_buffer.speech_started 事件，若 AI 正在说话则发 response.cancel 立即停止输出，清空播放缓冲，切回聆听态。误触发会损害体验，需调 VAD 阈值平衡。

### 3. 实时视频流分析

RTSP 流按目标 fps（监控 5fps 足够）采样，YOLO 做目标检测/异常行为分类。告警策略：连续 N 帧检测到违规才触发，避免单帧误报。违规发生到告警推送须小于 3 秒。

### 4. 流式文本生成优化

- 首 token 时间（TTFT）比总时长更影响体感，用流式 stream=True。
- 模型路由：简单查询路由小模型降延迟，复杂查询才用大模型。
- 缓存：高频问题缓存结果，命中直接返回。

### 5. 实时翻译（会议场景）

说话人分离 -> ASR（中文 Paraformer、英文 Whisper）-> 双向翻译 -> 字幕展示。从发言到字幕显示须小于 2 秒。

## 高频踩坑点

| 问题 | 原因 | 解决方案 |
|------|------|----------|
| 延迟超标体验差 | 某环节阻塞批处理 | 全链路流式化，测量 TTFT 和 ITL |
| 打断误触发 | VAD 阈值过低 | 调 silence_duration 和 threshold，加确认帧 |
| 弱网断连 | 网络抖动 | 自动重连续接上下文，降音频质量保可用 |
| 背景噪声识别差 | 麦克风收音差 | 前端 AEC/降噪，或用抗噪模型 |
| 并发成本爆炸 | 每会话独占连接资源 | 弹性扩缩容，设并发上限和排队 |
| 视频带宽吃满 | 高帧率高分辨率 | 边缘计算降帧采样，关键帧才送云 |

## 输出格式

> 完整可复用模板见 `assets/realtime-latency-budget-template.md`，复制后按项目场景填充。

`json
{
  "realtime_session": {
    "session_id": "rt-session-001",
    "modality": "voice",
    "status": "active",
    "latency_stats": {"ttft_ms": 230, "avg_itl_ms": 45, "p99_itl_ms": 120}
  },
  "stream_config": {
    "audio_format": "pcm16",
    "chunk_size_ms": 100,
    "vad_enabled": true,
    "interruption_enabled": true
  },
  "quality_metrics": {"asr_accuracy": 0.96, "response_relevance": 0.92, "user_satisfaction": 4.2}
}
`

## 验收清单

- [ ] 端到端延迟达标（语音小于1秒，翻译小于2秒，视频告警小于3秒）
- [ ] ASR/LLM/TTS 全链路流式，无阻塞环节
- [ ] 支持用户打断（VAD + response.cancel）
- [ ] 弱网有降级策略（降质保可用）
- [ ] 会话状态可管理、支持重连恢复