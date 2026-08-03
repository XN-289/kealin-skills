# 图生视频预处理与参数对照表

> 复制使用。图生视频质量上限由输入图预处理决定，预处理没做好，参数再调也白搭。

## 输入图预处理决策

### 1. 选预处理方法（按保真要求）

| 方法 | 命令示例 | 适用 | 风险 |
|------|---------|------|------|
| resize | resize to 1280x720 | 抽象/纯背景图 | 主体变形 |
| pad | 保持比例 + 黑边填充 | 保真首选（产品/照片） | 有黑边需后期裁 |
| crop | 中心裁剪 | 主体居中时可用 | 损失边缘 |

### 2. 增强参数（弥补生成软化）

```
锐度 ×1.2
对比度 ×1.1
饱和度 ×1.05
```

### 3. 标准宽高比速查

| 画幅 | 分辨率 | 平台 |
|------|--------|------|
| 横屏 16:9 | 1280×720 / 1920×1080 | YouTube/B站 |
| 竖屏 9:16 | 720×1280 / 1080×1920 | 抖音/小红书 |
| 方形 1:1 | 1080×1080 | Instagram/封面 |

## 首帧控制策略对照

| 策略 | image_weight | 适用 | 运镜建议 |
|------|-------------|------|---------|
| preserve_original | 0.8-0.9 | 产品展示、照片动画 | subtle zoom / fixed |
| style_transfer | 0.5 | 艺术风格转换 | gentle pan |
| partial_reference | 0.3 | 创意动画、风格化 | 可适度 parallax |

## 各工具首帧参数对照（勿混用）

| 工具 | 保真参数 | 运动参数 | 推荐起始值 |
|------|---------|---------|-----------|
| Kling | image_weight | motion_strength, creativity | 0.7 / medium |
| Runway | image_weight | motion_amount | 0.8 / moderate |
| Sora | reference_strength | consistency_mode | strong / character |
| Pika | image_influence | animation_style | 0.6 / subtle |

## 安全运镜清单（图生视频专用）

- ✅ slow zoom in（最稳）
- ✅ subtle pan left/right
- ✅ gentle parallax
- ✅ static / locked-off（强调细节）
- ❌ 剧烈 tracking
- ❌ 快速旋转
- ❌ 手持晃动

## 批量工作流骨架（ComfyUI）

```
LoadImage(批量) -> 预处理节点 -> img2vid 节点 -> VAE Encode -> KSampler(固定种子) -> VAE Decode -> 保存
```
批量前先用 1 张图验证参数，确认无变形再批量。

## 预处理 checklist

- [ ] 宽高比与目标平台匹配
- [ ] 主体未被裁切（crop 时）
- [ ] 已做锐度/对比度增强
- [ ] 分辨率达标（≥目标输出）
- [ ] 文件命名规范（便于批量追踪）