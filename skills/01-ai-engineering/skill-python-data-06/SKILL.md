---
name: python-data-scripting
description: 用 Python（Pandas）编写数据处理与清洗脚本：探查、清洗、转换、聚合、导出。当用户要做数据清洗、数据转换、Excel/CSV 处理、Pandas 脚本、ETL 预处理，或提到数据处理 / 数据清洗 / Pandas / 数据转换 / merge / groupby 时使用。覆盖缺失值、类型转换、聚合合并、断言校验、可复现导出。不用于大数据分布式处理（Spark）或实时流处理。
license: MIT
metadata:
  domain: 01-ai-engineering
  skill_id: "01-06"
  version: "2.0"
  author: kealin
---

# Python 数据处理脚本

目标是用可复现的 Python 脚本完成数据清洗与转换，而不是在 Excel 里手动操作（不可复现、易错、无法审计）。

## 核心约束

1. **脚本可复现。** 所有处理写成代码，禁止「手动改一下」；随机操作设 seed，保证每次运行结果一致。
2. **保留原始数据，处理产出新文件。** 永远不覆盖原始数据，处理链路写中间产物，出问题可从断点重跑而非从头来。
3. **先看数据再动手。** 处理前先 `df.info()` / `df.describe()` / 看前后几行，理解数据全貌再决策——大部分错误来自没看数据就写逻辑。
4. **类型与缺失值优先处理。** 大部分 bug 来自类型不一致（字符串日期、object 列）和 NaN 未处理，先解决这两项再做聚合。
5. **关键操作有断言。** 聚合前后行数、金额非负、无意外 NaN，用 assert 校验，防沉默出错。

## 执行步骤

### 1. 探查数据
读入后先输出并记录：shape、dtypes、缺失值统计（每列 NaN 数）、唯一值（低基数列）、前 5 后 5 行。重点找异常：负数金额、未来日期、重复键、单位混乱。

### 2. 清洗
- 列名标准化（小写下划线，去空格），统一命名。
- 类型转换：`pd.to_datetime(col, format=..., errors='coerce')`、数值列、分类列；转换失败的变成 NaT/NaN 要记录数量。
- 缺失值策略：删除 / 填充（均值/中位数/前后值）/ 标记，按业务含义选，不要无脑 fillna(0)。
- 去重：明确按哪个键去重，`df.duplicated(subset=[...]).sum()` 看数量再决定。

### 3. 转换与聚合
- 派生字段（年龄、金额分级、是否周末）显式写计算逻辑。
- groupby 聚合时注意 `dropna` 默认行为会丢 NaN 分组；merge 前先检查关联键唯一性。
- pivot/melt 注意结果索引是否符合预期。

### 4. 验证与导出
- 断言检查：行数在合理范围、关键列无意外 NaN、金额非负、关联后行数变化符合预期。
- 导出 parquet（推荐，保留类型）或 csv；文件名带版本与时间戳。
- 打印处理摘要（输入行数 → 输出行数 → 关键统计）。

## 高频踩坑点

| 问题 | 原因 | 解决方案 |
|------|------|----------|
| merge 后行数暴增/骤减 | 关联键不唯一或 how 方向错 | merge 前 `drop_duplicates`，检查键唯一性，明确 how |
| 聚合后 NaN 污染 | 忽略 skipna 默认行为 | 显式指定，或先处理缺失值再聚合 |
| 日期比较出错 | 列是字符串而非 datetime | `pd.to_datetime` 转换并指定 format |
| SettingWithCopyWarning | 链式赋值 `df[df.x>0]['y']=1` | 用 `.loc[...]` 或先 `.copy()` |
| fillna(0) 掩盖真实缺失 | 缺失值被当成 0 参与计算 | 按业务判断，或先标记 `is_missing` 列再填充 |
| 类型转换静默丢数据 | errors 默认 raise 改 coerce 后变 NaT | 转换后统计 NaT 数量并核对 |

## 输出格式

交付一个结构化脚本（见 `assets/data-pipeline-template.py`）：探查 → 清洗 → 转换 → 验证 → 导出，每步有 print 日志，关键处有 assert。

```python
# 结构骨架
df = load(path)
profile(df)                      # 探查并打印
df = clean(df)                   # 列名/类型/缺失/去重
df = transform(df)               # 派生/聚合/关联
assert len(df) > 0 and df['amount'].min() >= 0
export(df, f'out_{version}_{ts}.parquet')
```

## 验收清单

- [ ] 原始数据未被覆盖，有中间产物
- [ ] 脚本设了 seed，可端到端复现
- [ ] 缺失值与类型已显式处理并记录数量
- [ ] 关键操作有 assert 校验
- [ ] 导出文件名带版本与时间戳