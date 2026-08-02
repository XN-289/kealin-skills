# 混音与母带参考

## 分轨工具对比

| 工具 | 模型 | 轨道数 | 质量 | 备注 |
|------|------|--------|------|------|
| Demucs v4 | htdemucs | 4(vocal/drums/bass/other) | 最佳 | 开源,推荐 |
| Demucs ft | htdemucs_ft | 4 | 更精细,慢 | 最终版用 |
| Spleeter | 2/5-stem | 2或5 | 中等,快 | 老牌,已落后 |

## Demucs 常用命令
```
# 四轨分离
python -m demucs -n htdemucs input.mp3 -o output/
# 二分(只要人声/伴奏)
python -m demucs --two-stems vocals input.mp3
# 更精细(慢)
python -m demucs -n htdemucs_ft input.mp3
```

## EQ 频率避让速查
- Kick 主能量 60-100Hz,Snare 体 200Hz,hi-hat 8kHz+
- Bass 与 Kick:Kick 让出基频,Bass 填和声;sidechain 压缩是常用解法
- 人声:切 80Hz 以下轰鸣,3-5kHz 提亮增存在感

## 响度测量工具
- 命令行:`ffmpeg -i input.wav -af loudnorm=print_format=summary -f null -`
- GUI:任何 DAW 的响度表 / Youlean Loudness Meter
