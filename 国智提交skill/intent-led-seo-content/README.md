# 搜索意图驱动的 SEO 内容

本目录为“国智提交 skill”比赛的 `skill3` 参赛包。

- `SKILL.md`：必交技能文件，包含意图优先工作流、质量边界和输出模板。
- `scripts/check_content_brief.py`：无第三方依赖的 brief 检查器。
- `examples/`：一个合格 brief 和一个风险示例。
- `showcase/`：答辩文案、流程图、PPT 大纲与演示文稿。

运行演示：

```powershell
python scripts/check_content_brief.py examples/python_tutorial_brief.json
python scripts/check_content_brief.py examples/risky_brief.json
```

工具只检查已提供的数据结构与内容风险，不联网获取搜索量，不承诺关键词排名。
