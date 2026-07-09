# 使用说明

## 一、快速上手

### 1.1 浏览技能
1. 打开 [catalog.md](catalog.md) 查看全部105项技能总目录
2. 按领域分类或关键词检索找到目标技能
3. 点击存储路径进入对应SKILL.md文件

### 1.2 使用技能
1. 复制SKILL.md的完整内容
2. 粘贴到你的AI助手对话框（Claude、GPT、Gemini等）
3. 根据【适用场景】确认是否匹配你的需求
4. 按照【输入输出示例】格式提供你的具体需求
5. AI将按照【标准输出格式】返回结果

### 1.3 示例操作

**目标**：使用「01-01 Prompt工程基础模板设计」技能

**步骤**：
1. 打开 `skills/01-ai-engineering/skill-prompt-engineering-01/SKILL.md`
2. 复制全文内容
3. 在AI对话框中粘贴，然后输入：

```
请为一个AI客服助手设计System Prompt，处理电商退换货咨询。
```

4. AI将按照标准格式输出完整的System Prompt

---

## 二、分类归档方法

### 2.1 仓库目录结构
```
kealin-skills/
├── README.md                    # 项目介绍
├── catalog.md                   # 技能总目录
├── global-rules.md              # 全局规范
├── USAGE.md                     # 本使用说明
├── templates/
│   └── SKILL-TEMPLATE.md        # 技能模板
└── skills/
    ├── 01-ai-engineering/       # 22个技能
    ├── 02-product-design/       # 18个技能
    ├── 03-content-media/        # 20个技能
    ├── 04-economy-academy/      # 15个技能
    ├── 05-humanity-study/       # 15个技能
    ├── 06-student-tools/        # 10个技能
    └── 07-fitness-health/       # 5个技能
```

### 2.2 单技能文件夹命名规则
```
skill-{英文标识}-{二级编号}/
└── SKILL.md
```

示例：
- `skill-prompt-engineering-01/SKILL.md`
- `skill-rag-basic-02/SKILL.md`
- `skill-prd-write-01/SKILL.md`

---

## 三、上传GitHub方法

### 3.1 初始化仓库
```bash
# 克隆或下载本仓库
git clone https://github.com/your-username/kealin-skills.git
cd kealin-skills

# 或者本地初始化
git init
git add .
git commit -m "Initial commit: 105 skills across 7 domains"
git remote add origin https://github.com/your-username/kealin-skills.git
git push -u origin main
```

### 3.2 目录结构验证
上传前确认以下文件存在：
```bash
# 检查根目录文件
ls README.md catalog.md global-rules.md USAGE.md

# 检查模板
ls templates/SKILL-TEMPLATE.md

# 检查技能数量
find skills -name "SKILL.md" | wc -l
# 应输出：105
```

### 3.3 Git忽略文件
创建 `.gitignore`：
```
# 生成脚本（可选保留）
generate-skills.js

# 系统文件
.DS_Store
Thumbs.db

# 编辑器配置
.vscode/
.idea/
```

---

## 四、对外分享使用

### 4.1 分享方式
- **直接分享仓库链接**：用户可在线浏览所有技能
- **单技能分享**：分享单个SKILL.md文件链接
- **Fork使用**：用户Fork后可自由修改定制

### 4.2 使用场景
- **个人学习**：按需查阅技能，提升AI使用效率
- **团队协作**：统一团队的AI使用规范和模板
- **教学参考**：作为AI提示词工程的教学案例
- **开源贡献**：提交PR完善或新增技能

### 4.3 引用说明
使用本技能库时，建议标注来源：
```
技能来源：kealin-skills - 万能个人开源多领域Skill系统
GitHub: https://github.com/your-username/kealin-skills
```

---

## 五、新增技能流程

### 5.1 开源调研（强制前置）
在设计新技能前，必须完成以下调研：

1. **检索GitHub高星仓库**
   - 搜索该领域的权威Skill/Prompt仓库
   - 参考 anthropics/skills、ComposioHQ/awesome-claude-skills 等基准库

2. **提取核心信息**
   - 社区高频需求：用户最常遇到的痛点
   - 成熟实现方案：开源项目中的通用流程
   - 最佳实践与避坑清单：行业标准、常见错误

3. **调研输出**
   - 记录参考仓库名称和具体模块
   - 提炼可复用的流程和模板
   - 标注社区已验证的缺陷设计

### 5.2 技能编写
1. 复制 [templates/SKILL-TEMPLATE.md](templates/SKILL-TEMPLATE.md) 模板
2. 填写9大固定字段：
   - 全局唯一编号
   - 技能中文名称 + 英文标识
   - 触发关键词（3-8个）
   - 适用场景
   - 核心执行逻辑
   - 领域行业最佳实践（融入调研结论）
   - 标准输出格式
   - 输入输出示例
   - 约束与限制

3. 遵循 [global-rules.md](global-rules.md) 中的质量检查清单

### 5.3 归档入库
1. 将SKILL.md放入对应领域文件夹
2. 文件夹命名：`skill-{英文标识}-{编号}/`
3. 更新 [catalog.md](catalog.md) 总目录
4. 更新 [README.md](README.md) 技能数量统计
5. 提交PR或直接Push

### 5.4 编号规则
- 领域编号：01-07（固定）
- 技能编号：01-99（该领域内递增）
- 全局唯一ID格式：`{领域编号}-{技能编号}`
- 示例：`01-23` 表示AI工程领域第23项技能

---

## 六、常见问题

### Q1: 技能在哪个AI平台上使用？
A: 本技能库设计为通用格式，适用于Claude、GPT、Gemini、通义千问等主流AI助手。复制SKILL.md内容到对话框即可使用。

### Q2: 如何根据自己的需求定制技能？
A: Fork本仓库后，可自由修改SKILL.md内容。建议保留原有结构，仅调整具体内容。

### Q3: 技能之间可以组合使用吗？
A: 可以。技能设计为原子化，可独立使用，也可根据需求组合调用。例如先用「选题策划」确定方向，再用「短视频脚本撰写」创作内容。

### Q4: 如何反馈问题或建议？
A: 通过GitHub Issues提交问题或建议，欢迎提交PR贡献新技能。

### Q5: 技能数量会更新吗？
A: 会。按照global-rules.md中的版本管理规范，持续迭代更新。每次更新会在README.md中记录变更。

---

## 七、质量保证

### 7.1 技能质量检查清单
每项技能发布前已通过以下检查：
- [x] 编号全局唯一，格式正确
- [x] 中文名称 + 英文标识完整
- [x] 触发关键词3-8个
- [x] 适用场景清晰界定
- [x] 核心逻辑分步拆解
- [x] 最佳实践包含GitHub调研结论
- [x] 输出格式有固定模板
- [x] 输入输出示例完整
- [x] 约束与限制明确
- [x] 容错机制覆盖三种异常

### 7.2 开源调研覆盖
本技能库参考了14个GitHub开源仓库，覆盖AI工程、内容创作、经济学、健身健康等领域。详见 [README.md](README.md) 开源调研参考仓库清单。
