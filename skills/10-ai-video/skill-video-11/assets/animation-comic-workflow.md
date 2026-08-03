# 动画与漫画生成工作流

> 复制使用。动画重一致性+运动质量，漫画重分格叙事+跨格一致。

## 工具选型对照

| 工具 | 类型 | 强项 | 显存 |
|------|------|------|------|
| AnimateDiff | 开源 | 动画灵活、可控 | 10GB+ |
| Stable Video Diffusion | 开源 | 图生视频、风格迁移 | 10GB+ |
| Sora/Veo | 商业 | 电影级、长时长 | 云端 |
| Midjourney/SDXL | 商业/开源 | 单格漫画质量高 | 8GB+ |

## AnimateDiff 工作流

```
基础模型(SDXL/SD1.5)
+ 运动模块(mm_sd_v15_v2 / mm_sdxl_v10)
+ IP-Adapter/LoRA(角色一致)
+ 固定种子
-> ComfyUI 串联 -> txt2vid/img2vid
```

### 运动模块对照

| 模块 | 基础模型 | 帧数 |
|------|---------|------|
| mm_sd_v15_v2 | SD1.5 | 16 |
| mm_sdxl_v10 | SDXL | 16/24 |

## 漫画分格叙事模板

### 连载漫画（6-12 格/话）

```
格1 全景：建立场景/人物
格2 中景：引入冲突
格3 特写：情绪/反应
格4 对话：冲突升级
格5 高潮：关键转折
格6 反应+留白：收束/悬念
```

### 单格梗图（1-4 格）

```
格1 建立预期
格2 反转/笑点
```

## 跨格角色一致配置

```
角色 LoRA：触发词 + weight 0.85
风格锚短语：anime style, Studio Ghibli, cel shaded, vibrant
固定种子：所有格复用
```

## 风格锚短语参考（动画/漫画）

- 日系动漫：anime style, Studio Ghibli, cel shaded, vibrant
- 美式卡通：cartoon style, bold outlines, flat colors
- 暗黑奇幻：dark fantasy, dramatic lighting, detailed
- 水彩漫画：watercolor, soft lines, pastel

## 运动质量调优

| 问题 | 调整 |
|------|------|
| 卡顿 | 增帧数（16→24） |
| 抖动/闪烁 | 降运动幅度，换时序一致方案 |
| 显存不足 | 降分辨率或帧数 |

## 制作 checklist

- [ ] 工具匹配类型与显存
- [ ] 角色一致性方案落地（LoRA/IP-Adapter）
- [ ] 风格锚短语固定
- [ ] 漫画分格有叙事节奏
- [ ] 运动模块与基础模型匹配
- [ ] 无闪烁/抖动