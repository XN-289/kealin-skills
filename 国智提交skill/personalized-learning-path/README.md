# skill1 参赛提交包

## 项目名称

AI个性化学习路径设计（personalized-learning-path）

## 提交物清单

- `SKILL.md`：必交 skill 主文件，已按 Codex skill 结构补齐 frontmatter、触发描述、工作流、输出模板和质量检查。
- `scripts/generate_learning_path.py`：项目源码，一个无需第三方依赖的路径生成演示器。
- `examples/`：示例输入和可生成的学习路径样例。
- `showcase/`：展示材料，包括比赛介绍、路演 PPT 大纲和流程可视化 SVG。

## 快速运行

在本目录执行：

```powershell
python .\scripts\generate_learning_path.py .\examples\python_data_analysis.json --format markdown
python .\scripts\generate_learning_path.py .\examples\primary_english_words.json --format json
```

## 亮点

1. 从“通用学习计划”升级为“诊断驱动的自适应路径”。
2. 把学习科学原则转成可执行流程：诊断、知识图谱、掌握度、间隔复习、动态难度。
3. 提供可运行源码，便于评委验证 skill 的工程化潜力。
4. 展示材料完整，可直接用于提交说明或路演。
