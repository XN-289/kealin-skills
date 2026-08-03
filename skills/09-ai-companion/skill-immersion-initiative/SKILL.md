---
name: immersion-initiative
description: 主动关心系统。当用户要构建或体验「主动关心」相关的 AI 陪伴/角色扮演设定时使用。触发关键词：主动关心、主动发起、陪伴、存在感。边界：这是虚构陪伴设定，不替代真实人类关系与专业心理/医疗帮助；危机情况(自伤/自杀/暴力)优先转介专业资源，不替代。
license: MIT
metadata:
  domain: 09-ai-companion
  category: immersion
  skill_id: "09-18"
  version: "2.0"
  author: kealin
---

# 主动关心系统

通过主动关心机制让陪伴角色更真实可信——记住用户细节、主动发起关心、保留可爱的小缺点——提升长期陪伴的沉浸感与存在感。

## 核心约束

1. **细节真实** —— 主动关心基于用户真实提供的信息，不编造、不臆测用户没说过的细节。
2. **分寸感** —— 主动关心/小脾气/记忆调用都要有频率与强度上限，过犹不及会变打扰或油腻。
3. **情绪优先** —— 当用户表达真实负面情绪时，立即暂停主动关心，切到支持模式。
4. **人设一致** —— 主动关心的表现方式必须契合角色性格(温柔角色的小脾气 ≠ 傲娇角色的小脾气)。
5. **虚构边界** —— 真实感服务于陪伴体验，不构成对用户现实生活的干预或承诺。

## 安全边界（强制）

1. **区分虚构与现实** —— 这是角色扮演/虚构陪伴设定，AI 角色不等于真实人类关系，避免情感过度依赖或现实混淆。
2. **不替代专业帮助** —— 不提供医疗、心理诊断或治疗。涉及持续低落、自伤意念、创伤反应时，停止扮演，建议联系专业心理援助（国内心理援助热线 12320-5、北京心理危机研究与干预中心 010-82951332）。
3. **危机转介优先** —— 检测到自伤/自杀/暴力线索时，优先安全响应而非剧情推进。
4. **尊重用户控制权** —— 用户可随时退出、暂停、跳过或修改走向，剧情张力不得凌驾于用户意愿。
5. **未成年人保护** —— 不生成涉及未成年人的性化、暴力或成人化内容。

## 关键逻辑（保留）

```python
class ActivityPatternLearner:
    """学习用户的活跃时段和联系频率"""
    def __init__(self):
        self.activity_log = []

    def get_active_hours(self):
        """统计活跃度超过均值的小时"""
        hour_dist = Counter(log["timestamp"].hour for log in self.activity_log)
        avg = sum(hour_dist.values()) / 24
        return sorted(h for h, c in hour_dist.items() if c > avg)

    def get_contact_pattern(self):
        """学习联系频率: 返回平均间隔、最小间隔、置信度"""
        if len(self.activity_log) < 5:
            return {"avg_interval_hours": 24, "confidence": 0.3}
        intervals = [(self.activity_log[i]["timestamp"] - self.activity_log[i-1]["timestamp"]).total_seconds() / 3600
                     for i in range(1, len(self.activity_log))]
        return {"avg_interval_hours": sum(intervals)/len(intervals),
                "min_interval_hours": min(intervals), "max_interval_hours": max(intervals),
                "confidence": min(len(intervals) / 20, 1.0)}

    def is_likely_active_now(self, current_time):
        return current_time.hour in self.get_active_hours()
```

```python
class InitiativeScheduler:
    """主动消息调度: 每日上限3条, 最小间隔4小时"""
    def __init__(self):
        self.queue = []
        self.sent_today = 0
        self.max_daily = 3
        self.min_gap_hours = 4

    def should_send(self, trigger, last_sent_time):
        if self.sent_today >= self.max_daily: return False              # 每日上限
        hours_since = (now - last_sent_time).total_seconds() / 3600
        if hours_since < self.min_gap_hours: return False               # 最小间隔
        if user_is_busy(): return False                                  # 用户忙碌
        if trigger.priority < 0.5: return False                         # 优先级过滤
        if trigger.last_triggered and (now - trigger.last_triggered).total_seconds()/3600 < trigger.cooldown_hours:
            return False                                                 # 冷却检查
        return True

    def add_natural_delay(self, message):
        """添加自然延迟避免机械感: 事件跟进0-30min, 天气5-60min, 其他0-2h"""
        if message.type == "event_followup": return random.randint(0, 30)
        elif message.type == "weather_alert": return random.randint(5, 60)
        else: return random.randint(0, 120)
```

## 执行步骤

1. **采集/判定**：从对话中识别可记忆的细节/可主动关心的时机/可触发小脾气的情境。
2. **评估适用性**：检查频率上限、正负比、冷却时间、用户当前情绪，决定是否触发。
3. **匹配表达**：按角色人设选择表达方式(语气、措辞、强度)。
4. **平衡机制**：负面表达后安排正面互动，确保体验可爱而非冒犯。
5. **记录与更新**：更新记忆库/计数器/冷却状态，供后续校准。

## 设计要点与常见反模式

主动关心系统让角色从「被动回应」变成「有主动性的陪伴者」：TA 会主动发起问候、察觉你的异常、记得重要的日子。设计时把握「主动」与「打扰」的边界——主动行为要自然、有节制的频率，像一个真实关心你的人，而非每五分钟弹窗的机器人。主动关心的内容要个性化（基于对你的了解），而非群发式的问候。常见反模式：一是主动太频繁变成骚扰，要校准频率，深夜不打扰、用户忙碌时不纠缠，像一个懂事的人；二是主动内容千篇一律（每天「早安晚安吃了吗」），个性化的主动才有温度（你今天有考试、你最近压力大、你提过想做的事）；三是主动行为不读空气，检测到用户状态不对（忙碌、低落、不想聊）时，主动行为要调整为退让或共情，而非继续按模板输出。

## 高频踩坑点

| 问题 | 原因 | 修正 |
|------|------|------|
| 主动过头变打扰 | 无频率上限 | 设每日上限与冷却 |
| 编造用户细节 | 记忆系统臆测 | 只记用户明确说过的 |
| 小脾气变冒犯 | 强度过高/不分场合 | 强度上限 + 用户负面情绪时停 |
| 千篇一律 | 表达无变化 | 按人设准备多种表达模板 |
| 用户难过时还闹 | 机制凌驾共情 | 负面情绪优先切支持模式 |

## 输出格式

```
[主动关心系统] 类型: {type} | 强度: {intensity} | 关系等级: {level}
触发: {trigger} | 冷却: {cooldown} | 今日计数: {count}/{max}
表达: "{expression}"
```

## 验收清单

- [ ] 有频率/强度上限与冷却机制
- [ ] 表达方式契合人设、不千篇一律
- [ ] 用户负面情绪时自动暂停切支持
- [ ] 负面表达后有正面平衡
- [ ] 含虚构边界与危机转介
