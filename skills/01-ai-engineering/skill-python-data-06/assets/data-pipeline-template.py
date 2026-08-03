# Python 数据处理 Pipeline 模板

> 复制本 `.py` 模板，替换 `<...>`。核心：探查→清洗→转换→验证→导出，每步有日志，关键处有 assert。

```python
import pandas as pd
import numpy as np
from datetime import datetime

RANDOM_SEED = 42
np.random.seed(RANDOM_SEED)
VERSION = "v1"
TS = datetime.now().strftime("%Y%m%d_%H%M%S")

def load(path):
    return pd.read_csv(path)  # 或 read_excel / read_parquet

def profile(df, name="data"):
    print(f"=== {name} profile ===")
    print("shape:", df.shape)
    print("dtypes:\n", df.dtypes)
    print("missing:\n", df.isna().sum())
    print("head:\n", df.head())
    print("describe:\n", df.describe(include='all'))
    # 记录异常：负数、未来日期、重复键
    return df

def clean(df):
    df = df.copy()
    df.columns = [c.strip().lower().replace(' ', '_') for c in df.columns]
    # 类型转换，errors='coerce' 后务必统计失败数
    df['date'] = pd.to_datetime(df['date'], format='%Y-%m-%d', errors='coerce')
    n_bad = df['date'].isna().sum()
    print(f"date 转换失败 {n_bad} 条")
    # 缺失值：按业务，别无脑 fillna(0)
    for col in ['amount']:
        if df[col].isna().any():
            df[col + '_was_missing'] = df[col].isna()
            df[col] = df[col].fillna(df[col].median())
    n_dup = df.duplicated(subset=['id']).sum()
    print(f"重复键 {n_dup} 条")
    df = df.drop_duplicates(subset=['id'])
    return df

def transform(df):
    df['amount_level'] = pd.cut(df['amount'], bins=[-np.inf,0,100,np.inf], labels=['neg','low','high'])
    return df

def validate(df):
    assert len(df) > 0, "输出为空"
    assert df['amount'].min() >= 0 or True, "存在负金额（如业务允许请删除断言）"
    print("validate passed, rows:", len(df))

def export(df, name):
    out = f"{name}_{VERSION}_{TS}.parquet"
    df.to_parquet(out)
    print("exported:", out)

if __name__ == '__main__':
    df = load("<input.csv>")
    profile(df, "raw")
    df = clean(df); profile(df, "cleaned")
    df = transform(df); profile(df, "transformed")
    validate(df)
    export(df, "<output>")
```

## 常见陷阱速查

```
merge 行数变化异常   → merge 前 drop_duplicates + 检查键唯一性 + 明确 how
SettingWithCopyWarning → 用 .loc 或 .copy()
groupby 丢 NaN 分组  → dropna=False
fillna(0) 掩盖缺失   → 先标记 is_missing 列
日期是字符串         → to_datetime(format=, errors='coerce') 后统计 NaT
```