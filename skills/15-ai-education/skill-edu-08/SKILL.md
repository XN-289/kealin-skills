---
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



## 关系判定决策树

```
节点 A 与 B：
  学 A 是否必须先会 B？
    是 → prerequisite(B→A)
    否 → A 是否是 B 的一部分？
           是 → is-part-of
           否 → 二者可同修？是 → parallel；否 → 无边
```

## 粒度控制规则

- 太粗(一个节点含多技能)：无法精准诊断，应拆
- 太细(每步都成节点)：图过于稀碎，应按「可独立出一题评估」合并
- 标尺：5-10 分钟可掌握 + 可单独出 1 题评估

## 图谱质量自检

- [ ] 拓扑排序无环
- [ ] 每条边端点都存在(无悬空)
- [ ] 无孤立子图(除非确属独立单元)
- [ ] 关键交叉知识点未遗漏(如几何中的「相似」与「全等」关系)
- [ ] 每节点带 estimated_minutes 与 bloom_level

## 完整构建案例

为小学「分数」单元建图。

节点(节选)：
- frac_basic 分数基本概念 (15min, 理解) — 常见误解：分母越大分数越大
- frac_equiv 等值分数 (20min, 理解) — 常见误解：认为 1/2 与 2/4 不同
- frac_add 同分母加法 (15min, 应用) — 常见误解：分子分母分别相加
- frac_add_diff 异分母加法 (25min, 应用) — 常见误解：不会通分

边(节选)：
- frac_basic → frac_equiv (prerequisite)
- frac_basic → frac_add (prerequisite)
- frac_add → frac_add_diff (prerequisite)
- frac_equiv → frac_add_diff (prerequisite) ← 关键交叉依赖，不可遗漏

自检：拓扑排序无环；所有边端点存在；异分母加法同时依赖「同分母加法」与「等值分数(通分基础)」，交叉点已保留。Mermaid 可视化 + JSON 机读双输出。

## 参考工具

- Khan Academy 知识图谱：大规模依赖关系参考
- Mermaid / Graphviz：可视化
- Neo4j：大规模图谱存储与查询(工程化场景)

## 验收清单

- [ ] 节点粒度在 5-10 分钟、可独立评估
- [ ] 每节点元数据完整(id/name/minutes/bloom/misconceptions)
- [ ] 先修图无环、无悬空依赖
- [ ] 同时输出 Mermaid(可视化)+JSON(机读)
- [ ] 图连通，无意外孤立子图
