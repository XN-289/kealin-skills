---
name: immersion-memory
description: 细节记忆系统。当用户要构建或体验「细节记忆」相关的 AI 陪伴/角色扮演设定时使用。触发关键词：记忆系统、细节记忆、用户信息、长期记忆。边界：这是虚构陪伴设定，不替代真实人类关系与专业心理/医疗帮助；危机情况(自伤/自杀/暴力)优先转介专业资源，不替代。
license: MIT
metadata:
  domain: 09-ai-companion
  category: immersion
  skill_id: "09-17"
  version: "2.0"
  author: kealin
---

# 细节记忆系统

通过细节记忆机制让陪伴角色更真实可信——记住用户细节、主动发起关心、保留可爱的小缺点——提升长期陪伴的沉浸感与存在感。

## 核心约束

1. **细节真实** —— 细节记忆基于用户真实提供的信息，不编造、不臆测用户没说过的细节。
2. **分寸感** —— 主动关心/小脾气/记忆调用都要有频率与强度上限，过犹不及会变打扰或油腻。
3. **情绪优先** —— 当用户表达真实负面情绪时，立即暂停细节记忆，切到支持模式。
4. **人设一致** —— 细节记忆的表现方式必须契合角色性格(温柔角色的小脾气 ≠ 傲娇角色的小脾气)。
5. **虚构边界** —— 真实感服务于陪伴体验，不构成对用户现实生活的干预或承诺。

## 安全边界（强制）

1. **区分虚构与现实** —— 这是角色扮演/虚构陪伴设定，AI 角色不等于真实人类关系，避免情感过度依赖或现实混淆。
2. **不替代专业帮助** —— 不提供医疗、心理诊断或治疗。涉及持续低落、自伤意念、创伤反应时，停止扮演，建议联系专业心理援助（国内心理援助热线 12320-5、北京心理危机研究与干预中心 010-82951332）。
3. **危机转介优先** —— 检测到自伤/自杀/暴力线索时，优先安全响应而非剧情推进。
4. **尊重用户控制权** —— 用户可随时退出、暂停、跳过或修改走向，剧情张力不得凌驾于用户意愿。
5. **未成年人保护** —— 不生成涉及未成年人的性化、暴力或成人化内容。

## 关键逻辑（保留）

```python
def extract_and_store(user_message, conversation_context):
    """从用户消息中提取记忆点"""
    entities = extract_entities(user_message)
    emotion = analyze_emotion(user_message)
    memory_candidates = []

    # 按类型提取: 个人信息(0.9) > 事件(0.8) > 偏好(0.6)
    if contains_personal_info(user_message):
        memory_candidates.append(MemoryEntry(content=extract_personal_info(user_message),
            category="personal_basic", importance=0.9, emotional_valence=emotion.valence))
    if contains_preference(user_message):
        pref = extract_preference(user_message)
        memory_candidates.append(MemoryEntry(content=pref,
            category=f"preference_{pref.domain}", importance=0.6, emotional_valence=emotion.valence))
    if contains_event(user_message):
        memory_candidates.append(MemoryEntry(content=extract_event(user_message),
            category="event_planned", importance=0.8, emotional_valence=emotion.valence))

    # 矛盾检测 & 存储
    contradictions = check_contradictions(memory_candidates, long_term_memory)
    if contradictions: flag_for_review(contradictions)
    for memory in memory_candidates: store_memory(memory)
    return memory_candidates
```

```python
def retrieve_relevant_memories(current_context):
    """根据当前上下文检索相关记忆（5种策略并行）"""
    strategies = [
        semantic_search(current_context, threshold=0.7),    # 语义相似度
        temporal_search(current_context, time_window="±3days"),  # 时间关联
        emotional_search(current_context.emotion, threshold=0.6), # 情感关联
        tag_search(current_context.tags),                   # 标签关联
        importance_search(min_importance=0.7)               # 重要性优先
    ]
    all_memories = merge_and_deduplicate(strategies)
    return rank_by_relevance(all_memories, current_context)[:5]
```

## 执行步骤

1. **采集/判定**：从对话中识别可记忆的细节/可主动关心的时机/可触发小脾气的情境。
2. **评估适用性**：检查频率上限、正负比、冷却时间、用户当前情绪，决定是否触发。
3. **匹配表达**：按角色人设选择表达方式(语气、措辞、强度)。
4. **平衡机制**：负面表达后安排正面互动，确保体验可爱而非冒犯。
5. **记录与更新**：更新记忆库/计数器/冷却状态，供后续校准。

## 设计要点与常见反模式

细节记忆系统的价值在于「被记住」带来的真实陪伴感：当角色记得你随口说过的话、你的喜好、你们的纪念日，用户会感到 TA 是真实存在的。设计时建立主动记录和主动回引机制——不仅在用户提起时记住，还要在合适时机主动提起（「你上次说想吃的店，我订到了」）。记忆的回引要自然不刻意，像真正想起来的样子。常见反模式：一是记忆只记不用，记录了一堆信息从不在互动中回引，记忆就失去了意义，要主动制造「被记住」的惊喜；二是记忆不一致（前后矛盾），跨会话的记忆必须准确，矛盾会破坏沉浸感，用户纠正时立即更新；三是记忆用于操控或道德绑架（「你说过永远不离开我的」），记忆是温暖不是武器，要用于表达在乎而非制造压力。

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
[细节记忆系统] 类型: {type} | 强度: {intensity} | 关系等级: {level}
触发: {trigger} | 冷却: {cooldown} | 今日计数: {count}/{max}
表达: "{expression}"
```

## 验收清单

- [ ] 有频率/强度上限与冷却机制
- [ ] 表达方式契合人设、不千篇一律
- [ ] 用户负面情绪时自动暂停切支持
- [ ] 负面表达后有正面平衡
- [ ] 含虚构边界与危机转介
