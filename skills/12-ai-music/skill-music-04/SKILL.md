---
name: ai-music-remix-stem
description: 对已生成的 AI 音乐做风格迁移、分轨(stem separation)、混音与母带处理。当用户要把一首歌改编成不同风格(acoustic/lo-fi/club remix)、分离人声/鼓/贝斯/和声轨道做混音、做 DJ set 素材、或要把 AI 生成的多首片段拼接混音成串烧时使用。覆盖 Demucs/Spleeter 分轨、风格迁移工作流、混音电平与母带响度标准。不用于从零生成新音乐(见 ai-music-tool-selection)、不做人声克隆换声(见 ai-voice-conversion)。
license: MIT
metadata:
  domain: 12-ai-music
  category: remix-postproduction
  skill_id: "12-04"
  version: "2.0"
  author: kealin
---

# AI 音乐风格迁移与混音

目标是把"一首还不错的 AI 生成曲"加工成"多版本、可商用、混音达标"的成品,而不是停留在原始生成态。

## 核心约束

1. **分轨是混音和风格迁移的前提。** 不分轨直接整体处理,人声和乐器会互相污染;Demucs v4 是当前最佳开源分轨。
2. **风格迁移的本质是替换伴奏保留人声(或反之)。** 先分轨出人声 stem,再叠加新风格伴奏,比整体重生成可控。
3. **响度标准化是发布的硬要求。** Spotify/YouTube/Apple 各有目标响度(-14 LUFS 等),不达标会被平台二次压缩劣化。
4. **母带处理放在最后。** 混音未定就做母带等于在地基没干时刷墙漆。
5. **保留原始分轨存档。** 后续任何修改都基于 stem,不要只存混音成品。

## 执行步骤

### 1. 分轨(Stem Separation)

推荐 Demucs v4(htdemucs 模型),分离为 vocals/drums/bass/other 四轨。

- **命令**:`python -m demucs --two-stems vocals input.mp3`(二分,只要人声/伴奏)或四轨模式 `-n htdemucs`(见 assets/mixing-reference.md 命令速查)。
- **模型选择判断**:常规用 htdemucs(快);最终成品用 htdemucs_ft(更精细但慢 2-3 倍)。
- **质量评估**:听人声轨有无漏伴奏、伴奏轨有无残留人声;分轨质量决定后续上限。人声有"水声"伪影→换 htdemucs_ft 或加轻降噪。

### 2. 风格迁移工作流(按可控性选方案)

- **方案A(保留人声换伴奏,精细可控)**:分轨取人声 → 用 Suno/Udio/MusicGen 生成新风格伴奏 → 对齐 BPM/调性 → 混音合成。适合翻唱/改编。
- **方案B(整体重生成同词,自然不可控)**:取原歌词 + 新风格 prompt 重新生成(Suno Extend/Replace 段)。适合要"全新听感"。
- 判断:要保留原人声情感→A;要彻底重做→B。两者可混用(主体 A,个别段 B)。

### 3. 混音电平(详见 `assets/mixing-reference.md`,按轨道角色定电平)

| 轨道 | 建议电平 | 要点 |
|------|----------|------|
| 人声 | -6 ~ -3 dB | 主角,最突出;切 80Hz 以下轰鸣,3-5kHz 提亮 |
| 鼓 Kick/Snare | -8 ~ -5 dB | 节奏骨架;Kick 主能量 60-100Hz |
| 贝斯 | -10 ~ -7 dB | 与 kick 不打架;sidechain 让出基频 |
| 和声/其他 | -15 ~ -10 dB | 补充不抢;hi-hat 8kHz+ |

电平判断:人声必须最突出(主角);贝斯与 kick 低频冲突时用 sidechain 压缩让 kick 让出 60-80Hz。

### 4. 母带响度标准(按发布平台选目标 LUFS)

| 平台 | 目标 LUFS | True Peak |
|------|-----------|-----------|
| Spotify / YouTube | -14 LUFS | -1 dBTP |
| Apple Music | -16 LUFS | -1 dBTP |
| CD/无损 | -9 ~ -8 LUFS | -0.3 dBTP |

判断:多平台发布按最通用的 -14 LUFS;响度超标会被平台强压发闷,宁低勿超。FFmpeg 两遍 loudnorm 最准(见 assets)。

### 5. 拼接串烧

统一各段 BPM 与调性(可用 time-stretch/pitch-shift)→ 交叉淡入淡出(crossfade 2-4 拍)→ 整体母带。

## 高频踩坑点

| 问题 | 原因 | 解决方案 |
|------|------|----------|
| 分轨后人声有"水声"伪影 | Demucs 模型有残留 | 换 htdemucs_ft(更精细慢),或加轻降噪 |
| 风格迁移后人声与新伴奏调性不合 | 没对齐调性/BPM | 用 pitch-shift/time-stretch 对齐,或重新选伴奏调 |
| 发布后被平台压得发闷 | 响度超标平台强压 | 按目标 LUFS 母带,-14 LUFS 最通用 |
| 贝斯和 kick 浑浊 | 低频冲突 | sidechain 或 EQ 给 kick 让出 60-80Hz |
| 母带做了又返工混音 | 顺序错了 | 混音定稿后再母带,母带后只做微调 |
| 只存了混音成品改不动 | 没存分轨 | 始终保留原始分轨与混音工程存档 |

## 输出格式

交付一个混音交付包(电平与响度对照 `assets/mixing-reference.md`):

```markdown
# 混音交付包
## 分轨清单
- vocals.wav / drums.wav / bass.wav / other.wav
## 混音参数
- 各轨电平(对照 assets 参考表) / EQ 要点 / 动态处理
## 母带
- 目标平台:<> 目标 LUFS:<> True Peak:<>(对照 assets 响度表)
## 成品
- <文件名>.wav(母带) + 各分轨存档 + 混音工程
```

## 验收清单

- [ ] 已用 Demucs 分轨并检查分轨质量(人声无残留伴奏)
- [ ] 各轨电平符合参考表,人声最突出,无削波
- [ ] 低频(kick/bass)无浑浊,必要时 sidechain
- [ ] 母带响度达目标平台标准(按平台选 LUFS)
- [ ] 保留原始分轨与混音工程存档