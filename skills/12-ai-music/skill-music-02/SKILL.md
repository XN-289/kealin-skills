---
name: ai-music-prompt-engineering
description: 为 Suno / Udio / MusicGen 等 AI 音乐平台编写精确的生成 Prompt。当用户要写音乐提示词、音乐生成 prompt、风格标签、控制音乐结构(Verse/Chorus/Bridge)、指定乐器/BPM/调性、做品牌音乐描述、批量生成特定风格背景音乐、或音乐生成结果不符合预期需要优化 prompt 时使用。覆盖风格标签分层、情绪-能量坐标系、平台特定格式。不用于工具选型(见 ai-music-tool-selection)、不用于歌词正文创作(见 ai-lyric-writing)。
license: MIT
metadata:
  domain: 12-ai-music
  category: prompt-engineering
  skill_id: "12-02"
  version: "2.0"
  author: kealin
---

# AI 音乐 Prompt 工程

目标是写出能让 AI 音乐平台稳定生成符合预期作品的 Prompt,把"碰运气试词"变成"可复用的结构化描述"。

## 核心约束

1. **风格描述要具体到子类型,不用大类词。** "pop" 太泛,"synth-pop with 80s drum machine" 才有效;大类词几乎必然生成平庸结果。
2. **情绪和能量分开描述。** 情绪(sad/hopeful)决定色彩,能量(low/high)决定强度;混为一谈会让模型困惑。
3. **结构标记用平台原生语法。** Suno 用 `[Verse]` `[Chorus]`,Udio 用 `#` 标签;用错语法标记会被当歌词处理。
4. **乐器指定给具体名而非笼统词。** "strings" 弱,"cello and pizzicato violin" 强。
5. **先固定风格骨架,再迭代情绪/乐器。** 一次改太多变量无法判断哪个起作用。

## 执行步骤

### 1. 构建 Prompt 骨架(五要素)
风格(子类型) + 年代/地域 + 情绪 + 能量 + 乐器 + 结构。缺要素越多,结果越随机。

### 2. 风格标签分层(详见 assets/style-tag-library.md)

| 层级 | 示例 | 说明 |
|------|------|------|
| 大类(慎用) | pop, rock, electronic | 太泛,仅作背景 |
| 子类型 | synth-pop, lo-fi hip-hop | 精准,主用 |
| 子子类型 | 80s synth-pop, dark lo-fi | 更精准 |
| 跨界 | synth-pop + orchestral | 创新但需测试 |

### 3. 情绪-能量二维定位

```
        高能量
          |
 anxious | epic
 ---------+---------
 calm    | hopeful
          |
        低能量
  负情绪 ←——→ 正情绪
```
每次明确选一个象限(如"calm 象限 = 低能量负情绪 = 忧郁 lo-fi")。

### 4. 平台特定格式

| 平台 | 风格字段 | 结构标记 | 时长控制 |
|------|----------|----------|----------|
| Suno | Style 标签 | `[Verse]` `[Chorus]` `[Bridge]` `[Outro]` | 续写 Extend |
| Udio | `#tag` 标签 | manual mode 段落标签 | 15分钟分段 |
| MusicGen | 文本描述 | 无原生结构(纯描述) | duration 参数 |

## 高频踩坑点

| 问题 | 原因 | 解决 |
|------|------|------|
| 生成结果风格平庸 | 用了大类词"pop/rock" | 换子类型+年代+地域 |
| 人声听不清歌词 | prompt 没标"clear vocals" | 加 "clear lead vocal, articulate pronunciation" |
| 结构混乱没有副歌 | 缺结构标记 | Suno 加 `[Chorus]`,Udio 用 manual mode |
| 情绪不对 | 只写了风格没写情绪 | 补情绪+能量象限定位 |
| 风格描述太长模型忽略 | 堆砌十几个标签 | 控制在 5-8 个核心标签,按重要性排序 |

## 输出格式

```markdown
# 音乐 Prompt 方案
## 风格描述
<子类型 + 年代 + 地域, 5-8 标签>
## 情绪与能量
情绪:<> 能量:<高/中/低> 象限:<>
## 乐器
<具体乐器名, 2-4 个>
## 结构(Suno/Udio)
[Verse] ... [Chorus] ... [Bridge] ... [Outro]
## 平台适配
- Suno: <style 标签>
- Udio: <#tags>
- MusicGen: <完整描述句>
```

## 验收清单

- [ ] 风格用了子类型而非大类
- [ ] 情绪与能量分别指定
- [ ] 结构标记用了平台原生语法
- [ ] 乐器用具体名
- [ ] 给了至少 1 个变体用于 A/B 测试
