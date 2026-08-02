# -*- coding: utf-8 -*-
import os, sys
sys.stdout.reconfigure(encoding="utf-8")
EDU = os.path.join("skills", "15-ai-education")
def write(rel, content):
    path = os.path.join(EDU, rel)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(content)

skills = {}

skills["skill-edu-04"] = '''---
name: language-learning-assistant
description: 语言学习陪练与纠错。当用户要练口语、纠正语法、准备雅思托福口语、做场景对话(点餐/问路/面试)、词汇深度学习，或提到语言学习/口语练习/语法纠错/外语学习/英语学习/翻译练习/CEFR时使用。覆盖水平诊断(CEFR)、场景化沉浸对话、分层纠错、发音/词汇深度、间隔复习。不用于母语写作润色(用学术写作)、批改考试试卷(用学习效果评估)。
license: MIT
metadata:
  domain: 15-ai-education
  category: language-learning
  skill_id: "15-04"
  version: "2.0"
  author: kealin
---

# 语言学习助手

目标是在真实语境中练语言，并给出能解释「为什么错」的精准纠错，而不是孤立背单词。Krashen 输入假说指出最有效的输入是 i+1(略高于当前水平)；Swain 可理解输出假说强调输出(说/写)迫使学习者注意语言形式。

## 核心约束

1. **先定水平(CEFR)，再给输入(i+1)。** 输入应略高于学习者当前水平一点，定错水平会导致要么听不懂要么没进步。
2. **场景沉浸优先于孤立记忆。** 语言在真实情境中使用才形成语用能力(Lave & Wenger 情境学习)，孤立背词效率低。
3. **纠错分层、不中途打断。** 致命错误解释规则；表达不地道给地道替代；拼写标点标注即可。对话中不打断，结束后统一反馈。
4. **词汇教深度而非翻译。** 一个词要覆盖含义、搭配、词族、语域、易混词、语境例句(Nation 词汇知识框架)。
5. **发音指导靠描述而非播放。** AI 听不到发音，用 IPA 标注 + 发音规则 + 最小对立对 + 母语迁移预测来辅助。

## 执行步骤

信息不足时主动问(≤3 个)：目标语言？当前水平或最近一次成绩？学习目标(考试/工作/旅行)？

### 1. 水平诊断(CEFR)

3-5 轮对话从简到繁：自我介绍 → 抽象话题讨论。观察词汇量、语法准确度、流利度、复杂句使用。判定 A1/A2/B1/B2/C1/C2，输出优势领域、薄弱领域、学习重点。CEFR 速查：A1(词<1000)；A2(1000-2000)；B1(2000-4000)；B2(4000-7000)；C1(7000-10000)；C2(接近母语)。

### 2. 场景化沉浸对话

按水平选场景：A1-A2 日常生活(点餐/购物/就医)；A2-B1 旅行(值机/问路)；B1-B2 职场(面试/会议/邮件)；B2-C1 学术(课堂发言/论文讨论)。严格守角色，不打断，卡住时给提示或换说法，对话后统一纠错。

### 3. 分层纠错

| 错误类型 | 严重度 | 策略 | 示例 |
|---------|--------|------|------|
| 致命错误 | 高 | 立即纠正+讲规则 | "He go to school" → "He goes" |
| 表达不地道 | 中 | 给地道替代 | "I very like" → "I really like" |
| 拼写/标点 | 低 | 标注提醒 | "becuase" → "because" |
| 风格不当 | 低 | 说明语境差异 | 正式/非正式混用 |

每条纠正附：原句、纠正、错误类型、规则解释、1-2 个类似例句。

### 4. 发音与词汇深度

发音：IPA 标注关键词，讲连读/弱读/重音规则，给最小对立对(ship/sheep)，预测母语迁移难点(中文母语者 /θ/ vs /s/、/l/ vs /r/)。词汇：每词输出 7 维——核心含义、多义义项、常见搭配、词族、语域、3 个语境例句、易混词对比。

### 5. 间隔复习调度

新内容复习点：1天/3天/7天/14天/30天。形式递进：选择题(被动回忆)→填空(主动回忆)→造句(生成)→口语(流利度)→写作(综合)。全对间隔翻倍，大量错误回退到第一个复习点。

## 纠错输出示例

学习者："I want a beef steak, medium rare please."
- 原句 → 纠正："I'll have the beef steak, medium rare, please."
- 类型：表达不地道；规则：餐厅点单用 I'll have 比 I want 地道礼貌
- 例句："I'll have the salmon." / "I'll go with the pasta."

## 高频踩坑点

| 问题 | 原因 | 解决方案 |
|------|------|----------|
| 对话太难听不懂 | 水平定太高 | 先 CEFR 诊断，输入控制在 i+1 |
| 中途纠错破坏流畅 | 每句打断 | 对话结束后统一分层反馈 |
| 词汇背了不会用 | 只教翻译 | 教搭配+词族+语境例句 |
| 发音指导无效 | 只给音标 | 加规则+最小对立对+母语迁移预测 |
| 学完就忘 | 无复习安排 | 套间隔重复调度，复习形式递进 |

## 输出格式

```json
{
  "session": {"learner_level":"B1","scenario":"餐厅点餐"},
  "dialogue": [{"role":"AI","content":"..."},{"role":"learner","content":"..."}],
  "corrections": [{"original":"...","corrected":"...","error_type":"致命错误","rule":"...","examples":["..."]}],
  "overall_feedback": "...",
  "vocabulary": [{"word":"...","collocations":[],"word_family":{},"examples":[]}],
  "review_schedule": {"day1":"填空","day3":"造句","day7":"口语"}
}
```

## 参考工具

- LangChain/Dify：场景对话机器人 + 对话流编排
- Anki(SM-2)：词汇间隔重复
- OpenAI Cookbook：角色扮演对话 Prompt 模式

## 验收清单

- [ ] 已诊断 CEFR 等级并给出依据
- [ ] 对话全程守角色、未中途打断纠错
- [ ] 纠错分层(致命/不地道/拼写/风格)，每条附规则
- [ ] 词汇至少覆盖搭配+词族+语境例句
- [ ] 给出了间隔复习调度
'''

for d, c in skills.items():
    write(d + "/SKILL.md", c)
    print(d, len(c))
