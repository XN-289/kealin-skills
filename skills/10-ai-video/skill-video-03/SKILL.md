---
name: image-to-video-workflow
description: 把静态图片（产品图/插画/照片/设计稿）转换为动态视频，精确控制首帧保真度、运动幅度与构图。当用户要做图片转视频、首帧控制、img2vid、让静态图动起来、产品图动态化、照片复活、或提到「图片转视频 / 首帧控制 / img2vid / 图片动画 / 静态图动态化」时使用。给出图片预处理、首帧策略、运镜注入方法。不用于纯文生视频、角色 LoRA 训练。
license: MIT
metadata:
  domain: 10-ai-video
  category: image-to-video
  skill_id: "10-03"
  version: "2.0"
  author: kealin
---

# 图生视频工作流

目标是让静态图「动起来」的同时最大程度保留原图内容与构图，而不是生成一张全新无关的视频。核心难点是「首帧保真 vs 运动自由度」的权衡——保真越高，运动越受限；运动越大，保真越易崩。这个权衡必须一开始就定，不能边生成边纠结。

## 核心约束

1. **先定保真度优先级。** 产品展示/照片动画要高保真（image_weight≥0.8）；艺术风格化可牺牲保真换创意。保真优先级直接决定后续参数区间。
2. **输入图必须预处理到目标分辨率与宽高比。** 直接丢任意尺寸图会导致拉伸/裁切/黑边，是图生视频最常见失败原因。
3. **运镜要轻。** 图生视频的大敌是过度运动导致主体变形，优先用 subtle/缓慢运镜（slow zoom / gentle pan / parallax）。剧烈 tracking 或旋转几乎必崩。
4. **不同工具的首帧控制参数名不同，必须按工具配置。** Kling 用 image_weight，Runway 用 motion_amount，不能混用——参数名混用是第二大常见错误。
5. **不要试图在一段里既保持原图又大幅改变风格。** 二者冲突，分开做（先生成保真版，再单独做风格迁移）。

## 执行步骤

### 1. 输入图预处理（必做）

```python
# 关键：调整到目标分辨率 + 标准宽高比
target = {"横屏": (1280,720), "竖屏": (720,1280), "方": (1080,1080)}
# 方法三选一（按保真要求）：
#   resize  拉伸到目标（快，但变形——仅适合抽象/背景图）
#   pad     保持比例黑边填充（最安全，保真首选）
#   crop    中心裁剪（损失边缘，主体居中时可用）
# 增强：锐度×1.2、对比度×1.1（弥补生成过程软化）
```

预处理质量直接决定生成上限。原图模糊/低分辨率，再好的参数也救不回来。

### 2. 选首帧控制策略

| 策略 | image_weight | 适用 |
|------|-------------|------|
| preserve_original（最大保真） | 0.8-0.9 | 产品展示、照片动画 |
| style_transfer（保构图换风格） | 0.5 | 艺术风格转换 |
| partial_reference（仅参考部分） | 0.3 | 创意动画、风格化 |

判断逻辑：要让人一眼认出原图 → preserve_original；要保留构图但换画风 → style_transfer；只用原图当灵感 → partial_reference。

### 3. 各工具首帧参数（按工具配置，勿混用）

| 工具 | 关键参数 | 推荐起始值 |
|------|---------|-----------|
| Kling | image_weight 0-1, motion_strength, creativity | weight 0.7, motion medium |
| Runway | image_weight, motion_amount, style_fidelity | weight 0.8, motion moderate |
| Sora | reference_strength, consistency_mode | strong / character |
| Pika | image_influence, animation_style | 0.6 / subtle |

### 4. 注入轻运镜（避免变形）

图生视频的运镜要克制，推荐：slow zoom in / subtle pan / gentle parallax。避免剧烈 tracking 或旋转。运镜描述加 subtle/gentle/slow 修饰词降低幅度。

### 5. 批量与后处理

批量图用 ComfyUI 工作流串联（LoadImage → img2vid 节点 → VAE Encode/Decode → 保存），统一参数+固定种子保证一致性。批量前先用 1 张图验证参数，确认无变形再批量。

## 高频踩坑点

| 问题 | 原因 | 解决方案 |
|------|------|----------|
| 原图主体变形 | 运动幅度过大/creativity 过高 | 降 motion_strength、升 image_weight，运镜用 subtle |
| 画面拉伸或黑边 | 未预处理到目标宽高比 | 先 pad/resize 到标准尺寸 |
| 风格与保真打架 | 同段既保真又改风格 | 分两步：先保真版，再单独风格迁移 |
| 跨工具参数失效 | 参数名不同 | 按工具表配置，别混用 |
| 批量结果不一致 | 参数/种子漂移 | 固定种子与所有参数 |
| 主体边缘抖动 | image_weight 过低 + 运动过高 | 保真场景 weight 锁 0.8+，运镜降级 |

## 输出格式

```markdown
## 图生视频方案
**输入图**：<路径与尺寸>
**保真策略**：preserve_original / style_transfer / partial_reference
**参数**（按工具）：<image_weight / motion / creativity>
**运镜**：<subtle zoom / gentle pan ...>
**预处理**：<resize/pad/crop 到 WxH，锐度/对比度>
**预期**：<保真度与运动幅度说明>
```

## 验收清单

- [ ] 已确认保真优先级
- [ ] 输入图已预处理到目标分辨率/宽高比
- [ ] 参数按目标工具正确配置（未混用）
- [ ] 运镜克制（避免主体变形）
- [ ] 批量场景固定了种子与参数
- [ ] 风格与保真未同段冲突