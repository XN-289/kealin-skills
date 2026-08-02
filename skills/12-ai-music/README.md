# AI 音乐与音频

> 本领域共 **15** 个技能，每个技能是一个自包含的包（SKILL.md + examples/）。

## 领域目标

提供「AI 音乐与音频」相关的一组原子能力，供 AI agent 按需自动加载。每个技能聚焦单一垂直任务，技能间可组合串联。

## 技能清单

| 编号 | 技能 (name) | 目录 | 何时使用 |
|------|-------------|------|----------|
| 12-01 | `ai-music-tool-selection` | `skill-music-01` | 为具体场景选型 AI 音乐生成工具（Suno / Udio / Stable Audio / MusicGen / AIVA）。当用户要对比 AI 音乐平台、选… |
| 12-02 | `ai-music-prompt-engineering` | `skill-music-02` | 为 Suno / Udio / MusicGen 等 AI 音乐平台编写精确的生成 Prompt。当用户要写音乐提示词、音乐生成 prompt、风格标签、控制音… |
| 12-03 | `ai-lyric-writing` | `skill-music-03` | 创作与优化 AI 生成歌曲的歌词(用于 Suno / Udio 等平台)。当用户要 AI 写歌词、押韵、设计歌词结构(Verse/Chorus/Bridge/A… |
| 12-04 | `ai-music-remix-stem` | `skill-music-04` | 对已生成的 AI 音乐做风格迁移、分轨(stem separation)、混音与母带处理。当用户要把一首歌改编成不同风格(acoustic/lo-fi/club… |
| 12-05 | `ai-voice-synthesis` | `skill-music-05` | 用 AI 进行文本转语音(TTS)配音与语音合成。当用户要 AI 配音、语音合成、TTS、做旁白/有声内容、多角色配音、声音克隆、多语种语音、或需要选 TTS … |
| 12-06 | `ai-podcast-production` | `skill-music-06` | 用 AI 全流程制作播客(脚本→多角色配音→片头片尾→编辑→RSS 分发)。当用户要做 AI 播客、AI 主持、生成播客节目、多角色对话式播客、播客片头片尾、R… |
| 12-07 | `ai-audio-post-production` | `skill-music-07` | 对音频做后期编辑与修复(降噪、EQ、压缩、母带、响度标准化、修复破损录音)。当用户要降噪、去底噪、修复 clipping、做 EQ 均衡、动态压缩、母带处理、响… |
| 12-08 | `ai-audiobook-production` | `skill-music-08` | 用 AI 把文本制作成有声书(多角色配音、章节分割、ACX/Audible 标准导出)。当用户要做 AI 有声书、文本转有声朗读、多角色配音小说、制作 Audi… |
| 12-09 | `ai-sound-design` | `skill-music-09` | 用 AI 生成与设计音效(环境音、Foley、游戏/影视音效、UI 音效)。当用户要生成音效、做环境音/氛围音、Foley 拟音合成、游戏音效、影视音效、UI … |
| 12-10 | `ai-music-copyright` | `skill-music-10` | 处理 AI 生成音乐的版权、商用授权与商业化分发。当用户问 AI 音乐能不能商用、免版税、版权归属、商用授权、音乐分发到流媒体(DistroKid/腾讯音乐人)… |
| 12-11 | `ai-voice-conversion` | `skill-music-11` | 用 AI 做声线转换与翻唱(RVC / GPT-SoVITS / So-VITS-SVC),把一首歌的人声换成目标声线。当用户要做 AI 翻唱、声线转换、RVC… |
| 12-12 | `ai-music-video-sync` | `skill-music-12` | 让音乐与视频/视觉联动(音画同步、节拍驱动可视化、MV 生成)。当用户要做音乐可视化、音画同步、节拍同步动画、MV 生成、频谱可视化、beat-sync 视觉效… |
| 12-13 | `ai-audio-analytics` | `skill-music-13` | 分析音频数据(特征提取、音乐信息检索 MIR、情感/风格分类、音乐推荐、内容监测)。当用户要做音频特征提取、BPM/调性检测、音乐推荐系统、音频情感分析、音乐风… |
| 12-14 | `ai-realtime-voice-interaction` | `skill-music-14` | 构建实时、对话式的语音 AI 系统(语音客服、语音助手、实时语音对话)。当用户要做实时语音 AI、语音对话系统、OpenAI Realtime API、语音客服… |
| 12-15 | `ai-music-education` | `skill-music-15` | 用 AI 辅助音乐教育(音准检测、节奏训练、乐理教学、练耳、自适应学习路径)。当用户要做音乐学习辅助、乐器教学反馈、音准/节奏评估、乐理自动出题、练耳训练、AI… |

## 组合使用

- 技能按需独立加载，agent 根据任务自动选择。
- 同领域内多个技能可串联（如先调研→再设计→再评估）。
- 跨领域组合见顶层 `catalog.md`。

---

*符合 [kealin-skills v2 包规范](../../docs/SKILL-PACKAGE-SPEC.md)*