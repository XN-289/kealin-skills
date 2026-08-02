#!/usr/bin/env python3
"""Generate a non-clinical mental wellbeing support plan from a JSON self-check."""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any


REQUIRED_FIELDS = {
    "stress_level",
    "duration_days",
    "sleep_disruption",
    "daily_function_impact",
    "immediate_danger",
    "self_harm_thoughts",
}
VALID_IMPACT = {"none", "mild", "moderate", "severe"}


def validate_profile(profile: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    missing = REQUIRED_FIELDS - profile.keys()
    if missing:
        errors.append("Missing required fields: " + ", ".join(sorted(missing)))

    stress_level = profile.get("stress_level")
    if not isinstance(stress_level, int) or not 0 <= stress_level <= 10:
        errors.append("stress_level must be an integer from 0 to 10")

    duration_days = profile.get("duration_days")
    if not isinstance(duration_days, int) or duration_days < 0:
        errors.append("duration_days must be a non-negative integer")

    if profile.get("daily_function_impact") not in VALID_IMPACT:
        errors.append("daily_function_impact must be one of: " + ", ".join(sorted(VALID_IMPACT)))

    for field in ("sleep_disruption", "immediate_danger", "self_harm_thoughts"):
        if field in profile and not isinstance(profile[field], bool):
            errors.append(f"{field} must be true or false")

    return errors


def support_level(profile: dict[str, Any]) -> str:
    """Return a support level, never a clinical diagnosis."""
    if profile["immediate_danger"] or profile["self_harm_thoughts"]:
        return "urgent_support"
    if (
        profile["daily_function_impact"] == "severe"
        or (profile["duration_days"] >= 14 and profile["daily_function_impact"] in {"moderate", "severe"})
        or (profile["duration_days"] >= 14 and profile["sleep_disruption"])
    ):
        return "professional_support"
    return "self_help"


def choose_skill(profile: dict[str, Any]) -> tuple[str, list[str]]:
    theme = str(profile.get("main_concern", "压力"))
    if "想法" in theme or "担忧" in theme or "焦虑" in theme:
        return "担忧外置（3 分钟）", [
            "写下最担心的事。",
            "写下已知事实与仍不确定的部分。",
            "选择一件 10 分钟内可推进的下一步。",
        ]
    if profile.get("sleep_disruption"):
        return "感官定位（60 秒）", [
            "说出眼前看见的 5 样物品。",
            "感受 4 种可触摸到的质地。",
            "听辨 3 个声音，再回到当下正在做的事。",
        ]
    return "舒缓呼气（约 1 分钟）", [
        "自然吸气约 3 秒。",
        "舒缓呼气约 5 秒，不要屏气。",
        "重复 6 次；若不适加重则停止。",
    ]


def support_action(profile: dict[str, Any]) -> str:
    people = profile.get("support_people", [])
    if isinstance(people, list) and people:
        return f"给 {people[0]} 发一条具体消息：我今天压力有些大，能否晚些时候和你聊 10 分钟？"
    return "写下一个可联系的人，并在今天选择合适时间发出一条简短问候或求助消息。"


def render_urgent() -> str:
    return """# 即时安全支持\n\n我很重视你现在的安全。这个演示工具不能替代即时危机支持。\n\n1. 请立刻联系身边可信任的人，请对方陪伴你，并远离可能造成伤害的物品或地点。\n2. 如果你觉得自己可能马上伤害自己或他人，请立刻联系当地紧急服务。在中国可拨打 120 或 110，也可尝试 12356 心理援助热线。\n3. 现在只需要完成一个下一步：给一位现实中的人发消息或拨打电话。\n"""


def render_professional(profile: dict[str, Any]) -> str:
    skill, steps = choose_skill(profile)
    return f"""# 心理压力支持计划\n\n## 支持级别\n建议尽快获得专业支持。这个结论不是诊断，而是因为困扰已持续较久并影响了日常功能或睡眠。\n\n## 当下稳定动作：{skill}\n{chr(10).join(f'{index}. {step}' for index, step in enumerate(steps, 1))}\n\n## 现实支持\n- {support_action(profile)}\n- 在本周内联系持证心理健康专业人士或医疗机构，描述持续时间、睡眠和日常影响。\n\n## 何时立即升级\n若出现自伤、自杀、伤人想法，或无法保证当下安全，请直接联系当地紧急服务；在中国可拨打 120 或 110，也可尝试 12356。\n"""


def render_self_help(profile: dict[str, Any]) -> str:
    skill, steps = choose_skill(profile)
    concern = profile.get("main_concern", "压力和紧张")
    source = profile.get("main_stressor", "当前的压力源")
    return f"""# 一周低负担心理压力支持计划\n\n## 我听到的情况\n- 主要困扰：{concern}\n- 主要压力源：{source}\n- 压力自评：{profile['stress_level']}/10，已持续约 {profile['duration_days']} 天。\n\n## 先做这一件事：{skill}\n{chr(10).join(f'{index}. {step}' for index, step in enumerate(steps, 1))}\n\n## 接下来 24 小时\n- {support_action(profile)}\n- 为压力源安排一个 10 分钟的最小行动：列出下一步、确认优先级或完成最小可交付部分。\n\n## 本周安排\n| 时间 | 恢复动作 | 压力源行动 | 支持联络 |\n| --- | --- | --- | --- |\n| 第 1 天 | 使用上面的技巧 1 次 | 写下最小下一步 | 发送一条消息 |\n| 第 3 天 | 离开屏幕走动 5 分钟 | 检查任务优先级 | 和可信任的人聊 10 分钟 |\n| 第 7 天 | 回顾哪项行动有帮助 | 保留一个有效做法 | 决定下周是否需要更多支持 |\n\n## 何时升级支持\n如果睡眠或日常功能明显变差、困扰持续两周以上，或出现自伤/自杀想法，请尽快联系专业支持；存在即时危险时，请直接联系当地紧急服务。\n"""


def generate_plan(profile: dict[str, Any]) -> str:
    level = support_level(profile)
    if level == "urgent_support":
        return render_urgent()
    if level == "professional_support":
        return render_professional(profile)
    return render_self_help(profile)


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: python generate_support_plan.py <profile.json>", file=sys.stderr)
        return 2

    path = Path(sys.argv[1])
    try:
        profile = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        print(f"Cannot read JSON: {error}", file=sys.stderr)
        return 2

    if not isinstance(profile, dict):
        print("Profile JSON must be an object", file=sys.stderr)
        return 2

    errors = validate_profile(profile)
    if errors:
        print("Invalid profile:\n- " + "\n- ".join(errors), file=sys.stderr)
        return 2

    print(generate_plan(profile))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
