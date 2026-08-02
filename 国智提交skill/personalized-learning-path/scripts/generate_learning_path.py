#!/usr/bin/env python3
"""Generate a simple personalized learning path from a structured learner profile.

The script is intentionally dependency-free so judges can run it immediately.
It demonstrates the deterministic core behind the SKILL.md workflow:
diagnosis -> prerequisite-aware ordering -> spaced review -> adaptive guidance.
"""

from __future__ import annotations

import argparse
import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Set


MASTERY_THRESHOLD = 0.85
BASIC_THRESHOLD = 0.60
REVIEW_INTERVALS = [1, 3, 7, 14]


@dataclass
class KnowledgeNode:
    id: str
    name: str
    mastery: float = 0.0
    estimated_minutes: int = 30
    prerequisites: List[str] = field(default_factory=list)
    difficulty: int = 2
    importance: int = 3
    resource_types: List[str] = field(default_factory=lambda: ["explanation", "exercise"])
    mastery_check: str = "完成一次小测或作品，正确率达到 85% 以上"

    @classmethod
    def from_dict(cls, raw: Dict[str, Any]) -> "KnowledgeNode":
        return cls(
            id=str(raw["id"]),
            name=str(raw.get("name", raw["id"])),
            mastery=float(raw.get("mastery", 0.0)),
            estimated_minutes=int(raw.get("estimated_minutes", 30)),
            prerequisites=list(raw.get("prerequisites", [])),
            difficulty=int(raw.get("difficulty", 2)),
            importance=int(raw.get("importance", 3)),
            resource_types=list(raw.get("resource_types", ["explanation", "exercise"])),
            mastery_check=str(raw.get("mastery_check", "完成一次小测或作品，正确率达到 85% 以上")),
        )


def mastery_level(score: float) -> str:
    if score >= MASTERY_THRESHOLD:
        return "mastered"
    if score >= BASIC_THRESHOLD:
        return "basic"
    return "weak"


def dependent_counts(nodes: Dict[str, KnowledgeNode]) -> Dict[str, int]:
    counts = {node_id: 0 for node_id in nodes}
    for node in nodes.values():
        for prereq in node.prerequisites:
            if prereq in counts:
                counts[prereq] += 1
    return counts


def learning_priority(node: KnowledgeNode, blockers: Dict[str, int]) -> float:
    weakness = max(0.0, MASTERY_THRESHOLD - node.mastery)
    return weakness * 10 + blockers.get(node.id, 0) * 2 + node.importance - node.difficulty * 0.2


def collect_needed_nodes(nodes: Dict[str, KnowledgeNode]) -> Set[str]:
    needed = {node.id for node in nodes.values() if node.mastery < MASTERY_THRESHOLD}

    changed = True
    while changed:
        changed = False
        for node_id in list(needed):
            for prereq in nodes[node_id].prerequisites:
                if prereq in nodes and nodes[prereq].mastery < MASTERY_THRESHOLD and prereq not in needed:
                    needed.add(prereq)
                    changed = True
    return needed


def order_nodes(nodes: Dict[str, KnowledgeNode]) -> List[KnowledgeNode]:
    needed = collect_needed_nodes(nodes)
    blockers = dependent_counts(nodes)
    ordered: List[KnowledgeNode] = []
    visited: Set[str] = set()
    visiting: Set[str] = set()

    def visit(node_id: str) -> None:
        if node_id in visited or node_id not in needed:
            return
        if node_id in visiting:
            raise ValueError(f"Prerequisite cycle detected near node '{node_id}'")
        visiting.add(node_id)
        node = nodes[node_id]
        prereqs = sorted(
            [pid for pid in node.prerequisites if pid in needed],
            key=lambda pid: learning_priority(nodes[pid], blockers),
            reverse=True,
        )
        for prereq in prereqs:
            visit(prereq)
        visiting.remove(node_id)
        visited.add(node_id)
        ordered.append(node)

    roots = sorted(needed, key=lambda node_id: learning_priority(nodes[node_id], blockers), reverse=True)
    for node_id in roots:
        visit(node_id)
    return ordered


def recent_accuracy_adjustment(node_id: str, recent_accuracy: Dict[str, List[float]]) -> Dict[str, str]:
    scores = recent_accuracy.get(node_id, [])
    if len(scores) < 3:
        return {"action": "collect_evidence", "message": "先完成 3 次练习，收集稳定表现证据"}
    avg = sum(scores[-3:]) / 3
    if avg > 0.85:
        return {"action": "increase_challenge", "message": "提高难度，加入迁移题或综合任务"}
    if avg < 0.50:
        return {"action": "remediate", "message": "降低坡度，补先修知识并增加示例讲解"}
    return {"action": "keep_practicing", "message": "保持当前难度，继续针对性练习"}


def pick_resource(node: KnowledgeNode, preferences: Iterable[str]) -> str:
    preference_set = {item.lower() for item in preferences}
    if "project" in preference_set and "project" in node.resource_types:
        return "project"
    if "visual" in preference_set and "video" in node.resource_types:
        return "video"
    if "practice" in preference_set and "exercise" in node.resource_types:
        return "exercise"
    return node.resource_types[0] if node.resource_types else "explanation"


