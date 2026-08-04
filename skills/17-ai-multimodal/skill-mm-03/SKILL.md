---
name: ai-browser-automation-agent
description: 用 LLM 驱动浏览器自动完成网页任务。当用户需要做浏览器自动化、网页操作 Agent、竞品价格监控、批量表单填写、网页数据采集、端到端测试，或提到浏览器自动化、网页操作Agent、数据采集、表单填写、browser-use、网页爬虫Agent时使用。覆盖 browser-use 配置、自定义工具、任务分解、错误重试、反爬应对。不负责纯静态 HTML 抓取（用 requests/BeautifulSoup 即可）或无界面的 API 对接。
license: MIT
metadata:
  domain: 17-ai-multimodal
  category: browser-agent
  skill_id: "17-03"
  version: "2.0"
  author: kealin
---

# AI 浏览器自动化 Agent

目标是让 LLM 像人一样操作浏览器完成多步任务。相比纯 DOM 选择器，视觉理解更接近人类操作方式、鲁棒性更强，但每一步 LLM 调用都有成本，必须控制调用次数并设计完善的失败恢复。

## 核心约束

1. **视觉优先**：优先用视觉理解定位元素，DOM 选择器做兜底；视觉对页面改版更鲁棒。
2. **低温度保稳定**：操作类任务 temperature 设 0.1，避免随机性导致点击错误元素。
3. **关键操作人工确认**：支付、提交、删除等不可逆动作必须有人工确认环节。
4. **反爬合规**：遵守 robots.txt，模拟人类行为（随机延迟、限频），不绕过付费墙或登录验证码。
5. **完备日志**：记录每步截图和操作，便于调试和审计。

## 执行步骤

### 1. 基础 browser-use 配置

```python
from langchain_openai import ChatOpenAI
from browser_use import Agent
import asyncio

async def run(task):
    agent = Agent(
        task=task,
        llm=ChatOpenAI(model="gpt-4o", temperature=0.1),
        max_actions_per_step=5,
        use_vision=True,
        save_conversation_path="./logs/agent.json",
    )
    return await agent.run(max_steps=50)

asyncio.run(run("打开京东，搜索机械键盘，按价格排序，提取前10个商品的名称和价格"))
```

### 2. 自定义工具（保存数据 / 截图通知 / 等待元素）

```python
from browser_use import Controller, ActionResult
from pydantic import BaseModel
import json

controller = Controller()

class SaveDataInput(BaseModel):
    data: dict
    filepath: str

@controller.action("Save structured data to JSON", param_model=SaveDataInput)
def save_data(p):
    with open(p.filepath, "w", encoding="utf-8") as f:
        json.dump(p.data, f, ensure_ascii=False, indent=2)
    return ActionResult(success=True, extracted_content="saved")
```

### 3. 任务分解

复杂目标先让 LLM 拆成步骤列表（打开站点、搜索、筛选、翻页、提取、保存），每步可独立验证、失败可重试，而不是一条长指令跑到底。（任务拆解表与不可逆动作确认清单见 `assets/browser-task-decomposition-template.md`）

### 4. 错误处理与重试

```python
class RobustAgent:
    def __init__(self, llm, max_retries=3):
        self.llm = llm
        self.max_retries = max_retries

    async def execute(self, task):
        for attempt in range(self.max_retries):
            try:
                agent = Agent(task=task, llm=self.llm, use_vision=True)
                result = await agent.run(max_steps=30)
                if result.is_done():
                    return success
            except Exception as e:
                err = str(e).lower()
                if "blocked" in err:
                    task = task + " slow down and mimic human behavior"
                await asyncio.sleep(2 ** attempt)
        return failed
```

### 5. 反爬与稳定性应对

- SPA 页面：操作前 wait_for_selector 等待 JS 渲染完成。
- 选择器失效：依赖视觉定位而非固定 XPath，定期维护选择器映射。
- 验证码：遇验证码转人工介入或专用识别服务，不要硬闯。

## 高频踩坑点

| 问题 | 原因 | 解决方案 |
|------|------|----------|
| Agent 反复点击错误元素 | temperature 过高或元素相似 | temperature 降到 0.1，提示词中加坐标或文字描述精确定位 |
| 成本远超预期 | 每步都调 GPT-4o vision | 缓存页面状态，简单步骤用 DOM 操作而非 LLM 决策 |
| 被 429 或封 IP | 请求频率过高 | 加随机延迟（1到3秒）、轮换 User-Agent、必要时用代理池 |
| 登录态丢失 | 每次新建会话 | 持久化 cookie 和 storage_state，复用已登录上下文 |
| 提交了错误数据 | 无确认环节 | 不可逆动作前调 confirm 工具或暂停等人工确认 |
| 网页改版后全失效 | 选择器写死 | 视觉优先加语义匹配，选择器只做兜底 |

## 输出格式

> 完整可复用模板见 `assets/browser-task-decomposition-template.md`，复制后按项目场景填充。

```json
{
  "task": "搜索京东机械键盘前10个结果",
  "status": "completed",
  "steps_executed": 8,
  "total_time_seconds": 45,
  "extracted_data": [{"name": "Keychron K2", "price": "458", "url": "https://example.com"}],
  "screenshots": ["./logs/step_1.png", "./logs/step_5.png"],
  "conversation_log": "./logs/agent.json",
  "cost": {"llm_calls": 12, "estimated_tokens": 15000, "estimated_usd": 0.15}
}
```

## 验收清单

- [ ] temperature 设为 0.1，视觉理解启用
- [ ] 关键操作（支付/提交/删除）有人工确认
- [ ] 有重试加指数退避加反爬降速策略
- [ ] 每步截图和操作日志已留存
- [ ] 遵守 robots.txt，未绕过付费墙或验证码