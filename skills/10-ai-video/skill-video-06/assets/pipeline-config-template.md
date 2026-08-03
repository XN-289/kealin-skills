# 批量生产流水线配置模板

> 复制使用。批量生产的生命线是「可复现 + 留变量位 + 质量门槛」。

## 流水线阶段

```
选题生成 -> 脚本撰写 -> 语音合成(TTS) -> 素材搜索/生成 -> 视频合成 -> 字幕生成 -> 最终渲染
```

## 配置模板（yaml）

```yaml
video:
  width: 1080
  height: 1920
  fps: 30
  duration: 60
voice:
  engine: edge-tts          # edge-tts / CosyVoice / ElevenLabs
  language: zh-CN
  speed: 1.0
subtitle:
  enabled: true
  font: "Microsoft YaHei"
  size: 36
  stroke: "#000000"
material:
  source: ai_generated      # ai_generated / pixabay / pexels
  license_whitelist: [ai_generated, pixabay, pexels, owned]
quality_gate:
  min_resolution: 1080
  audio_video_sync: true
  subtitle_spellcheck: true
```

## 脚本模板（留变量位）

```
钩子（变量）：{{hook}}
痛点/背景：{{pain_point}}
核心内容：{{main_content}}
案例/证据：{{example}}
行动号召：{{cta}}
```
每条视频只替换 {{变量}}，骨架固定保证一致性，变量位保证不千篇一律。

## 工具选型对照

| 阶段 | 选项 | 推荐（批量） |
|------|------|------------|
| 选题/脚本 | GPT/Claude + 模板 | 模板留变量位 |
| TTS | edge-tts / CosyVoice / ElevenLabs | edge-tts(免费) 或 CosyVoice(中文) |
| 素材 | AI 生成 / Pixabay / Pexels | AI 生成（版权最清） |
| 合成 | FFmpeg / moviepy | FFmpeg（稳定） |
| 字幕 | Whisper + 词表 | Whisper + 专有名词纠错 |
| 渲染 | FFmpeg | 统一参数 1080x1920@30fps |

## 质量门槛（每条必过）

- [ ] 分辨率 ≥ 1080
- [ ] 音画同步（时间轴对齐）
- [ ] 字幕无错别字（专有名词纠错）
- [ ] 无黑屏/卡顿
- [ ] 发布前人工抽检 ≥10%

## 版权风控

| 来源 | 许可证 | 商用 |
|------|--------|------|
| AI 生成 | 平台条款 | 核实后可用 |
| Pixabay/Pexels | 免版权 | 可（核查署名） |
| 来源不明 | 未知 | 默认禁用 |

## 试产与放量

```
阶段1：3-5 条试产 -> 看完播率/限流信号 -> 达标
阶段2：放量 10-20 条 -> 持续监控 -> 稳定
阶段3：规模化 -> 异常立即停线排查
```

## 流水线验收 checklist

- [ ] 7 阶段工具落地
- [ ] 脚本模板留变量位
- [ ] 版权白名单明确
- [ ] 质量门槛 + 人工抽检
- [ ] 先小批量验证