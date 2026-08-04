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

### 1. 构建 Prompt 骨架(五要素优先级)

要素按重要性排序,缺要素越多结果越随机:**风格(子类型) > 情绪 > 能量 > 乐器 > 结构**。预算有限(标签数受 token 限制)时优先保前两项。判断要点:

- **风格**:必须给到子类型层(如 "lo-fi hip-hop" 而非 "electronic");不确定子类型时用 `assets/style-tag-library.md` 的分层表查。
- **情绪**:挑一个主情绪词,必要时配一个辅情绪(如 "melancholic, slightly hopeful")。
- **能量**:明确低/中/高,与情绪配对定象限(见步骤 3)。
- **乐器**:2-4 个具体乐器名,用 `assets/style-tag-library.md` 的乐器具体化对照把 "strings" 换成 "cello, pizzicato violin"。
- **结构**:有歌词时给段落标记;纯音乐可省。

### 2. 风格标签分层(详见 `assets/style-tag-library.md`)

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
象限选定后情绪词与能量词据此填写,避免自相矛盾(如 "sad but high energy" 模型会乱)。

### 4. 平台特定格式(按目标平台二选一,语法不可混用)

| 平台 | 风格字段 | 结构标记 | 时长控制 |
|------|----------|----------|----------|
| Suno | Style 标签 | `[Verse]` `[Chorus]` `[Bridge]` `[Outro]` | 续写 Extend |
| Udio | `#tag` 标签 | manual mode 段落标签 | 15分钟分段 |
| MusicGen | 文本描述 | 无原生结构(纯描述) | duration 参数 |

判断:Suno 标签放在独立 Style 框;Udio 的 `#tag` 要在歌词区之外;MusicGen 是一句完整自然语言描述。

### 5. 迭代优化(单变量法)

结果不符预期时,一次只改一个要素再生成,对比定位问题(风格/情绪/结构/人声)。

## 高频踩坑点

| 问题 | 原因 | 解决方案 |
|------|------|----------|
| 生成结果风格平庸 | 用了大类词"pop/rock" | 换子类型+年代+地域 |
| 人声听不清歌词 | prompt 没标"clear vocals" | 加 "clear lead vocal, articulate pronunciation" |
| 结构混乱没有副歌 | 缺结构标记 | Suno 加 `[Chorus]`,Udio 用 manual mode |
| 情绪不对 | 只写了风格没写情绪 | 补情绪+能量象限定位 |
| 风格描述太长模型忽略 | 堆砌十几个标签 | 控制在 5-8 个核心标签,按重要性排序 |
| 一次改三个变量效果乱 | 无法归因 | 单变量迭代,每轮只改一项 |

## 输出格式

交付一段可粘贴的音乐 Prompt(对照 `assets/style-tag-library.md` 的乐器具体化对照填乐器名):

```markdown
# 音乐 Prompt 方案
## 风格描述
<子类型 + 年代 + 地域, 5-8 标签>
## 情绪与能量
情绪:<> 能量:<高/中/低> 象限:<epic/anxious/hopeful/calm>
## 乐器
<具体乐器名, 2-4 个, 引用 assets 乐器对照>
## 结构(Suno/Udio)
[Verse] ... [Chorus] ... [Bridge] ... [Outro]
## 平台适配
- Suno: <style 标签>
- Udio: <#tags>
- MusicGen: <完整描述句>
## A/B 变体
<至少 1 个变体用于对比,如换一件乐器或换象限>
```

## 验收清单

- [ ] 风格用了子类型而非大类
- [ ] 情绪与能量分别指定且象限一致
- [ ] 结构标记用了平台原生语法(无混用)
- [ ] 乐器用具体名(非 strings/drums 笼统词)
- [ ] 标签总数 5-8 个,按重要性排序
- [ ] 给了至少 1 个变体用于 A/B 测试