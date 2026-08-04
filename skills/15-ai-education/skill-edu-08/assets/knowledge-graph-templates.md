# 知识图谱构建模板

> 复制对应模板。节点 5-10 分钟可掌握、可独立评估；先修图无环、无悬空依赖。

## 节点元数据 JSON 模板

```json
{
  "id": "frac_basic",
  "name": "分数基本概念",
  "estimated_minutes": 15,
  "bloom_level": "理解",
  "common_misconceptions": ["分母越大分数越大"],
  "prerequisite_ids": ["frac_intro"],
  "difficulty": 0.4,
  "assessment_item_count": 5
}
```

## 关系类型决策树

```
学 A 必须先掌握 B？
  是 → prerequisite(B→A，有向)
  否 → A 是 B 的一部分？
        是 → is-part-of
        否 → 可同修无依赖？是→parallel；否→无边
```

## 完整图谱 JSON 结构

```json
{
  "nodes": [
    {"id":"frac_basic","name":"分数基本概念","estimated_minutes":15,"bloom_level":"理解","common_misconceptions":["分母越大分数越大"]},
    {"id":"frac_add","name":"同分母加法","estimated_minutes":15,"bloom_level":"应用","common_misconceptions":["分子分母分别相加"]}
  ],
  "edges": [
    {"from":"frac_basic","to":"frac_add","type":"prerequisite"},
    {"from":"frac_basic","to":"frac_equiv","type":"prerequisite"},
    {"from":"frac_add","to":"frac_add_diff","type":"prerequisite"},
    {"from":"frac_equiv","to":"frac_add_diff","type":"prerequisite"}
  ]
}
```

注：异分母加法同时依赖「同分母加法」与「等值分数(通分)」，此交叉依赖不可遗漏。

## Mermaid 可视化模板

```mermaid
graph LR
  B[分数基本概念] --> A[同分母加法]
  B --> E[等值分数]
  A --> D[异分母加法]
  E --> D
```

## 粒度判定信号

| 信号 | 判断 | 处理 |
|------|------|------|
| 含多个独立可考子技能 | 太粗 | 拆分 |
| 无法单独出 1 题评估 | 太细 | 合并 |
| >10 分钟 | 太粗 | 拆 |
| <3 分钟 | 太细 | 合并 |

## 图谱质量校验清单

- [ ] 拓扑排序无环
- [ ] 每条边端点存在(无悬空)
- [ ] 无意外孤立子图
- [ ] 交叉知识点未遗漏
- [ ] 每节点元数据完整(id/name/minutes/bloom/misconceptions/prerequisite)
- [ ] Bloom 标注准确(概念题对应记忆/理解，操作题对应应用)
- [ ] 同时输出 Mermaid + JSON