# 有声书声音设计与工作流

> 旁白用稳定叙述音贯穿全书,角色音差异要大;长篇必须工程化批处理。ACX 标准是硬门槛。

## 角色-音色规划表(模板,填实际 voice_id)

| 角色 | 性别/年龄 | 音色描述 | voice_id |
|------|-----------|----------|----------|
| 旁白 | 中性成熟 | 稳定叙述(全书不变) | <> |
| 主角A | 男/青年 | 清亮 | <> |
| 主角B | 女/青年 | 温暖 | <> |
| 配角C | 男/中年 | 低沉 | <> |
| 反派D | 男/中老年 | 沙哑 | <> |

> 选音色判断:差异要大(性别/年龄/音质维度错开),否则听众分不清。

## 章节处理工作流(伪代码)

```
for chapter in chapters:
    text = clean(read(chapter))          # 清洗标注
    segments = split(text)               # 按句/段切
    audio_parts = []
    for seg in segments:
        if seg.is_dialogue:
            voice = role_map[seg.role]   # 对白走角色音
        else:
            voice = narrator_voice       # 旁白走叙述音
        part = tts(seg.text, voice)
        audio_parts.append(part + silence(300ms))  # 句间停顿
    chapter_audio = concat(audio_parts)
    chapter_audio = master(chapter_audio, target=-20LUFS, tp=-3dBTP)  # ACX 区间内
    chapter_audio = add_head_tail_silence(0.5-1s)  # ACX 头尾静音
    export(chapter_audio, mp3, 44.1kHz)  # ACX 格式
```

## ACX 技术标准与常见拒收原因

### 硬性标准

| 项目 | 要求 |
|------|------|
| 格式 | MP3 |
| 采样率 | 44.1kHz |
| 响度 | -18 ~ -23 LUFS |
| 峰值 | -3 dBTP |
| 头尾静音 | 0.5-1s |
| 文件 | 每章一个,按章命名 |

### 常见拒收原因(按频次)

1. 响度不在 -18~-23 LUFS 区间(最常见)
2. 峰值超 -3dBTP(削波)
3. 采样率非 44.1kHz
4. 文件非 MP3
5. 头尾静音不足或过长
6. 章节未分文件

## 长篇批处理建议

- 用队列逐章合成,失败可断点续跑。
- 保留每章中间分段,便于局部重做(某句念错只重做该段)。
- 全书旁白用同一 voice_id 和参数,保证一致性。
- 预处理阶段标注特殊读法(数字/外文/生僻字),避免批量返工。

## ACX 响度达标命令

```
ffmpeg -i chapter.wav -af loudnorm=I=-20:TP=-3:LRA=11 -c:a libmp3lame -ar 44100 -b:a 192k chapter.mp3
```