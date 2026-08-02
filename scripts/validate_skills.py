#!/usr/bin/env python3
"""
kealin-skills 质量校验脚本 v2
扫描 skills/ 下所有 SKILL.md，检查 v2 包规范符合度。
用法: python scripts/validate_skills.py [--json] [--strict-name]
"""
import os, re, sys, json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "skills"
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
FRONT_RE = re.compile(r"^---\s*\n(.*?)\n---\s*\n?", re.S)
STRICT_NAME = "--strict-name" in sys.argv

def parse_frontmatter(text):
    m = FRONT_RE.match(text)
    if not m:
        return None, text
    block = m.group(1)
    fm = {}
    for line in block.splitlines():
        m2 = re.match(r"^(\w+):\s*(.*)$", line)
        if m2 and m2.group(1) != "metadata":
            fm[m2.group(1)] = m2.group(2).strip().strip('"').strip("'")
    return fm, text

def scan():
    results = []
    for skill_md in sorted(ROOT.rglob("SKILL.md")):
        rel = skill_md.relative_to(ROOT.parent)
        raw = skill_md.read_text(encoding="utf-8")
        fm, _ = parse_frontmatter(raw)
        dir_name = skill_md.parent.name
        issues = []
        warnings = []
        if not fm:
            issues.append("缺少 YAML frontmatter")
            fm = {}
        name = fm.get("name", "")
        desc = fm.get("description", "")
        if not name:
            issues.append("缺少 name 字段")
        elif not NAME_RE.match(name):
            issues.append(f"name 不符合命名规范: {name}")
        elif STRICT_NAME and name != dir_name:
            issues.append(f"name({name}) ≠ 目录名({dir_name})")
        elif name != dir_name:
            warnings.append(f"name({name}) ≠ 目录名({dir_name}) [非阻断，便于追溯]")
        if not desc:
            issues.append("缺少 description 字段")
        elif len(desc) > 1024:
            issues.append(f"description 超长({len(desc)} 字符)")
        elif len(desc) < 30:
            issues.append(f"description 过短({len(desc)} 字符)，难以触发")
        if len(raw) < 1000:
            issues.append(f"正文过短({len(raw)} 字符)")
        siblings = [p.name for p in skill_md.parent.iterdir() if p.name != "SKILL.md"]
        results.append({
            "path": str(rel),
            "name": name or dir_name,
            "has_frontmatter": bool(fm),
            "desc_len": len(desc),
            "body_len": len(raw),
            "extras": siblings,
            "issues": issues,
            "warnings": warnings,
        })
    return results

def main():
    results = scan()
    if "--json" in sys.argv:
        print(json.dumps(results, ensure_ascii=False, indent=2)); return
    total = len(results)
    ok = [r for r in results if not r["issues"]]
    bad = [r for r in results if r["issues"]]
    print(f"扫描完成：共 {total} 个 skill，通过 {len(ok)}，有问题 {len(bad)}")
    print(f"有附加资源(examples/scripts等)的 skill: {sum(1 for r in results if r['extras'])}")
    print()
    for r in bad[:80]:
        print(f"  [X] {r['path']}")
        for i in r["issues"]:
            print(f"      - {i}")
    if len(bad) > 80:
        print(f"  ... 还有 {len(bad)-80} 个未列出，用 --json 查看全部")

if __name__ == "__main__":
    main()