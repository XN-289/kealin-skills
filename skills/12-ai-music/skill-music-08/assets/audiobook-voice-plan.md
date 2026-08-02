# 有声书声音设计与工作流

## 角色-音色规划表(模板)

| 角色 | 性别/年龄 | 音色描述 | voice_id |
|------|-----------|----------|----------|
| 旁白 | 中性成熟 | 稳定叙述 | <> |
| 主角A | 男/青年 | 清亮 | <> |
| 主角B | 女/青年 | 温暖 | <> |
| 配角C | 男/中年 | 低沉 | <> |

## 章节处理工作流(伪代码)
```
for chapter in chapters:
    text = clean(read(chapter))
    segments = split(text)            # 按句/段切
    audio_parts = []
    for seg in segments:
        if seg.is_dialogue:
            voice = role_map[seg.role]
        else:
            voice = narrator_voice
        part = tts(seg.text, voice)
        audio_parts.append(part + silence(300ms))
    chapter_audio = concat(audio_parts)
    chapter_audio = master(chapter_audio, target=-20LUFS, tp=-3dBTP)
    chapter_audio = add_head_tail_silence(0.5-1s)
    export(chapter_audio, mp3, 44.1kHz)
```

## ACX 常见拒收原因
1. 响度不在 -18~-23 LUFS 区间(最常见)
2. 峰值超 -3dBTP(削波)
3. 采样率非 44.1kHz
4. 文件非 MP3
5. 头尾静音不足或过长
6. 章节未分文件

## 长篇批处理建议
- 用队列逐章合成,失败可断点续跑。
- 保留每章中间分段,便于局部重做(如某句念错只重做该段)。
- 全书旁白用同一 voice_id 和参数,保证一致性。
