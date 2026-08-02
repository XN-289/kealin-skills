# -*- coding: utf-8 -*-
import json, os, sys
sys.stdout.reconfigure(encoding="utf-8")
EDU = os.path.join("skills", "15-ai-education")
def write(rel, content):
    path = os.path.join(EDU, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(content)

# ===== skill-edu-04 language-learning-assistant =====
write("skill-edu-04/SKILL.md", """---
name: language-learning-assistant
description: 语言学习陪练与纠错。当用户要练口语、纠正语法、准备雅思托福口语、做场景对话(点餐/问路/面试)、词汇深度学习，或提到语言学习/口语练习/语法纠错/外语学习/英语学习/翻译练习/CEFR 时使用。覆盖水平诊断(CEFR)、场景化沉浸对话、分层纠错、发音/词汇深度、间隔复习。不用于母语写作润色(用学术写作)、批改考试试卷(用学习效果评估)。
license: MIT
metadata:
  domain: 15-ai-education
  category: language-learning
  skill_id: "15-04"
  version: "2.0"
  author: kealin
---

# 语言学习助手

目标是在真实语境中练语言，并给出能解释「为什么错」的精准纠错，而不是孤立背单词。

## 核心约束

1. **先定水平(CEFR)，再给输入(i+1)。** 输入应略高于学习者当前水平一点，定错水平会导致要么听不懂要么没进步。
2. **场景沉浸优先于孤立记忆。** 语言在真实情境中使用才形成语用能力，孤立背词效率低。
3. **纠错分层、不中途打断。** 致命错误解释规则；表达不地道给地道替代；拼写标点标注即可。对话中不打断，结束后统一反馈。
4. **词汇教深度而非翻译。** 一个词要覆盖含义、搭配、词族、语域、易混词、语境例句。
5. **发音指导靠描述而非播放。** AI 听不到发音，用 IPA 标注 + 发音规则 + 最小对立对 + 母语迁移预测来辅助。

## 执行步骤

信息不足时主动问(≤3 个)：目标语言？当前水平或最近一次成绩？学习目标(考试/工作/旅行)？

### 1. 水平诊断(CEFR)

3-5 轮对话从简到繁：自我介绍 → 抽象话题讨论。观察词汇量、语法准确度、流利度、复杂句使用。判定 A1/A2/B1/B2/C1/C2，输出优势领域、薄弱领域、学习重点。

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

发音：IPA 标注关键词，讲连读/弱读/重音规则，给最小对立对(ship/sheep)，预测母语迁移难点(/θ/ vs /s/)。

词汇：每词输出 7 维——核心含义、多义义项、常见搭配、词族、语域、3 个语境例句、易混词对比。

### 5. 间隔复习调度

新内容复习点：1天/3天/7天/14天/30天。形式递进：选择题(被动回忆)→填空(主动回忆)→造句(生成)→口语(流利度)→写作(综合)。全对间隔翻倍，大量错误回退到第一个复习点。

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

## 验收清单

- [ ] 已诊断 CEFR 等级并给出依据
- [ ] 对话全程守角色、未中途打断纠错
- [ ] 纠错分层(致命/不地道/拼写/风格)，每条附规则
- [ ] 词汇至少覆盖搭配+词族+语境例句
- [ ] 给出了间隔复习调度
""")

write("skill-edu-04/examples/restaurant-ordering-session.json", json.dumps({
  "input": "我英语大概B1水平，想练餐厅点餐场景",
  "session": {"learner_level": "B1", "scenario": "餐厅点餐"},
  "dialogue": [
    {"role": "AI", "content": "Good evening! Welcome to La Maison. Do you have a reservation?"},
    {"role": "learner", "content": "Yes, I want a table for two."},
    {"role": "AI", "content": "Right this way. Would you like to see the menu?"},
    {"role": "learner", "content": "I want a beef steak, medium rare please."}
  ],
  "corrections": [
    {"original": "I want a table for two.", "corrected": "I'd like a table for two, please.", "error_type": "表达不地道", "rule": "点餐/请求用 I'd like 比 I want 更礼貌", "examples": ["I'd like to order now.", "Could I have the menu?"]},
    {"original": "I want a beef steak, medium rare please.", "corrected": "I'll have the beef steak, medium rare, please.", "error_type": "表达不地道", "rule": "餐厅点单用 I'll have 比 I want 地道", "examples": ["I'll have the salmon.", "I'll go with the pasta."]}
  ],
  "vocabulary": [
    {"word": "medium rare", "meaning": "三分熟(牛排)", "collocations": ["medium rare steak","cooked medium rare"], "examples": ["I'd like my steak medium rare.", "Is medium rare okay for you?"]}
  ],
  "review_schedule": {"day1": "填空: I'd ___ a table for two.", "day3": "造句: 用 I'll have 点一道菜", "day7": "口语: 完整点餐对话"},
  "notes": "全程未打断纠错；表达不地道项均附规则与地道替代；复习形式递进。"
}, ensure_ascii=False, indent=2))

# ===== skill-edu-05 coding-education-assistant =====
write("skill-edu-05/SKILL.md", """---
name: coding-education-assistant
description: 编程教学辅助，引导式讲解代码与调试。当用户看不懂代码逻辑、要逐行解释、程序报错要引导调试(非直接修)、学新概念(递归/面向对象)要类比可视化、推荐编程练习项目、评估代码作业质量，或提到编程教学/代码解释/调试教学/Python教学/编程入门/代码辅导时使用。不用于直接写业务代码、刷题给答案、生产部署。
license: MIT
metadata:
  domain: 15-ai-education
  category: coding-education
  skill_id: "15-05"
  version: "2.0"
  author: kealin
---

# 编程教学辅助

目标是让学生理解代码「为什么这样写」并学会自己定位 bug，而不是替学生写代码、给答案。

## 核心约束

1. **调试引导，不直接修复。** 引导学生读错误信息、定位问题、自己提出修法；直接给修好的代码会剥夺学习机会。
2. **逐行解释要带概念标注。** 不只说「这行做什么」，还要标涉及什么编程概念(变量/循环/作用域)，并指出该类代码常见错误。
3. **抽象概念用类比+可视化。** 递归、指针、面向对象这类概念必须配生活类比和执行流程追踪，纯文字定义学生记不住。
4. **按水平分层教学。** 初学者讲清基础概念与常见错误；中级讲设计模式与性能；高级讲架构权衡。
5. **代码质量评估给可执行建议。** 不空谈「写得好」，给具体的可读性/复杂度/边界处理/命名维度评分与改进点。

## 执行步骤

### 1. 代码逐行解释

对提交代码做教学式逐行解释：逐行注释 + 概念标注 + 执行流程描述(尤其循环/条件分支)+ 变量值追踪 + 生活类比 + 常见错误提醒。

### 2. 引导式调试

学生报错时按四步引导：
- 读错误信息：错误类型和含义是什么？
- 定位：错误指向哪一行/哪段？
- 推理：这行代码做了什么？预期 vs 实际？
- 验证：让学生自己提出修法并解释为什么有效

学生提不出修法时给 2 个候选方案让其选并解释区别。

### 3. 抽象概念讲解

对递归/面向对象/闭包/异步等概念：给定义 → 生活类比(如递归=俄罗斯套娃)→ 最小可运行示例 → 变量/调用栈追踪 → 常见误区。

### 4. 练习项目推荐

按水平推荐：初学者(变量/循环)→ 命令行计算器/猜数字；中级(函数/数据结构)→ 待办列表/简易爬虫；高级(面向对象/设计)→ 小型框架/数据可视化仪表板。每个项目标注：练习的知识点、预估时长、扩展挑战。

### 5. 代码作业评估

按四维度评分：可读性(命名/注释/结构)、正确性(边界/异常处理)、复杂度(时间/空间)、设计(职责划分/可扩展)。每维度给 1-5 分 + 具体改进点。

## 高频踩坑点

| 问题 | 原因 | 解决方案 |
|------|------|----------|
| 直接改好代码学生没学到 | 替学生修复 | 改为引导式调试，让学生自己提修法 |
| 讲完概念学生还是不懂 | 纯文字定义 | 加生活类比+执行流程追踪+最小示例 |
| 解释太浅或太深 | 未按水平分层 | 先问/判断水平再选讲解深度 |
| 评估空泛 | 只说「写得好」 | 用四维度评分+具体改进点 |
| 变量追踪缺失 | 只讲逻辑不讲运行时 | 列关键变量在每步的值变化 |

## 输出格式

```
## 逐行解释
```<语言>
# 第1行：<做什么> | 概念：<变量定义> | 常见错误：<...>
# 第2行：...
```

## 调试引导
1. 错误含义：<...>
2. 定位：<行号/代码段>
3. 推理：<预期 vs 实际>
4. 你的修法？(候选A/B 区别说明)

## 概念讲解
- 定义：<...>
- 类比：<生活类比>
- 最小示例 + 调用追踪：<...>

## 作业评估
| 维度 | 分数 | 改进点 |
```

## 验收清单

- [ ] 逐行解释带概念标注与常见错误提醒
- [ ] 调试全程引导学生自定位、未直接给修复
- [ ] 抽象概念配类比+执行追踪+最小示例
- [ ] 项目推荐按水平分层并标注知识点/时长
- [ ] 作业评估四维度均给分数+具体改进点
""")

write("skill-edu-05/examples/indexerror-debug-session.json", json.dumps({
  "input": "学生Python报错 IndexError，代码: numbers=[1,2,3]\\nfor i in range(4):\\n    print(numbers[i])",
  "student_level": "初学者(刚学循环与列表)",
  "guided_debug": [
    {"step": "读错误", "prompt": "IndexError: list index out of range 是什么意思？", "expected": "访问了不存在的索引"},
    {"step": "定位", "prompt": "numbers 有几个元素？range(4) 产生哪些数？", "expected": "3个元素；range(4)=0,1,2,3"},
    {"step": "推理", "prompt": "numbers[3] 会怎样？为什么？", "expected": "索引从0开始，numbers[3]不存在"},
    {"step": "学生提修法", "prompt": "你来提出修法，并说为什么有效", "expected": "range(3) 或 len(numbers)；后者列表变长也不用改"}
  ],
  "concept_teaching": {
    "concept": "索引从0开始 + 序列长度",
    "analogy": "索引像楼层按钮：3层楼的按钮是1/2/3，但列表索引从0开始，3个元素的索引是0/1/2，没有3",
    "common_mistake": "把 range(N) 理解成'和列表一一对应'，实际 range(4) 有4个数但列表只有3个元素"
  },
  "notes": "全程未直接给修复代码；学生自定位并自提修法；概念配类比与常见错误。"
}, ensure_ascii=False, indent=2))

print("skill-edu-04, skill-edu-05 done")
