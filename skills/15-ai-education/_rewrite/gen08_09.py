# -*- coding: utf-8 -*-
import json, os, sys
sys.stdout.reconfigure(encoding="utf-8")
EDU = os.path.join("skills", "15-ai-education")
def write(rel, content):
    path = os.path.join(EDU, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(content)

# ===== skill-edu-08 knowledge-graph-construction =====
write("skill-edu-08/SKILL.md", """---
name: knowledge-graph-construction
description: 为学科/课程构建知识图谱与先修关系图。当用户要把教材转成结构化知识图谱、梳理某学科知识结构找学习路径、为自适应学习建知识点依赖关系、识别知识点先修关系、备考整理零散知识点，或提到知识图谱/概念图/知识结构/先修关系/思维导图/知识点梳理时使用。输出可计算节点+边结构。不用于个性化路径规划(用个性化学习路径，它消费本图谱)、单纯做思维导图美化。
license: MIT
metadata:
  domain: 15-ai-education
  category: knowledge-structure
  skill_id: "15-08"
  version: "2.0"
  author: kealin
---

# 知识图谱构建

目标是把零散教材内容转成可计算、可遍历、显式标注先修依赖的知识图谱，而不是画一张好看的思维导图。

## 核心约束

1. **节点必须是可独立评估的最小知识单元。** 粒度控制在 5-10 分钟可掌握，太粗无法精准诊断，太细图过于稀碎。
2. **先修关系要显式且可遍历。** 必须区分 prerequisite/parallel/is-part-of，关系类型不能混。先修关系有向、不能成环。
3. **每个节点带元数据。** 至少含 id、name、estimated_minutes、bloom_level、common_misconceptions，供下游(诊断/路径规划)消费。
4. **先修关系不能遗漏关键依赖。** 漏掉交叉知识点会导致路径规划跳过前置、后续塌方。
5. **图谱要可视化+可机读双输出。** Mermaid 给人看，JSON 给程序用。

## 执行步骤

### 1. 概念提取与术语识别

从教材/讲义/大纲提取核心概念，建立概念词典。要求：识别核心概念、区分概念与事实、去除重复同义、标注概念所属章节。

### 2. 节点定义(粒度控制)

每个概念拆为最小知识单元，控制粒度：能在 5-10 分钟掌握、可独立出一道题评估。为每个节点填元数据。

### 3. 关系建模

对每对节点判断关系：
- `prerequisite`(有向)：学 A 前必须掌握 B → 边 B→A
- `parallel`：A、B 无依赖可同修
- `is-part-of`：A 是 B 的子集(包含关系)

检查：先修图无环(有环说明拆分或关系有误)；无悬空依赖(指向不存在的节点)。

### 4. 元数据补全

每节点：id、name、estimated_minutes、bloom_level、common_misconceptions、prerequisite_ids。可选：difficulty、assessment_item_count。

### 5. 双格式输出

Mermaid 图(可视化) + JSON(nodes/edges)(机读)。验证图的连通性(无孤立子图除非确实独立)。

## 高频踩坑点

| 问题 | 原因 | 解决方案 |
|------|------|----------|
| 粒度太粗 | 一个节点塞多个技能 | 拆到5-10分钟可掌握、可独立评估 |
| 先修图成环 | 关系方向标反或拆分错 | 拓扑排序检测环，有环即修正 |
| 漏关键先修 | 忽略跨章节交叉点 | 逐节点问「学它必须先会什么」 |
| 节点缺元数据 | 只给name | 强制补bloom/minutes/misconceptions |
| 只有图无可读结构 | 只输出Mermaid | 同时输出JSON供程序消费 |

## 输出格式

```mermaid
graph LR
  B[分数基本概念] --> A[分数加法]
  B --> C[分数乘法]
```

```json
{
  "nodes": [
    {"id":"fraction_basic","name":"分数基本概念","estimated_minutes":15,"bloom_level":"理解","common_misconceptions":["分子分母颠倒意义"]}
  ],
  "edges": [
    {"from":"fraction_basic","to":"fraction_addition","type":"prerequisite"}
  ]
}
```

## 验收清单

- [ ] 节点粒度在 5-10 分钟、可独立评估
- [ ] 每节点元数据完整(id/name/minutes/bloom/misconceptions)
- [ ] 先修图无环、无悬空依赖
- [ ] 同时输出 Mermaid(可视化)+JSON(机读)
- [ ] 图连通，无意外孤立子图
""")

write("skill-edu-08/examples/fraction-knowledge-graph.json", json.dumps({
  "input": "为小学'分数'单元构建知识图谱",
  "nodes": [
    {"id": "frac_basic", "name": "分数基本概念", "estimated_minutes": 15, "bloom_level": "理解", "common_misconceptions": ["分母越大分数越大"]},
    {"id": "frac_equiv", "name": "等值分数", "estimated_minutes": 20, "bloom_level": "理解", "common_misconceptions": ["认为1/2和2/4不同"]},
    {"id": "frac_add", "name": "分数加法(同分母)", "estimated_minutes": 15, "bloom_level": "应用", "common_misconceptions": ["分子分母分别相加"]},
    {"id": "frac_add_diff", "name": "分数加法(异分母)", "estimated_minutes": 25, "bloom_level": "应用", "common_misconceptions": ["不会通分"]}
  ],
  "edges": [
    {"from": "frac_basic", "to": "frac_equiv", "type": "prerequisite"},
    {"from": "frac_basic", "to": "frac_add", "type": "prerequisite"},
    {"from": "frac_add", "to": "frac_add_diff", "type": "prerequisite"},
    {"from": "frac_equiv", "to": "frac_add_diff", "type": "prerequisite"}
  ],
  "mermaid": "graph LR\\n  frac_basic --> frac_equiv\\n  frac_basic --> frac_add\\n  frac_add --> frac_add_diff\\n  frac_equiv --> frac_add_diff",
  "notes": "节点粒度5-25分钟；先修无环；关键依赖(等值分数→异分母加法)已保留。"
}, ensure_ascii=False, indent=2))

# ===== skill-edu-09 classroom-interaction-design =====
write("skill-edu-09/SKILL.md", """---
name: classroom-interaction-design
description: 设计课堂互动活动提升参与度。当用户想在课堂加互动环节、在线课程设计互动活动、大班教学让每人参与、讨论课引导深度讨论、翻转课堂设计课前课中任务，或提到课堂互动/小组讨论/投票问答/互动教学/课堂活动/教学设计时使用。覆盖目标-互动匹配、活动设计、分组、时间控制。不用于游戏化激励系统设计(用游戏化设计)、在线产品交互UI(用教育产品设计)。
license: MIT
metadata:
  domain: 15-ai-education
  category: instructional-design
  skill_id: "15-09"
  version: "2.0"
  author: kealin
---

# 课堂互动设计

目标是让互动服务于学习目标(而非为互动而互动)，并让大班中每个学生都有参与机会。

## 核心约束

1. **互动必须服务学习目标。** 按 Bloom 层次选互动方式：记忆/理解用投票判断；分析/评价用讨论辩论；创造用项目协作。脱离目标的互动是噪音。
2. **大班要保证参与广度。** 大班不能只点几个人，用投票/结对讨论/随机抽查让所有人动起来。
3. **讨论要有结构引导。** 给讨论框架(论点-证据-反驳)，否则流于闲聊。
4. **时间严格控制。** 每个互动环节预设时长，超时及时收束，避免拖堂。
5. **翻转课堂任务要可验收。** 课前任务必须有课上检查机制，否则学生不做。

## 执行步骤

### 1. 目标-互动匹配

| 认知层次 | 推荐互动 | 参与形式 | 时间 |
|---------|---------|---------|------|
| 记忆/理解 | 投票判断、连线填空 | 全员快答 | 3-5分钟 |
| 应用 | 练习+结对互查 | 两两一组 | 8-10分钟 |
| 分析/评价 | 结构化讨论、辩论 | 小组4-6人 | 15-20分钟 |
| 创造 | 项目协作、方案设计 | 小组协作 | 20分钟+ |

### 2. 活动设计

每个活动输出：目标、分组方式、操作步骤、时间、检查机制(怎么知道学生真参与了)。讨论类附讨论框架模板。

### 3. 分组与参与保障

大班用「思考-结对-分享」(Think-Pair-Share)：先各自思考1分钟→结对讨论2分钟→随机抽分享。保证每人都有产出。讨论组 4-6 人最佳，超过8人会有人搭便车。

### 4. 翻转课堂任务设计

课前任务：明确+可验收(看视频后做3道题/提交1个问题)。课中：基于课前数据聚焦难点，不再重复讲授。检查机制：课上抽测/收集课前问题。

### 5. 投票与即时反馈设计

设计投票题：单选快答、选项基于常见误解(兼诊断)、结果即时呈现并解释为什么某选项错。

## 高频踩坑点

| 问题 | 原因 | 解决方案 |
|------|------|----------|
| 互动偏离目标 | 为互动而互动 | 先定Bloom层次再选互动方式 |
| 大班只有几人参与 | 只点名不全员 | 用Think-Pair-Share/投票/随机抽查 |
| 讨论流于闲聊 | 无结构框架 | 给论点-证据-反驳模板 |
| 翻转课堂没人做课前任务 | 无检查机制 | 课上抽测/收集问题强制验收 |
| 拖堂 | 无时间控制 | 每环节预设时长，超时收束 |

## 输出格式

```
## 互动方案
- 学习目标 + Bloom层次：<...>
- 互动方式：<...>
- 分组：<人数/方式>
- 操作步骤：<1.2.3.>
- 时间：<X分钟>
- 检查机制：<如何确认参与>

## 讨论框架(讨论类)
- 论点：<...>
- 证据：<...>
- 反驳：<...>
- 结论：<...>

## 翻转任务(翻转课堂)
- 课前：<任务 + 验收方式>
- 课中：<基于数据聚焦难点>
```

## 验收清单

- [ ] 互动方式与 Bloom 层次匹配
- [ ] 大班有全员参与机制(投票/结对/抽查)
- [ ] 讨论类附结构框架
- [ ] 每环节有时间预设
- [ ] 翻转课堂课前任务有课上检查机制
""")

write("skill-edu-09/examples/think-pair-share-activity.json", json.dumps({
  "input": "高中物理，45分钟大班(40人)，主题：牛顿第三定律，想加入互动",
  "objective": "理解作用力与反作用力大小相等方向相反(Bloom:理解/分析)",
  "activity": {
    "name": "Think-Pair-Share: 作用力反作用力",
    "bloom_level": "理解/分析",
    "grouping": "先独立思考，再结对(2人)，随机抽2组分享",
    "steps": [
      "独立思考(1分钟): 用拳头击桌，你的手和桌面各受什么力？大小关系？",
      "结对讨论(2分钟): 两人对答案，分歧点记下",
      "随机抽2组分享(3分钟): 教师追问'谁受力更大？为什么？'"
    ],
    "time_minutes": 6,
    "check_mechanism": "结对产出+随机抽查发言，保证40人都参与思考",
    "common_misconception_probe": "投票题: '打人和被打谁更疼？' 选项基于'主动方受力更小'的误解设计"
  },
  "notes": "互动匹配分析层次；Think-Pair-Share保证全员；投票题干扰项诊断误解。"
}, ensure_ascii=False, indent=2))

print("skill-edu-08, skill-edu-09 done")
