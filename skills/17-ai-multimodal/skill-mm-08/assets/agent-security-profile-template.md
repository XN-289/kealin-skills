# Agent 安全画像模板

复制本模板，按业务场景填充。核心字段：

- agent_id：Agent 唯一标识
- permissions：工具权限列表（tool_name / permission_level / risk_level / requires_approval / rate_limit / allowed_params）
- sandbox_enabled：是否启用沙箱
- max_tool_calls_per_session：单会话调用上限
- allowed_domains / blocked_domains：网络访问白黑名单

风险分级参考：
- low（只读查询）：自动执行
- medium（写入操作）：自动执行加审计
- high（删除/改关键数据）：需人工审批
- critical（资金/权限变更）：双人审批加可回滚

原则：默认拒绝，白名单优先；高风险必人在回路；全量审计可追溯。