#!/usr/bin/env python3
"""为每个领域生成 README.md 索引：领域目标、技能地图、技能清单表"""
import re, os
from pathlib import Path
from collections import defaultdict

ROOT = Path(__file__).resolve().parent.parent / "skills"
FRONT_RE = re.compile(r"^---\s*\n(.*?)\n---", re.S)

DOMAIN_NAMES = {
    "01-ai-engineering": "AI 工程开发",
    "02-product-design": "产品设计 & AI 求职",
    "03-content-media": "内容创作 & 自媒体运营",
    "04-economy-academy": "经济学学术研究",
    "05-humanity-study": "人文社科（哲学/社会学/政治学）",
    "06-student-tools": "通用学生学习工具",
    "07-fitness-health": "健身减脂 & 健康管理",
    "08-internet-pm": "互联网产品经理",
    "09-ai-companion": "AI 陪伴与角色扮演",
    "10-ai-video": "AI 视频创作",
    "11-ai-coding": "AI 编程助手",
    "12-ai-music": "AI 音乐与音频",
    "13-ai-automation": "AI 自动化工作流",
    "14-ai-ecommerce": "AI 电商营销",
    "15-ai-education": "AI 教育学习",
    "16-ai-legal": "AI 法律与合规",
    "17-ai-multimodal": "AI 多模态 & Agent 平台",
}

def parse_fm(text):
    m = FRONT_RE.match(text)
    if not m: return {}
    fm = {}
    for line in m.group(1).splitlines():
        m2 = re.match(r"^(\w+):\s*(.*)$", line)
        if m2 and m2.group(1) != "metadata":
            fm[m2.group(1)] = m2.group(2).strip().strip('"').strip("'")
    return fm

def gen_domain_readme(domain_dir):
    domain = domain_dir.name
    cn = DOMAIN_NAMES.get(domain, domain)
    skills = []
    for sd in sorted(domain_dir.glob("*/SKILL.md")):
        fm = parse_fm(sd.read_text(encoding="utf-8"))
        skills.append({
            "dir": sd.parent.name,
            "name": fm.get("name", sd.parent.name),
            "desc": fm.get("description", ""),
            "skill_id": "",
        })
    # 提取 skill_id 从 metadata（简单解析）
    for sd in sorted(domain_dir.glob("*/SKILL.md")):
        t = sd.read_text(encoding="utf-8")
        m = re.search(r'skill_id:\s*"([^"]+)"', t)
        sid = m.group(1) if m else ""
        for s in skills:
            if s["dir"] == sd.parent.name: s["skill_id"] = sid
    skills.sort(key=lambda x: x["skill_id"])
    lines = []
    lines.append(f"# {cn}")
    lines.append("")
    lines.append(f"> 本领域共 **{len(skills)}** 个技能，每个技能是一个自包含的包（SKILL.md + examples/）。")
    lines.append("")
    lines.append("## 领域目标")
    lines.append("")
    lines.append(f"提供「{cn}」相关的一组原子能力，供 AI agent 按需自动加载。每个技能聚焦单一垂直任务，技能间可组合串联。")
    lines.append("")
    lines.append("## 技能清单")
    lines.append("")
    lines.append("| 编号 | 技能 (name) | 目录 | 何时使用 |")
    lines.append("|------|-------------|------|----------|")
    for s in skills:
        desc = s["desc"].replace("|", "/").replace("\n"," ")
        if len(desc) > 80: desc = desc[:80] + "…"
        lines.append(f"| {s['skill_id']} | `{s['name']}` | `{s['dir']}` | {desc} |")
    lines.append("")
    lines.append("## 组合使用")
    lines.append("")
    lines.append("- 技能按需独立加载，agent 根据任务自动选择。")
    lines.append("- 同领域内多个技能可串联（如先调研→再设计→再评估）。")
    lines.append("- 跨领域组合见顶层 `catalog.md`。")
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("*符合 [kealin-skills v2 包规范](../../docs/SKILL-PACKAGE-SPEC.md)*")
    return "\n".join(lines)

def main():
    os.environ.setdefault("PYTHONIOENCODING","utf-8")
    for domain_dir in sorted(ROOT.iterdir()):
        if not domain_dir.is_dir(): continue
        readme = domain_dir / "README.md"
        content = gen_domain_readme(domain_dir)
        readme.write_text(content, encoding="utf-8")
        print(f"生成 {readme.relative_to(ROOT.parent)}")
    print("完成")

if __name__ == "__main__":
    main()