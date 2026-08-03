# 视频 Prompt 词汇库

> 复制对应词组组装 Prompt。关键词序：主体+动作 → 环境 → 镜头 → 光照 → 风格 → 质量。

## 组装模板

```
[主体+动作], in [环境设定], Camera: [镜头语言], Lighting: [光照], [视觉风格], [质量修饰]
```

### 完整示例

> A young woman walking through a rain-soaked Tokyo alley at night, Camera: slow dolly in tracking from behind, Lighting: neon-lit, wet reflections, cinematic, 4K, shallow depth of field.

## 运镜 camera movements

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
| 升降 crane | crane shot rising above the scene | 宏大揭示 |
| 静态固定 static | static shot, locked-off camera | 强调细节 |

## 景别 shot types

- extreme wide shot（建立镜头）
- wide shot（全身）
- medium shot（腰部以上）
- close-up（面部）
- extreme close-up（眼部/细节）
- over-the-shoulder（过肩）
- POV（第一人称视角）

## 光照与氛围关键词

| 氛围 | 关键词 |
|------|--------|
| 黄金时刻 | golden hour lighting, warm tones, long shadows |
| 蓝调时刻 | blue hour, twilight, soft diffused light |
| 霓虹赛博 | neon lighting, cyberpunk, colorful reflections |
| 黑色电影 | film noir, high contrast, dramatic shadows |
| 科幻 | cool blue tones, volumetric fog |
| 浪漫 | soft warm pastels, lens flare |
| 阴郁 | overcast, muted colors, soft shadows |
| 戏剧 | rim lighting, chiaroscuro, hard shadows |

## 风格修饰词库（按风格族选一组复用）

- 写实：photorealistic, 8K, highly detailed, professional photography, DSLR
- 电影：cinematic, anamorphic, film grain, color graded, shot on Arri Alexa
- 动漫：anime style, Studio Ghibli, cel shaded, vibrant
- 纪录片：documentary style, natural lighting, 4K, professional cinematography
- 水彩/艺术：watercolor style, soft brush strokes, pastel tones

## 质量修饰

photorealistic, 8K, ultra detailed, high resolution, sharp focus, professional, masterpiece, high quality

## 负面提示词模板（通用）

```
blurry, distorted, deformed, extra limbs, extra fingers, mutated hands,
watermark, text, logo, low quality, jpeg artifacts, overexposed, flickering,
bad anatomy, wrong proportions, cropped
```

## 风格锚短语示例

- 电影写实：`cinematic, anamorphic, film grain, color graded, shot on Arri Alexa, 4K`
- 日系动漫：`anime style, Studio Ghibli, cel shaded, vibrant, soft lighting`
- 商业产品：`clean studio lighting, white background, product photography, 8K, sharp focus`

## 组装 checklist

- [ ] 主体与动作明确（单段一种主运镜）
- [ ] 7 要素语序正确
- [ ] 含明确景别
- [ ] 风格锚短语与项目一致
- [ ] 负面词具体可执行
- [ ] 长度在目标工具字符上限内