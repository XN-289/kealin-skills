# SKILL.md

---

## 全局唯一编号

`01-06`

## 技能中文名称

Python数据处理脚本

## 英文标识

python-data-06

## 触发关键词

Python、数据处理、脚本、清洗、Pandas、数据转换

> 规则：3-8个关键词，覆盖核心使用场景，用于快速唤醒该技能

## 适用场景

面向需要使用Python进行数据清洗、转换、聚合、导出等操作的用户，提供标准化的数据处理脚本模板和最佳实践。

### 典型用户画像
- 数据分析师：需要对原始数据进行清洗和转换
- AI工程师：需要为模型训练准备数据
- 运营人员：需要批量处理Excel/CSV报表

### 不适用场景
- 构建训练数据集：建议使用`skill-dataset-build-07`
- 模型微调数据准备：建议使用`skill-model-finetune-08`
- 经济数据处理：建议使用`skill-data-derive-05`

## 核心执行逻辑

### 第一步：数据读取与探查
使用Pandas读取CSV/Excel/JSON等格式数据，执行info()、describe()、shape等探查操作，了解数据结构和质量。

### 第二步：数据清洗
处理缺失值（填充/删除）、重复值（去重）、异常值（过滤/修正）、数据类型转换。

### 第三步：数据转换与聚合
字段映射、分组聚合（groupby）、透视表（pivot）、合并（merge/concat）。

### 第四步：数据导出
将处理结果导出为CSV/Excel/JSON/数据库等格式，添加数据校验逻辑。

### 流程图
```
数据读取 → 数据探查 → 数据清洗 → 数据转换 → 数据聚合 → 数据导出
  (Pandas)   (info/describe)  (缺失/重复/异常)  (map/apply)  (groupby)  (to_csv/excel)
```

## 领域行业最佳实践

> 本板块内容基于GitHub开源仓库调研，参考了pandas-dev/pandas、great-expectations等项目的最佳实践。

### 行业标准流程
1. 数据探查：先执行df.info()和df.describe()了解数据概况
2. 清洗顺序：先去重 → 处理缺失值 → 处理异常值 → 类型转换
3. 使用链式操作（Method Chaining）提升代码可读性
4. 导出前执行数据断言校验

### 产出规范
- 脚本必须包含：输入路径、输出路径、处理逻辑、日志输出
- 关键步骤需添加注释说明
- 提供数据质量校验逻辑

### GitHub参考仓库
| 仓库 | 星数 | 参考内容 |
|------|------|----------|
| `pandas-dev/pandas` | 44.8k⭐ | Pandas官方仓库，数据处理核心框架的API参考和最佳实践 |
| `akshare/akshare` | 11.8k⭐ | AKShare金融数据接口库，涵盖A股、期货、宏观经济数据获取 |

### 高频踩坑点
| 问题 | 原因 | 解决方案 |
|------|------|----------|
| 内存溢出 | 一次性加载大文件 | 使用chunksize分块读取 |
| 编码错误 | 文件编码非UTF-8 | 指定encoding参数（如gbk, latin1） |
| 数据类型错误 | 读取时自动推断错误 | 指定dtype参数 |

### 社区通用方案
- **方案A**：Pandas（适用中小数据量，<1GB）
- **方案B**：Polars（适用大数据量，高性能需求）
- **方案C**：Dask（适用分布式大数据处理）

### 开源参考说明
本技能核心流程参考了pandas-dev/pandas的数据处理最佳实践，结合great-expectations的数据质量校验方案进行了优化。

## 标准输出格式

```python
# -*- coding: utf-8 -*-
"""
{{脚本功能描述}}
输入：{{输入文件路径和格式}}
输出：{{输出文件路径和格式}}
"""

import pandas as pd

# 1. 数据读取
df = pd.read_csv("{{input_path}}")

# 2. 数据探查
print(f"数据形状: {df.shape}")
print(df.info())
print(df.describe())

# 3. 数据清洗
df = df.drop_duplicates()
df = df.dropna(subset=["{{关键字段}}"])

# 4. 数据转换
df["{{新字段}}"] = df["{{原字段}}"].apply(lambda x: {{转换逻辑}})

# 5. 数据导出
df.to_csv("{{output_path}}", index=False, encoding="utf-8")
print(f"处理完成，共{len(df)}条记录")
```

## 输入输出示例

### 用户输入
```
我有一个sales.csv文件，需要清洗数据后按月份汇总销售额，导出为Excel。
```

### AI标准回复
```python
# -*- coding: utf-8 -*-
"""
销售数据清洗与月度汇总
输入：sales.csv（含date, product, amount列）
输出：sales_monthly.xlsx
"""

import pandas as pd

# 1. 数据读取
df = pd.read_csv("sales.csv", encoding="utf-8")

# 2. 数据探查
print(f"数据形状: {df.shape}")
print(df.info())

# 3. 数据清洗
df = df.drop_duplicates()
df = df.dropna(subset=["date", "amount"])
df["date"] = pd.to_datetime(df["date"])
df["amount"] = pd.to_numeric(df["amount"], errors="coerce")
df = df[df["amount"] > 0]  # 过滤异常值

# 4. 数据转换
df["month"] = df["date"].dt.to_period("M")

# 5. 按月汇总
monthly = df.groupby("month").agg(
    total_amount=("amount", "sum"),
    order_count=("amount", "count"),
    avg_amount=("amount", "mean")
).reset_index()

# 6. 数据导出
monthly.to_excel("sales_monthly.xlsx", index=False, sheet_name="月度汇总")
print(f"处理完成，共{len(monthly)}个月份数据")
```

## 约束与限制

### 禁止行为
- 禁止在脚本中硬编码绝对路径（使用相对路径或配置文件）
- 禁止删除原始数据文件
- 禁止在无备份情况下覆盖输出文件

### 边界条件
- 单文件处理建议不超过1GB（超过使用分块读取）
- 内存使用建议不超过系统可用内存的70%

### 容错机制

#### 输入缺失处理
```
当检测到输入文件路径未指定时：
→ 回复："请补充输入文件路径，例如：'数据文件在 ./data/sales.csv'"
```

#### 需求模糊处理
```
当需求表述模糊时：
→ 提供选项："您需要的数据处理操作是？
1. 数据清洗（去重、缺失值、异常值）
2. 数据转换（类型转换、字段映射）
3. 数据聚合（分组统计、透视表）"
```

#### 参数错误处理
```
当文件格式不支持时：
→ 回复："暂不支持{{格式}}格式，请转换为CSV/Excel/JSON后重试"
```
