---
name: ai-video-prompt-engineering
description: 为 AI 视频生成（Sora/Kling/Runway/Veo 等）撰写结构化 Prompt，精确控制镜头运动、景别、光照、风格与质量。当用户要写视频 Prompt、描述运镜/镜头语言、统一多片段视觉风格、做负面提示词、跨工具迁移 Prompt、批量内容生产、或提到「视频Prompt / 运镜描述 / 镜头语言 / 视频风格词 / 负面提示词」时使用。给出镜头/光照/风格词汇表与组装模板。不用于工具选型、剪辑后期、配音。
license: MIT
metadata:
  domain: 10-ai-video
  category: prompt-engineering
  skill_id: "10-02"
  version: "2.0"
  author: kealin
---

# AI 视频 Prompt 工程

目标是用结构化的镜头语言让模型生成可控、连贯的视频，而不是堆砌华丽形容词。视频 Prompt 与文生图 Prompt 的关键差异在于必须描述「运动」与「时间」。

## 核心约束

1. **先定镜头运动，再定画面。** 视频的本质是运动，camera movement 比画面细节更能决定结果。不写运镜等于把运动控制权交给随机。
2. **遵守「主体+动作 → 环境 → 镜头 → 光照 → 风格 → 质量」语序。** 语序混乱会导致模型抓错重点，主体被环境淹没。
3. **负面提示词要具体可执行。** 写「模糊、变形、多余手指、水印、文字」而非「不要难看」。
4. **多片段风格一致性靠「固定风格短语 + 固定种子」。** 同项目所有 Prompt 共用一段风格修饰语，而非每段各写各的。
5. **跨工具迁移必须重测。** 同一 Prompt 在不同工具上效果差异显著，不能假设可移植；中英文版也要分别测试。

## 执行步骤

### 1. 按 7 要素组装 Prompt

```
[主体+动作], in [环境设定], Camera: [镜头语言], Lighting: [光照], [视觉风格], [质量修饰]
```

示例：
> A young woman walking through a rain-soaked Tokyo alley at night, Camera: slow dolly in tracking from behind, Lighting: neon-lit, wet reflections, cinematic, 4K, shallow depth of field.

### 2. 镜头语言词汇表（核心价值）

**运镜 camera movements**

| 类型 | 英文表达 | 适用 |
|------|---------|------|
| 摇镜 pan | camera pans left/right revealing... | 展示全景 |
| 俯仰 tilt | camera tilts up to show... | 展示高度 |
| 变焦 zoom | slow zoom in on the face / zoom out to reveal | 强调/揭示 |
| 推拉 dolly | dolly in towards subject / dolly out | 电影感 |
| 跟拍 tracking | tracking shot following subject from the side | 跟随主体 |
| 环绕 orbital | orbital shot circling around subject | 展示立体 |
| 希区柯克 vertigo | dolly zoom, vertigo effect | 不安/震撼 |
| 手持 handheld | handheld documentary style, slight shake | 纪实感 |

**景别 shot types**：extreme wide shot（建立镜头）/ wide shot（全身）/ medium shot（腰部以上）/ close-up（面部）/ extreme close-up（眼部）/ over-the-shoulder / POV（第一人称）。

### 3. 光照与氛围关键词

| 氛围 | 关键词 |
|------|--------|
| 黄金时刻 | golden hour lighting, warm tones, long shadows |
| 蓝调时刻 | blue hour, twilight, soft diffused light |
| 霓虹赛博 | neon lighting, cyberpunk, colorful reflections |
| 黑色电影 | film noir, high contrast, dramatic shadows |
| 科幻 | cool blue tones, volumetric fog |
| 浪漫 | soft warm pastels, lens flare |

### 4. 风格修饰词库（按风格族选一组复用）

- 写实：photorealistic, 8K, highly detailed, professional photography, DSLR
- 电影：cinematic, anamorphic, film grain, color graded, shot on Arri Alexa
- 动漫：anime style, Studio Ghibli, cel shaded, vibrant
- 纪录片：documentary style, natural lighting, 4K, professional cinematography

### 5. 负面提示词模板

```
blurry, distorted, deformed, extra limbs, extra fingers, mutated hands,
watermark, text, logo, low quality, jpeg artifacts, overexposed, flickering
```

### 6. 多片段风格一致性

为整个项目固定一段「风格锚短语」，所有 Prompt 末尾追加同一短语，并尽量复用相同随机种子。

## 高频踩坑点

| 问题 | 原因 | 修正 |
|------|------|------|
| 运动混乱/物理不可能 | 复杂运镜描述堆叠 | 单段只描述一种主运镜，避免矛盾运动 |
| 多片段风格漂移 | 每段风格词不同 | 固定风格锚短语 + 固定种子 |
| 抽象概念（如「孤独感」）不生效 | 模型对抽象理解不稳 | 转化为具体视觉元素（空荡房间、冷色调） |
| Prompt 超长被截断 | 各工具 250-400 字符上限 | 按语序优先级精简，删模型已知常识 |
| 跨工具效果骤降 | 工具间理解差异大 | 迁移后必须针对新工具单独调优 |

## 输出格式

```markdown
## 视频 Prompt
**[镜头类型]**
`<完整英文 Prompt>`

**负面提示词**：`<...>`

**风格锚短语**（本项目共用）：`<...>`
```

## 验收清单

- [ ] 每个 Prompt 含明确运镜 + 景别
- [ ] 7 要素语序正确
- [ ] 负面提示词具体可执行
- [ ] 多片段共用风格锚短语
- [ ] 标注了目标工具与字符上限
