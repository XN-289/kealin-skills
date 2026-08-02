#!/usr/bin/env python3
"""Validate a structured SEO content brief without predicting search rankings."""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any


REQUIRED = {
    "audience",
    "page_type",
    "search_intent",
    "conversion_goal",
    "primary_keyword",
    "meta_title",
    "meta_description",
    "h1",
    "outline",
    "keyword_cluster",
    "evidence_plan",
    "cta",
}
VALID_INTENTS = {"informational", "commercial", "navigational", "transactional"}


def validate(brief: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    missing = REQUIRED - brief.keys()
    if missing:
        errors.append("Missing required fields: " + ", ".join(sorted(missing)))
    if brief.get("search_intent") not in VALID_INTENTS:
        errors.append("search_intent must be: " + ", ".join(sorted(VALID_INTENTS)))
    for field in ("outline", "keyword_cluster", "evidence_plan"):
        if field in brief and not isinstance(brief[field], list):
            errors.append(f"{field} must be a list")
    return errors


def check_brief(brief: dict[str, Any]) -> tuple[list[str], list[str]]:
    passes: list[str] = []
    warnings: list[str] = []
    keyword = brief["primary_keyword"].strip()
    title = brief["meta_title"].strip()
    description = brief["meta_description"].strip()
    h1 = brief["h1"].strip()
    outline = brief["outline"]
    cluster = brief["keyword_cluster"]
    evidence = brief["evidence_plan"]

    if keyword.lower() in title.lower() or keyword.lower() in h1.lower():
        passes.append("主关键词已出现在 meta title 或 H1。")
    else:
        warnings.append("主关键词未出现在 meta title 或 H1；确认页面主题是否足够明确。")

    if len(title) <= 70:
        passes.append("Meta title 长度保持紧凑。")
    else:
        warnings.append("Meta title 较长，可能在搜索结果中被截断。")
    if len(description) <= 170:
        passes.append("Meta description 长度保持紧凑。")
    else:
        warnings.append("Meta description 较长，可能在搜索结果中被截断。")

    if len(outline) >= 3:
        passes.append("内容骨架包含至少三个可展开的主题段。")
    else:
        warnings.append("内容骨架过短，需补充读者完成任务所需的子问题。")

    intents = {item.get("intent") for item in cluster if isinstance(item, dict)}
    if intents == {brief["search_intent"]} or not intents:
        passes.append("关键词簇与主搜索意图一致。")
    else:
        warnings.append("关键词簇混入不同搜索意图；考虑拆分页面或重新分配词组。")

    words = [item.get("term", "").strip().lower() for item in cluster if isinstance(item, dict)]
    repeated = {word for word in words if word and words.count(word) > 1}
    if repeated:
        warnings.append("关键词簇存在重复项：" + ", ".join(sorted(repeated)))

    if evidence:
        unverified = [item.get("claim", "未命名主张") for item in evidence if item.get("status") != "verified"]
        if unverified:
            warnings.append("以下主张需要核验或标注为待核验：" + "；".join(unverified))
        else:
            passes.append("证据计划中的主张均标记为已核验。")
    else:
        warnings.append("没有证据计划；比较、数据或高风险主张发布前应补充来源。")

    if brief["search_intent"] == "transactional" and not brief["cta"].strip():
        warnings.append("交易型页面缺少匹配的下一步行动。")
    else:
        passes.append("CTA 已与页面意图建立连接。")

    draft = str(brief.get("draft_text", "")).lower()
    if draft and keyword:
        count = draft.count(keyword.lower())
        if count >= 8 and len(draft) < 1200:
            warnings.append("草稿中主关键词重复较多；优先改写为自然表达，而非继续增加出现次数。")

    return passes, warnings


def render(brief: dict[str, Any], passes: list[str], warnings: list[str]) -> str:
    status = "可进入人工审校" if not warnings else "需要修改后再发布"
    lines = [
        "# SEO 内容 Brief 检查报告",
        "",
        "## 页面定位",
        f"- 受众：{brief['audience']}",
        f"- 页面类型：{brief['page_type']}",
        f"- 主搜索意图：{brief['search_intent']}",
        f"- 主关键词：{brief['primary_keyword']}",
        f"- 发布状态：{status}",
        "",
        "## 通过项",
    ]
    lines.extend(f"- {item}" for item in passes)
    lines.extend(["", "## 需要注意"])
    lines.extend(f"- {item}" for item in warnings) if warnings else lines.append("- 未发现结构性风险，仍需人工核验事实与读者体验。")
    lines.extend([
        "",
        "## 关键内容",
        f"- Meta title：{brief['meta_title']}",
        f"- H1：{brief['h1']}",
        f"- CTA：{brief['cta']}",
        "",
        "本报告不使用实时搜索量、排名或竞品数据，不构成排名承诺。",
    ])
    return "\n".join(lines)


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: python check_content_brief.py <brief.json>", file=sys.stderr)
        return 2
    try:
        brief = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        print(f"Cannot read JSON: {error}", file=sys.stderr)
        return 2
    if not isinstance(brief, dict):
        print("Brief JSON must be an object", file=sys.stderr)
        return 2
    errors = validate(brief)
    if errors:
        print("Invalid brief:\n- " + "\n- ".join(errors), file=sys.stderr)
        return 2
    passes, warnings = check_brief(brief)
    print(render(brief, passes, warnings))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