def build_plan(profile: Dict[str, Any]) -> Dict[str, Any]:
    learner = profile.get("learner", {})
    nodes = {node["id"]: KnowledgeNode.from_dict(node) for node in profile.get("nodes", [])}
    if not nodes:
        raise ValueError("Input JSON must include a non-empty 'nodes' array.")

    preferences = learner.get("preferences", [])
    recent_accuracy = profile.get("recent_accuracy", {})
    daily_minutes = int(learner.get("minutes_per_day", 45))
    ordered = order_nodes(nodes)

    path = []
    day = 1
    minutes_left = daily_minutes
    for sequence, node in enumerate(ordered, start=1):
        if node.estimated_minutes > minutes_left and minutes_left != daily_minutes:
            day += 1
            minutes_left = daily_minutes

        adaptive = recent_accuracy_adjustment(node.id, recent_accuracy)
        item = {
            "sequence": sequence,
            "day": day,
            "id": node.id,
            "knowledge_point": node.name,
            "mastery_level": mastery_level(node.mastery),
            "mastery": round(node.mastery, 2),
            "estimated_minutes": node.estimated_minutes,
            "difficulty": difficulty_label(node.difficulty),
            "resource_type": pick_resource(node, preferences),
            "why": explain_why(node, nodes),
            "mastery_check": node.mastery_check,
            "adaptive_action": adaptive["action"],
            "adaptive_message": adaptive["message"],
            "review_days": [day + interval for interval in REVIEW_INTERVALS],
        }
        path.append(item)
        minutes_left -= min(node.estimated_minutes, daily_minutes)
        if minutes_left <= 0:
            day += 1
            minutes_left = daily_minutes

    return {
        "learner_profile": {
            "name": learner.get("name", "学习者"),
            "goal": learner.get("goal", "未提供目标"),
            "current_level": learner.get("current_level", "unknown"),
            "minutes_per_day": daily_minutes,
            "deadline_days": learner.get("deadline_days"),
        },
        "diagnostic_result": build_diagnostic(nodes),
        "learning_path": path,
        "next_checkpoint": {
            "after_days": min(7, max(1, day // 2)),
            "evidence_to_collect": ["学习时长", "每个知识点最近 3 次正确率", "一份小作品或综合练习结果"],
        },
    }


def difficulty_label(value: int) -> str:
    if value <= 1:
        return "foundation"
    if value == 2:
        return "core"
    return "challenge"


def explain_why(node: KnowledgeNode, nodes: Dict[str, KnowledgeNode]) -> str:
    dependents = [item.name for item in nodes.values() if node.id in item.prerequisites]
    if dependents:
        return f"这是后续学习 {', '.join(dependents[:3])} 的先修基础"
    if node.mastery < BASIC_THRESHOLD:
        return "当前掌握度偏低，需要先补齐基础"
    return "这是达成目标所需的核心能力"


def build_diagnostic(nodes: Dict[str, KnowledgeNode]) -> Dict[str, Any]:
    mastery_map = {}
    strengths = []
    weaknesses = []
    for node in nodes.values():
        level = mastery_level(node.mastery)
        mastery_map[node.id] = {"name": node.name, "level": level, "accuracy": round(node.mastery, 2)}
        if level == "mastered":
            strengths.append(node.name)
        if level == "weak":
            weaknesses.append(node.name)
    return {"mastery_map": mastery_map, "strengths": strengths, "weaknesses": weaknesses}


def render_markdown(plan: Dict[str, Any]) -> str:
    learner = plan["learner_profile"]
    lines = [
        f"# {learner['name']}的个性化学习路径",
        "",
        "## 学习者画像",
        f"- 目标：{learner['goal']}",
        f"- 当前水平：{learner['current_level']}",
        f"- 每日可投入：{learner['minutes_per_day']} 分钟",
    ]
    if learner.get("deadline_days"):
        lines.append(f"- 截止时间：{learner['deadline_days']} 天")

    lines.extend(["", "## 诊断结论"])
    for item in plan["diagnostic_result"]["mastery_map"].values():
        lines.append(f"- {item['name']}：{item['level']}（{int(item['accuracy'] * 100)}%）")

    lines.extend(["", "## 学习路径"])
    for item in plan["learning_path"]:
        lines.append(
            f"{item['sequence']}. 第 {item['day']} 天｜{item['knowledge_point']}｜"
            f"{item['estimated_minutes']} 分钟｜{item['difficulty']}｜{item['resource_type']}"
        )
        lines.append(f"   - 为什么：{item['why']}")
        lines.append(f"   - 过关标准：{item['mastery_check']}")
        lines.append(f"   - 动态调整：{item['adaptive_message']}")
        lines.append(f"   - 复习日：{', '.join('第 ' + str(day) + ' 天' for day in item['review_days'])}")

    checkpoint = plan["next_checkpoint"]
    lines.extend(["", "## 下一次检查点", f"- 建议第 {checkpoint['after_days']} 天复盘"])
    for evidence in checkpoint["evidence_to_collect"]:
        lines.append(f"- 收集：{evidence}")
    return "\n".join(lines) + "\n"


def load_profile(path: Path) -> Dict[str, Any]:
    with path.open("r", encoding="utf-8") as file:
        return json.load(file)


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate a personalized learning path from JSON.")
    parser.add_argument("input", type=Path, help="Path to learner profile JSON.")
    parser.add_argument("--format", choices=["json", "markdown"], default="markdown")
    args = parser.parse_args()

    plan = build_plan(load_profile(args.input))
    if args.format == "json":
        print(json.dumps(plan, ensure_ascii=False, indent=2))
    else:
        print(render_markdown(plan))


if __name__ == "__main__":
    main()
