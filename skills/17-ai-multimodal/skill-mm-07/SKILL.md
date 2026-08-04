---
name: ai-multi-agent-collaboration-design
description: 多 Agent 协作系统设计。当用户需要把复杂任务拆成多 Agent 协作、设计主管-工人/辩论/流水线/层级拓扑、做多 Agent 交叉验证或投票决策，或提到多Agent系统、Agent协作、主管工人模式、辩论模式、流水线Agent、拓扑设计时使用。覆盖协作拓扑选择、职责边界、冲突解决、成本控制。不负责单 Agent 框架选型（属 17-05）或 Agent 安全（属 17-08）。
license: MIT
metadata:
  domain: 17-ai-multimodal
  category: multi-agent
  skill_id: "17-07"
  version: "2.0"
  author: kealin
---

# AI 多 Agent 协作设计

目标是让多个 Agent 协同完成单 Agent 难搞定的复杂任务。核心原则：任务驱动拓扑，能用 1 个 Agent 解决的不用 2 个——多 Agent 成本是单 Agent 的 N 倍，调试也难得多。（五种拓扑选型表与冲突解决规则见 `assets/multi-agent-topology-templates.md`）

## 核心约束

1. **最小 Agent 原则**：先确认单 Agent 加工具搞不定，再上多 Agent；过度设计是最大陷阱。
2. **拓扑由任务决定**：流水线任务用 Pipeline，多专家用 Supervisor-Worker，决策优化用 Debate，而非追求复杂。
3. **职责边界清晰**：每个 Agent 职责不重叠，否则互相推诿或重复劳动。
4. **失败隔离**：一个 Agent 失败不应拖垮整个系统，要有超时和降级。
5. **成本预算硬上限**：多 Agent token 消耗指数增长，必须设预算上限防失控。

## 执行步骤

### 1. 选择协作拓扑

| 拓扑 | 适用场景 | 典型实现 |
|------|----------|----------|
| 主管-工人（Supervisor-Worker） | 任务可分解、需协调 | CrewAI sequential/hierarchical |
| 辩论（Debate） | 决策优化、多方案对比 | 多 Agent 对立论证 + Judge 综合 |
| 流水线（Pipeline） | 多阶段顺序处理 | 内容生产、文档处理 |
| 层级（Hierarchical） | 大团队分而治之 | 主管 -> 组长 -> 工人 |
| 网状（Mesh） | 高度交互探索 | 研发头脑风暴 |

### 2. 主管-工人模式（CrewAI）

主管 Agent 负责任务分配和质量把关（allow_delegation=True），工人各司其职（研究员、分析师、撰写者）。Task 串联，expected_output 明确产出，manager_llm 协调。

### 3. 辩论模式

多个持对立立场的 Agent 各自给论点加证据加置信度，多轮交锋后由 Judge Agent 或投票综合。适合"微服务 vs 单体"这类方案选型，避免单 Agent 视角偏差。

### 4. 流水线模式

选题 -> 大纲 -> 写作 -> 审核 -> SEO，每阶段 Agent 产出作为下阶段输入。明确每步输入输出契约，失败可从该步重试而非从头来。

### 5. 冲突解决与成本控制

- 冲突：多 Agent 给矛盾结果时，用 Judge 仲裁或投票（多数决 + 置信度加权）。
- 成本：设 max_rounds 上限，每轮记录 token，超预算强制终止并返回当前最优。

## 高频踩坑点

| 问题 | 原因 | 解决方案 |
|------|------|----------|
| 成本是单 Agent 的 5-10 倍 | N 个 Agent 多轮对话 | 最小 Agent 原则，能单 Agent 不用多 Agent |
| Agent 互相推诿或重复 | 职责边界不清 | 明确每个 Agent 的职责契约，禁止重叠 |
| 系统死锁 | 循环依赖或互相等待 | 设 max_rounds 和超时，明确终止条件 |
| 调试极困难 | 调用链长且嵌套 | 全链路轨迹日志（每 Agent 输入输出可观测） |
| 辩论无收敛 | 无仲裁机制 | 加 Judge Agent 或投票规则，设最大轮次 |
| 简单任务套复杂拓扑 | 为了用多 Agent 而拆 | 先评估单 Agent 加工具是否够用 |

## 输出格式

> 完整可复用模板见 `assets/multi-agent-topology-templates.md`，复制后按项目场景填充。

`json
{
  "collaboration_result": {
    "topology": "supervisor-worker",
    "agents_used": 4,
    "rounds": 3,
    "consensus_level": 0.85
  },
  "task_output": {"final_result": "...", "intermediate_results": [], "quality_score": 0.92},
  "collaboration_metrics": {"total_llm_calls": 25, "total_tokens": 50000, "estimated_cost_usd": 0.75, "execution_time_seconds": 120}
}
`

## 验收清单

- [ ] 已论证单 Agent 加工具搞不定，确需多 Agent
- [ ] 拓扑与任务匹配，职责边界无重叠
- [ ] 有 max_rounds 和 token 预算硬上限
- [ ] 每个 Agent 输入输出可观测、失败可隔离
- [ ] 冲突有仲裁/投票机制