#!/usr/bin/env python3
"""根据实际 SKILL.md 的 frontmatter 重新生成 catalog.md 全库总目录"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
FRONT_RE = re.compile(r"^---\s*\n(.*?)\n---", re.S)

DOMAIN_CN = {
    "01-ai-engineering": ("AI 工程开发", "Prompt·RAG·Agent·MCP"),
    "02-product-design": ("产品设计 & AI 求职", "PRD·原型·竞品·调研"),
    "03-content-media": ("内容创作 & 自媒体", "短视频·小红书·公众号"),
    "04-economy-academy": ("经济学学术研究", "统计·宏观·微观·计量"),
    "05-humanity-study": ("人文社科", "哲学·社会学·政治学"),
    "06-student-tools": ("通用学生学习工具", "笔记·导图·备考·论文"),
    "07-fitness-health": ("健身减脂 & 健康", "减脂·训练·饮食·睡眠"),
    "08-internet-pm": ("互联网产品经理", "需求·增长·商业化"),
    "09-ai-companion": ("AI 陪伴与角色扮演", "情感·人设·记忆·对话"),
    "10-ai-video": ("AI 视频创作", "脚本·生成·剪辑·分发"),
    "11-ai-coding": ("AI 编程助手", "生成·调试·重构·测试"),
    "12-ai-music": ("AI 音乐与音频", "作词·生成·混音·配音"),
    "13-ai-automation": ("AI 自动化工作流", "n8n·Dify·Coze·编排"),
    "14-ai-ecommerce": ("AI 电商营销", "选品·文案·投放·客服"),
    "15-ai-education": ("AI 教育学习", "学习路径·自适应·诊断"),
    "16-ai-legal": ("AI 法律与合规", "合同·法规·知产·合规"),
    "17-ai-multimodal": ("AI 多模态 & Agent", "视觉·音频·Agent 平台"),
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

def main():
    domains = []
    total = 0
    for d in sorted(SKILLS.iterdir()):
        if not d.is_dir(): continue
        skills = []
        for sd in sorted(d.glob("*/SKILL.md")):
            fm = parse_fm(sd.read_text(encoding="utf-8"))
            t = sd.read_text(encoding="utf-8")
            sid_m = re.search(r'skill_id:\s*"([^"]+)"', t)
            skills.append({
                "sid": sid_m.group(1) if sid_m else "",
                "name": fm.get("name", sd.parent.name),
                "dir": sd.parent.name,
                "desc": fm.get("description",""),
            })
        skills.sort(key=lambda x: x["sid"])
        domains.append((d.name, skills))
        total += len(skills)

    lines = []
    lines.append("# 全技能总目录（v2）")
    lines.append("")
    lines.append(f"> 共计 **{total}** 项技能，覆盖 **{len(domains)}** 大领域。")
    lines.append(f"> 每个技能是符合 [Agent Skills 规范](docs/SKILL-PACKAGE-SPEC.md) 的自包含包（YAML frontmatter + examples/）。")
    lines.append("")
    lines.append("## 领域总览")
    lines.append("")
    lines.append("| 领域 | 名称 | 技能数 | 目录 |")
    lines.append("|------|------|--------|------|")
    for dname, skills in domains:
        cn, sub = DOMAIN_CN.get(dname, (dname, ""))
        lines.append(f"| {dname} | {cn}（{sub}） | {len(skills)} | `skills/{dname}/` |")
    lines.append(f"| **合计** | | **{total}** | |")
    lines.append("")
    lines.append("## 跨领域推荐组合")
    lines.append("")
    lines.append("- **AI 应用开发**：`rag-foundation` → `agent-architecture-design` → `llm-application-architecture` → `model-deployment-strategy`")
    lines.append("- **内容创作闭环**：`topic-selection` → `short-video-script` → `xiaohongshu-copywriting` → `content-audit`")
    lines.append("- **电商运营**：`product-selection-analysis` → `product-copywriting` → `ad-optimization` → `review-analysis-management`")
    lines.append("- **产品 0→1**：`user-research` → `prd-writing` → `prototype-design` → `ab-testing` → `data-metric-system`")
    lines.append("- **求职链路**：`career-planning` → `resume-writing` → `interview-prep`")
    lines.append("- **学术研究**：`literature-review` → `econometric-methods` → `economics-paper-writing` → `thesis-defense`")
    lines.append("")
    lines.append("---")
    lines.append("")
    for dname, skills in domains:
        cn, _ = DOMAIN_CN.get(dname, (dname, ""))
        lines.append(f"## {dname} · {cn}（{len(skills)} 项）")
        lines.append("")
        lines.append(f"> 领域详情见 [`skills/{dname}/README.md`](skills/{dname}/README.md)")
        lines.append("")
        lines.append("| 编号 | name | 目录 | 何时使用 |")
        lines.append("|------|------|------|----------|")
        for s in skills:
            desc = s["desc"].replace("|","/").replace("\n"," ")
            if len(desc) > 90: desc = desc[:90] + "…"
            lines.append(f"| {s['sid']} | `{s['name']}` | `{s['dir']}` | {desc} |")
        lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("*本目录由 `scripts/gen_catalog.py` 自动生成，基于各 SKILL.md 的 frontmatter。*")
    (ROOT / "catalog.md").write_text("\n".join(lines), encoding="utf-8")
    print(f"生成 catalog.md：{total} 个技能，{len(domains)} 个领域")

if __name__ == "__main__":
    main()