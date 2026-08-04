---
name: ai-agent-evaluation-debugging
description: AI Agent 的评估与调试。当用户需要分析 Agent 决策轨迹、调试工具调用失败、做性能基准测试、回归测试、成本分析、A/B 测试，或提到 Agent轨迹分析、工具调用调试、性能基准测试、Agent评测、Replay调试、Agent可观测性时使用。覆盖轨迹记录、工具调用分析、多维评测、成本优化。不负责 Agent 部署监控（属 17-11）或伦理审计（属 17-15）。
license: MIT
metadata:
  domain: 17-ai-multimodal
  category: agent-evaluation
  skill_id: "17-10"
  version: "2.0"
  author: kealin
---

# AI Agent 评估与调试

目标是让 Agent 行为可观测、可复现、可量化。核心：多维评估（质量/延迟/成本/安全同时看，避免单指标优化），数据驱动迭代——所有优化决策基于评测数据而非主观判断。

## 核心约束

1. **可复现**：评测必须可复现，记录完整环境配置和随机种子。
2. **多维评估**：质量、延迟、成本、安全同时评，单指标优化必翻车。
3. **真实场景优先**：基准测试贴近真实用户场景，而非构造的边界用例。
4. **持续评测**：集成进 CI/CD 持续执行，模型/提示词变更后自动回归。
5. **可观测性优先**：生产 Agent 必须有足够日志和监控，支持问题定位。

## 执行步骤

### 1. Agent 轨迹记录与结构化

每步记录 step_type（thinking/tool_call/tool_result/response/error）、时间戳、内容、token_usage、latency_ms、tool_name、tool_params、error。轨迹序列化为 JSON 便于回放和分析。（多维评估指标、任务分层、回归流程见 `assets/agent-evaluation-checklist.md`）

### 2. 工具调用调试

每次工具调用记录参数、原始响应、解析响应、延迟、token 成本、成功与否、重试次数。分析时检查：空参数/null 参数（warning）、调用失败（error）、响应过慢（大于5s warning）、重试发生（warning）。

### 3. 性能基准测试

构建标准任务集（按难度分 simple_query/multi_tool/complex_reasoning），跑全量记录成功率、平均分、平均延迟、总成本、分类别表现。失败按类型归因（timeout/tool_error/quality）。

### 4. 回归测试

提示词或模型变更后，重跑标准任务集对比新旧版本的成功率、延迟、满意度。退化用例回放轨迹定位根因（提示词问题还是模型问题）。

### 5. 成本分析与优化

抽样轨迹分析成本分布，识别优化点：简单查询路由小模型、重复工具调用加缓存、超长上下文压缩。给出优化建议和预期节省。

## 高频踩坑点

| 问题 | 原因 | 解决方案 |
|------|------|----------|
| 评测集不覆盖真实场景 | 只构造边界用例 | 持续从真实日志扩充测试集 |
| 开放任务评分主观 | 单人标注偏差 | 多人标注取平均，加评分 rubric |
| Replay 无法复现 | 模型随机性 | 记录随机种子，用 temperature=0 复测 |
| 轨迹记录拖慢生产 | 日志开销大 | 采样记录（如 1%），关键路径全量 |
| 成本分析过期 | 模型定价变动 | 定期更新定价数据，标注分析日期 |
| 单指标优化翻车 | 只盯成功率 | 质量/延迟/成本/安全多维同评 |

## 输出格式

> 完整可复用模板见 `assets/agent-evaluation-checklist.md`，复制后按项目场景填充。

`json
{
  "evaluation_report": {
    "benchmark_name": "agent-benchmark-v1",
    "model": "gpt-4o",
    "summary": {"total_tasks": 50, "success_rate": 0.92, "avg_score": 0.85, "avg_latency_ms": 3200, "total_cost_usd": 2.45},
    "category_breakdown": {
      "simple_query": {"count": 20, "avg_score": 0.95, "avg_latency_ms": 1500},
      "multi_tool": {"count": 20, "avg_score": 0.80, "avg_latency_ms": 4500},
      "complex_reasoning": {"count": 10, "avg_score": 0.72, "avg_latency_ms": 6800}
    },
    "failure_analysis": {"timeout_failures": 2, "tool_error_failures": 1, "quality_failures": 1}
  }
}
`

## 验收清单

- [ ] 轨迹结构化记录，含 token/延迟/工具参数/错误
- [ ] 基准测试集按难度分类，覆盖真实场景
- [ ] 变更后有回归测试对比
- [ ] 多维评估（质量/延迟/成本/安全）同时进行
- [ ] 成本分析标注定价日期，给出可执行优化建议