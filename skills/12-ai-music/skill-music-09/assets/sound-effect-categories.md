# 音效分类与生成参考

## 音效类型详解

### 环境音(Ambience)
- 特征:持续、循环、低动态
- 生成:Stable Audio(精确时长)/ ElevenLabs SFX
- 关键:无缝循环,采样率匹配项目

### Foley(拟音)
- 特征:与动作同步、中高频、单次或连续
- 生成:ElevenLabs SFX(文本描述动作)/ AudioLDM2
- 关键:对齐时间点,真实感优先

### UI/交互音
- 特征:短促(0.1-0.5s)、辨识度高、不刺耳
- 生成:合成器手调 > AI(ElevenLabs 可作素材)
- 关键:频率避开语音频段,响度统一

### 冲击/动作
- 特征:强起、宽频、瞬态
- 生成:ElevenLabs SFX / 素材库
- 关键:留动态,不过度压缩

## Prompt 写法(以 ElevenLabs SFX 为例)
- 具体:> "heavy wooden door creaking open slowly in a stone castle"
- 含材质、动作、环境、速度
- 避免:> "door sound"(太泛)
- 分层:> 复杂场景拆成多个简单 prompt 分别生成

## 游戏音频规格速查
- 采样率:48kHz(游戏标准)/ 44.1kHz(也可)
- 格式:WAV(工程)/ OGG/ADPCM(运行时压缩)
- 命名:sfx_<类别>_<名称>_<变体>.wav
- 变体:同音效 3-5 个,中间件随机 Pitch ±5% / 音量 ±2dB
