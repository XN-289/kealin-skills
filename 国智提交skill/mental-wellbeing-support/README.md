# 心理压力自助支持与安全分流

本目录是 `skill2` 提交包。

## 文件说明

- `SKILL.md`：必交技能文件，定义触发条件、安全边界与对话工作流。
- `scripts/generate_support_plan.py`：无第三方依赖的可运行演示源码。
- `examples/`：两个结构化输入和一个标准输出示例。
- `showcase/`：答辩文案、PPT 大纲和流程视觉图。

## 运行演示

```powershell
python scripts/generate_support_plan.py examples/work_stress.json
python scripts/generate_support_plan.py examples/immediate_risk.json
```

脚本会把输入分为 `self_help`、`professional_support` 或 `urgent_support`。输出只服务于演示和低风险自助规划；实际对话中出现自伤、自杀、伤人或即时危险信号时，必须优先联系现实中的紧急支持。
