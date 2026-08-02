# -*- coding: utf-8 -*-
import json, os, sys
sys.stdout.reconfigure(encoding="utf-8")
EDU = os.path.join("skills", "15-ai-education")

def write(rel, content):
    path = os.path.join(EDU, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(content)
    return path

# ===== skill-edu-01 personalized-learning-path =====
write("skill-edu-01/SKILL.md", """---
name: personalized-learning-path
description: 为学习者设计个性化学习路径。当用户要做学习规划、制定学习计划、诊断能力水平、识别薄弱点、自适应学习、考前复习路径规划，或提到学习路径/个性化学习/自适应学习/能力诊断/知识图谱/最近发展区时使用。覆盖诊断性评估、知识图谱建模、学习风格识别、自适应路径生成四步流程。不用于单题讲解(用 Socratic 辅导)、试卷生成(用题目生成)、学习数据分析(用学习效果评估)。
license: MIT
metadata:
  domain: 15-ai-education
  category: personalized-learning
  skill_id: "15-01"
  version: "2.0"
  author: kealin
---

# 个性化学习路径设计

目标是为学习者生成一条匹配其当前水平、能补齐先修缺口、维持学习动机的路径，而不是一套通用的课表。

## 核心约束

1. **先诊断，后规划。** 不做诊断就出路径几乎必然脱节——要么太难劝退，要么太简单无效。
2. **路径是知识图谱上的最优遍历，不是课表罗列。** 必须显式处理先修依赖(prerequisite)，跳过未掌握的先修点会让后续全部塌方。
3. **匹配最近发展区(ZPD)。** 下一步难度落在「踮脚够得到」的区域，而非学生已会的，也非完全够不着的。
4. **难度调整要保护动机。** 跳过已掌握内容用积极语言(「你已掌握，可以挑战下一关」)，绝不用「降低要求」的措辞。
5. **年龄适配。** 内容与方式必须符合学习者认知发展阶段，不向低龄学习者推送超出其抽象推理能力的内容。

## 执行步骤

信息不足时主动问(≤3 个)：学科与目标？学习者年级/年龄？是否有近期错题或测评结果？可用学习时间？

### 1. 诊断性评估

按 Bloom 认知分层(记忆/理解/应用)设计分层题目，定位每个知识点的掌握程度。难度梯度按正确率划分：易(0.7)→中(0.5)→难(0.3)。

掌握判定：3 题全对 → 精通(可跳过)；对 2 题 → 基础(需巩固)；对 1 题或全错 → 薄弱(需从头学)。

### 2. 知识图谱与先修关系建模

将学科拆为最小知识单元(每个 5-10 分钟可掌握)，标注三类关系：
- `prerequisite`：学 A 前必须先掌握 B
- `parallel`：A、B 可同时学
- `is-part-of`：A 是 B 的子集

输出 JSON：`nodes`(含 id、name、estimated_minutes) + `edges`(含 from、to、type)。

### 3. 学习风格与偏好识别

参考 Felder-Silverman 四维度(感知/输入/处理/理解)，用行为数据(视频 vs 文本时长占比、互动 vs 讨论参与度)推断偏好，据此调整呈现：视觉型优先图表/思维导图，言语型优先文字讲解，活跃型优先互动练习，沉思型优先阅读反思。

> 注意：「学习风格」假说有争议，但多模态呈现(双重编码)有效，据此调整呈现而非据此贴标签。

### 4. 自适应路径生成

按「阻塞性优先」排序：被越多后续节点依赖的未掌握先修点优先级越高。遍历未掌握节点 → 计算被依赖数 → 优先处理阻塞度高且先修已满足的节点 → 先修未满足则递归补齐。

## 高频踩坑点

| 问题 | 原因 | 解决方案 |
|------|------|----------|
| 路径脱节、劝退 | 未做诊断就出计划 | 强制先诊断，至少明确 ZPD 边界 |
| 学到后面全听不懂 | 跳过了未掌握的先修点 | 显式建 prerequisite 图，补齐后才推进 |
| 学生感到被「降级」 | 用负面语言呈现跳过 | 用积极框架(「已掌握，解锁下一关」) |
| 算法偏见致低质内容 | 训练数据偏斜 | 人工抽检公平性，跨群体对比资源质量 |
| 间隔不合理、记不住 | 复习集中或缺失 | 套用 SM-2 间隔重复调度 |

## 输出格式

```
## 学习者画像
- 学科/目标：<...>
- 当前水平(ZPD)：<诊断结论 + 依据>
- 学习风格：<四维度推断>

## 知识图谱
<节点列表 + 先修关系，Mermaid 或 JSON>

## 学习路径(分阶段)
阶段 1：<主题>(预计 X 分钟)
  - 目标：<掌握什么>
  - 资源/活动：<...>
  - 自测门槛：<正确率 ≥ 80% 才进入下一阶段>
阶段 2：...

## 复习调度
<新内容的间隔重复时间点>
```

## 验收清单

- [ ] 已做诊断性评估并给出 ZPD 定位依据
- [ ] 知识图谱显式标注先修关系，无悬空依赖
- [ ] 路径阶段都带可验证的自测门槛
- [ ] 难度与语言框架保护了学习动机
- [ ] 内容符合学习者年龄与认知水平
""")

write("skill-edu-01/examples/python-data-analysis-path.json", json.dumps({
  "input": "我想学Python数据分析，零基础，每天能学1小时，目标是2个月内能做销售数据分析报告。",
  "diagnosis": {"zpd": "编程零基础，数学高中水平，逻辑思维良好", "knowledge_gaps": ["无编程概念", "无数据处理经验"]},
  "knowledge_graph": {
    "nodes": [
      {"id": "py_basics", "name": "Python基础(变量/循环/函数)", "estimated_minutes": 600},
      {"id": "data_struct", "name": "列表/字典/元组", "estimated_minutes": 240},
      {"id": "numpy", "name": "NumPy数组操作", "estimated_minutes": 300},
      {"id": "pandas", "name": "Pandas数据清洗", "estimated_minutes": 300},
      {"id": "viz", "name": "Matplotlib可视化", "estimated_minutes": 300}
    ],
    "edges": [
      {"from": "py_basics", "to": "data_struct", "type": "prerequisite"},
      {"from": "data_struct", "to": "numpy", "type": "prerequisite"},
      {"from": "numpy", "to": "pandas", "type": "prerequisite"},
      {"from": "pandas", "to": "viz", "type": "parallel"}
    ]
  },
  "learning_path": [
    {"stage": 1, "topic": "Python基础", "minutes": 600, "gate": "能独立写一个计算器小程序"},
    {"stage": 2, "topic": "数据处理基础(NumPy/Pandas)", "minutes": 600, "gate": "能清洗一份含缺失值的CSV"},
    {"stage": 3, "topic": "可视化+实战项目", "minutes": 600, "gate": "产出一份销售数据分析报告"}
  ],
  "notes": "自测门槛正确率需≥80%才进入下一阶段；间隔重复调度见考试备考技能。"
}, ensure_ascii=False, indent=2))

write("skill-edu-01/assets/diagnostic-assessment-template.md", """# 诊断性评估模板

> 复制本模板，替换 `<...>` 占位符。

## 测试设计

```
为 <学科> 设计诊断性测试，覆盖知识点：<列表>
每个知识点出 3 题，分别对应 Bloom 的【记忆】【理解】【应用】
难度梯度：易(0.7正确率) → 中(0.5) → 难(0.3)
输出 JSON：题目/选项/正确答案/对应知识点/认知层次
```

## 掌握判定

| 结果 | 判定 | 处置 |
|------|------|------|
| 3 题全对 | 精通 | 可跳过 |
| 对 2 题 | 基础 | 巩固练习 |
| 对 1 题或全错 | 薄弱 | 从头学 |

## 知识图谱 JSON 结构

```json
{
  "nodes": [{"id": "kp1", "name": "分数基本概念", "estimated_minutes": 15}],
  "edges": [{"from": "kp1", "to": "kp2", "type": "prerequisite"}]
}
```
""")

print("skill-edu-01 done")
