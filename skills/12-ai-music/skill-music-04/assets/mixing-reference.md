# 混音与母带参考

> 电平按轨道角色定(人声主角最突出),响度按发布平台定(多平台按 -14 LUFS)。命令可直接复制。

## 分轨工具对比

| 工具 | 模型 | 轨道数 | 质量 | 备注 |
|------|------|--------|------|------|
| Demucs v4 | htdemucs | 4(vocal/drums/bass/other) | 最佳 | 开源,常规推荐 |
| Demucs ft | htdemucs_ft | 4 | 更精细,慢 2-3x | 最终成品用 |
| Spleeter | 2/5-stem | 2或5 | 中等,快 | 老牌,已落后 |

## Demucs 常用命令

```
# 四轨分离(常规)
python -m demucs -n htdemucs input.mp3 -o output/
# 二分(只要人声/伴奏,翻唱/换声常用)
python -m demucs --two-stems vocals input.mp3
# 更精细(慢,最终版用)
python -m demucs -n htdemucs_ft input.mp3
```

## EQ 频率避让速查

| 元素 | 关键频段 | 处理 |
|------|----------|------|
| Kick | 60-100Hz(基频) | Bass 让出此区 |
| Snare | 200Hz(体) | 人声避开此处堆叠 |
| Hi-hat | 8kHz+ | 高频点缀 |
| Bass | 与 Kick 重叠 | sidechain 压缩让 Kick 穿透 |
| 人声 | 80Hz 以下轰鸣/3-5kHz 存在感 | 切 80Hz 下,3-5kHz 提亮 |

## 混音电平参考表

| 轨道 | 建议电平 | 角色 |
|------|----------|------|
| 人声 | -6 ~ -3 dB | 主角,最突出 |
| 鼓 Kick/Snare | -8 ~ -5 dB | 节奏骨架 |
| 贝斯 | -10 ~ -7 dB | 低频填充,不抢 kick |
| 和声/其他 | -15 ~ -10 dB | 补充,不抢 |

## 母带响度标准总表

| 平台 | 目标 LUFS | True Peak |
|------|-----------|-----------|
| Spotify / YouTube | -14 | -1 dBTP |
| Apple Music | -16 | -1 dBTP |
| Amazon Music | -14 | -2 dBTP |
| CD/无损发行 | -9 ~ -8 | -0.3 dBTP |

> 多平台发布按 -14 LUFS 最通用;宁低勿超(超标被平台强压发闷)。

## 响度测量与达标

```
# 测量当前响度
ffmpeg -i input.wav -af loudnorm=print_format=summary -f null -
# 两遍法(最准):第一遍测,第二遍用 measured 值应用
ffmpeg -i input.wav -af loudnorm=I=-14:TP=-1:print_format=json -f null - 2> measure.txt
ffmpeg -i input.wav -af loudnorm=I=-14:TP=-1:measured_I=<填>:measured_TP=<填> output.wav
```
- GUI:任何 DAW 的响度表 / Youlean Loudness Meter