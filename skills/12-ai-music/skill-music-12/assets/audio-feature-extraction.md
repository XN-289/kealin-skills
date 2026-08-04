# 音频特征提取与可视化技术栈

> 先提取特征(BPM/onset/能量/频谱)再设计视觉;音画映射按"低频驱动形体、高频驱动细节"。本文件同时覆盖可视化技术栈。

## 特征提取(librosa)

```python
import librosa
y, sr = librosa.load("song.wav", sr=44100)
# BPM 与节拍
tempo, beats = librosa.beat.beat_track(y=y, sr=sr)
# onset(变化点,用于视觉切换)
onsets = librosa.onset.onset_detect(y=y, sr=sr, units="time")
# 能量(RMS)
rms = librosa.feature.rms(y=y)[0]
# 频谱
S = librosa.stft(y)
```
输出 onset 时间戳数组即可驱动视觉事件时间轴。

## 可视化技术栈

### 实时网页
- **p5.js + p5.sound**:2D 频谱/粒子,入门快
- **Three.js + Tone.js/Web Audio**:3D 场景,效果强
- **wavesurfer.js**:波形展示
- **anime.js**:补间动画

### 离线视频
- **节拍切片 + AI 视频生成**(Runway/Pika/Sora):按段生成
- **After Effects + 音频关键帧**:传统 MV
- **脚本渲染**:p5.js 录屏 / manim / FFmpeg 拼帧

## 音画映射设计原则

| 音频特征 | 视觉响应 | 映射层级 |
|----------|----------|----------|
| onset | 闪屏/缩放/形变 | 瞬时事件 |
| BPM | 基础脉动频率 | 持续节奏 |
| RMS 能量 | 亮度/粒子密度 | 渐变强度 |
| 频谱 | 频率条/颜色 | 频域映射 |
| 结构(副歌/主歌) | 场景/色调大切换 | 段落级 |

> 核心原则:低频驱动形体,高频驱动细节;副歌高能量段视觉要爆。

## 导出规格速查

| 目标 | 规格 |
|------|------|
| YouTube | 1080p/4K,H.264,音轨 AAC 48kHz |
| 短视频 | 竖屏 1080x1920,15-60s |
| 网页 | 静态托管,WebGL 兼容性测试 |

## 性能优化(网页实时)

- 预计算特征(BPM/onset/能量)存 JSON,渲染只读数据,防每帧重算卡顿。
- 粒子数按能量动态调整(低能量减粒子,高能量加)。
- 用 requestAnimationFrame 同步,避免 setInterval 漂移。