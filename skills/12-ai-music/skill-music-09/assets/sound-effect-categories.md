# 音效分类与生成参考

> 按特征选类(循环→环境,动作→Foley,<0.5s→UI,强起单发→冲击);分类决定后处理策略。

## 音效类型详解

### 环境音(Ambience)
- 特征:持续、循环、低动态
- 生成:Stable Audio(精确时长)/ ElevenLabs SFX
- 后处理:无缝循环(交叉淡入淡出,首尾对齐),采样率匹配项目
- 关键:循环接缝是最大坑,务必淡入淡出对齐

### Foley(拟音)
- 特征:与动作同步、中高频、单次或连续
- 生成:ElevenLabs SFX(文本描述动作)/ AudioLDM2
- 后处理:对齐画面/动作时间点
- 关键:真实感优先,prompt 含材质+动作+环境

### UI/交互音
- 特征:短促(0.1-0.5s)、辨识度高、不刺耳
- 生成:合成器手调 > AI(ElevenLabs 可作素材)
- 后处理:裁到 0.2-0.5s,加 10-20ms 快速淡入淡出
- 关键:频率避开语音频段,响度统一

### 冲击/动作
- 特征:强起、宽频、瞬态
- 生成:ElevenLabs SFX / 素材库
- 后处理:留动态,不过度压缩
- 关键:瞬态保留,体现"冲击力"

## Prompt 写法(以 ElevenLabs SFX 为例)

- 具体:> "heavy wooden door creaking open slowly in a stone castle"
- 含要素:材质(wooden)+ 动作(creaking open)+ 环境(stone castle)+ 速度(slowly)
- 避免:> "door sound"(太泛)
- 分层:> 复杂场景拆成多个简单 prompt 分别生成

## Prompt 要素模板

```
<材质> <对象> <动作> <速度/力度> in <环境>
例:glass bottle rolling slowly on wooden floor in empty room
例:distant thunder rumbling in open valley at night
```

## 游戏音频规格速查

| 项目 | 规格 |
|------|------|
| 采样率 | 48kHz(游戏标准)/ 44.1kHz(也可) |
| 格式 | WAV(工程)/ OGG/ADPCM(运行时压缩) |
| 命名 | sfx_<类别>_<名称>_<变体>.wav |
| 变体 | 同音效 3-5 个,中间件随机 Pitch ±5% / 音量 ±2dB |
| 循环 | 环境音必做无缝(交叉淡入淡出) |

## FFmpeg 无缝循环与裁剪

```
# 环境音无缝循环(首尾交叉淡入淡出)
ffmpeg -i input.wav -af "afade=t=out:st=<dur-0.5>:d=0.5" loop.wav
# UI 音裁剪到 0.3s + 快速淡出
ffmpeg -i input.wav -t 0.3 -af "afade=t=out:st=0.25:d=0.05" ui.wav
```