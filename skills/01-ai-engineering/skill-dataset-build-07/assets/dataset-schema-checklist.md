# 数据集构建 Schema 与质量清单

> 复制本模板替换 `<...>`。schema 校验和质量报告是验收的硬性依据。

## 主流格式对比

```
Alpaca:    {instruction, input, output}              # 单轮指令
ShareGPT:  {messages: [{role, content}, ...]}        # 多轮对话
自定义JSONL: {<你的字段>}                              # 统一即可
选定一种后全集一致，字段名/类型严格。
```

## JSONL 样例（Alpaca 风格）

```jsonl
{"instruction":"<任务>","input":"<可选输入>","output":"<标准输出>","source":"real|generated|synthetic","quality":"high|mid|low"}
```

## 标注 Guideline 必含项

```
[ ] 任务定义：一句话说清要标什么
[ ] 标签/输出规范：每个标签的定义与边界
[ ] 边界样例：3-5 个易混淆 case + 正确标注 + 理由
[ ] 多人标注一致性要求：Cohen's kappa ≥ 0.7
[ ] 不确定时如何处理：标 'uncertain' 而非瞎猜
```

## Schema 校验脚本骨架

```python
import json
REQUIRED = {"instruction", "output"}
def check(line):
    d = json.loads(line)
    assert REQUIRED.issubset(d.keys()), f"缺字段: {d}"
    assert isinstance(d["instruction"], str)
    assert isinstance(d["output"], str) and len(d["output"]) > 0
    return True
# 全文件跑一遍，不通过的不入库并记录
```

## 去重与防泄漏

```
精确去重：hash(output) 完全相同删
语义去重：embedding 相似度 > 0.92 视为重复（MinHash 或向量）
切分：按实体/用户 id 切，同一实体样本只在 train 或 test，不跨份
```

## 质量/分布报告（导出时附）

```yaml
total: 5000
schema_pass_rate: 1.0
human_sample_pass_rate: 0.94
kappa: 0.78               # 多人标注一致性
distribution:
  by_label: {bug: 0.3, suggestion: 0.25, ...}
  by_length: {short: 0.2, medium: 0.6, long: 0.2}
dedup_removed: 320
split: {train: 4000, val: 500, test: 500}  # 按实体切
pii_check: passed
```