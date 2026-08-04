# 音频诊断与响度参考

> 先按诊断清单逐项听辨标注问题,再针对性处理;响度按发布平台定,多平台按 -14 LUFS。

## 诊断清单(逐项听辨标注)

| 问题类型 | 听感特征 | 推荐处理 | 起始参数 |
|----------|----------|----------|----------|
| 恒定底噪 | 嗡嗡/嘶嘶持续 | RNNoise / DeepFilterNet / 采样降噪 | 强度 0.3 起 |
| 瞬态噪声 | 咔哒/爆音偶发 | De-click / 手动剪 | - |
| 削波(clipping) | 爆音失真 | De-clip / 降电平重录更佳 | - |
| 过多混响 | 空旷/拖尾 | De-reverb(AI) | 强度 0.4 起 |
| 齿音过重 | 嘶嘶刺耳 | De-esser | 5-9kHz |
| 电平波动 | 忽大忽小 | 压缩 + 响度归一 | ratio 2-4:1 |

## 处理链顺序(固定)

```
降噪(最前) → EQ(高通去轰鸣/提亮) → 压缩(控动态) → 响度归一(最后,母带级)
```
每步后试听;越闷→恢复高频;动态全无→降 ratio。

## EQ 频段速查

| 频段 | 作用 |
|------|------|
| <80Hz | 高通切除轰鸣/隆隆声 |
| 200-400Hz | 控"闷/箱声" |
| 3-5kHz | 提亮增人声存在感 |
| 5-9kHz | 齿音区(过重用 De-esser) |
| 8kHz+ | 空气感 |

## 响度标准总表

| 平台/场景 | 目标 LUFS | True Peak |
|-----------|-----------|-----------|
| Spotify | -14 | -1 dBTP |
| YouTube | -14 | -1 dBTP |
| Apple Music | -16 | -1 dBTP |
| Amazon Music | -14 | -2 dBTP |
| 播客(通用) | -16 | -1 dBTP |
| 有声书(ACX) | -18 ~ -23 | -3 dBTP |
| CD/无损发行 | -9 ~ -8 | -0.3 dBTP |

## FFmpeg loudnorm 两遍法(最准)

```
# 第一遍:测量
ffmpeg -i input.wav -af loudnorm=I=-14:TP=-1:LRA=11:print_format=json -f null - 2> measure.txt
# 第二遍:用测量值应用(填入 measured 值)
ffmpeg -i input.wav -af loudnorm=I=-14:TP=-1:measured_I=<填>:measured_TP=<填>:measured_LRA=<填>:measured_thresh=<填> -c:a pcm_s16le output.wav
```

## 常见降噪工具

- **RNNoise**:实时轻量,适合恒定底噪
- **DeepFilterNet**:高质量,稍慢
- **Audacity 采样降噪**:需先采纯噪声样本
- **Adobe Podcast Enhance**:一键 AI 降噪(在线,适合快速修复)