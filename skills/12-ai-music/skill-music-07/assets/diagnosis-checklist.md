# 音频诊断与响度参考

## 诊断清单(逐项听辨标注)

| 问题类型 | 听感特征 | 推荐处理 |
|----------|----------|----------|
| 恒定底噪 | 嗡嗡/嘶嘶持续 | RNNoise / 采样降噪 |
| 瞬态噪声 | 咔哒/爆音偶发 | De-click / 手动剪 |
| 削波(clipping) | 爆音失真 | De-clip / 降电平重录更佳 |
| 过多混响 | 空旷/拖尾 | De-reverb(AI) |
| 齿音过重 | 嘶嘶刺耳 | De-esser(5-9kHz) |
| 电平波动 | 忽大忽小 | 压缩 + 响度归一 |

## 响度标准总表

| 平台/场景 | 目标 LUFS | True Peak |
|-----------|-----------|-----------|
| Spotify | -14 | -1 dBTP |
| YouTube | -14 | -1 dBTP |
| Apple Music | -16 | -1 dBTP |
| Amazon Music | -14 | -2 dBTP |
| 播客(通用) | -16 | -1 dBTP |
| 有声书(ACX) | -18 ~ -23 | -3 dBTP |
| CD/无损发行 | -9 ~ -8 | -0.3 dBTP |

## FFmpeg loudnorm 两遍法(最准)
```
# 第一遍:测量
ffmpeg -i input.wav -af loudnorm=I=-14:TP=-1:LRA=11:print_format=json -f null - 2> measure.txt
# 第二遍:用测量值应用(填入 measured 值)
ffmpeg -i input.wav -af loudnorm=I=-14:TP=-1:measured_I=<...>:measured_TP=<...>:... -o output.wav
```
