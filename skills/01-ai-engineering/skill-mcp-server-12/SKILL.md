# SKILL.md

---

## 全局唯一编号

`01-12`

## 技能中文名称

MCP服务器开发

## 英文标识

mcp-server-12

## 触发关键词

MCP、服务器开发、工具协议、stdio、SSE、MCP Server

> 规则：3-8个关键词，覆盖核心使用场景，用于快速唤醒该技能

## 适用场景

面向需要开发MCP（Model Context Protocol）服务器的用户，提供从协议理解、工具定义、服务器实现到测试调试的完整开发指导。

### 典型用户画像
- AI应用开发者：需要为Agent提供标准化的工具接入
- 后端开发者：需要将现有API封装为MCP工具
- 平台架构师：需要构建MCP工具生态

### 不适用场景
- 设计Agent工具链编排：建议使用`skill-agent-tool-05`
- 设计RESTful API：建议使用`skill-api-design-11`
- 设计Agent整体架构：建议使用`skill-agent-design-04`

## 核心执行逻辑

### 第一步：协议理解与环境搭建
理解MCP协议规范（Tools、Resources、Prompts三大原语），搭建开发环境（Python/TypeScript SDK）。

### 第二步：工具定义与实现
使用MCP SDK定义工具（name、description、inputSchema），实现工具的业务逻辑。

### 第三步：服务器启动与传输
配置传输方式（stdio用于本地、SSE用于远程），实现服务器的启动和生命周期管理。

### 第四步：测试与调试
使用MCP Inspector或Claude Desktop进行工具调用测试，验证输入输出格式。

### 流程图
```
协议理解 → 环境搭建 → 工具定义 → 业务实现 → 传输配置 → 服务器启动 → 测试调试
```

## 领域行业最佳实践

> 本板块内容基于GitHub开源仓库调研，参考了modelcontextprotocol/python-sdk、modelcontextprotocol/typescript-sdk等项目的最佳实践。

### 行业标准流程
1. 工具定义：description需清晰描述功能，inputSchema使用严格JSON Schema
2. 错误处理：使用MCP标准错误码，返回有意义的错误信息
3. 传输选择：本地工具用stdio，远程服务用SSE
4. 安全性：验证输入参数，限制工具权限

### 产出规范
- MCP服务器代码必须包含：工具定义、业务逻辑、错误处理、启动入口
- 提供README说明安装和使用方法
- 提供测试用例

### GitHub参考仓库
| 仓库 | 星数 | 参考内容 |
|------|------|----------|
| `modelcontextprotocol/modelcontextprotocol` | 8.55k⭐ | MCP协议官方规范，包含协议定义、SDK和示例实现 |

### 高频踩坑点
| 问题 | 原因 | 解决方案 |
|------|------|----------|
| 工具不被识别 | inputSchema格式错误 | 使用标准JSON Schema格式 |
| stdio通信失败 | 输出了非JSON内容 | 确保stdout只输出MCP消息 |
| SSE连接断开 | 未处理心跳 | 实现SSE心跳保活机制 |

### 社区通用方案
- **方案A**：Python MCP SDK（适用Python开发者）
- **方案B**：TypeScript MCP SDK（适用Node.js开发者）

### 开源参考说明
本技能核心流程参考了modelcontextprotocol/python-sdk的MCP实现，结合modelcontextprotocol/typescript-sdk的协议规范进行了优化。

## 标准输出格式

```python
# MCP服务器示例

from mcp.server import Server
from mcp.types import Tool, TextContent

app = Server("{{server-name}}")

@app.tool()
async def {{tool_name}}({{params}}) -> list[TextContent]:
    """{{工具描述}}"""
    # 业务逻辑
    result = {{处理逻辑}}
    return [TextContent(type="text", text=result)]

if __name__ == "__main__":
    import asyncio
    from mcp.server.stdio import stdio_server

    async def main():
        async with stdio_server() as (read, write):
            await app.run(read, write, app.create_initialization_options())

    asyncio.run(main())
```

## 输入输出示例

### 用户输入
```
帮我开发一个MCP服务器，提供天气查询工具，输入城市名返回天气信息。
```

### AI标准回复
```python
# weather_mcp_server.py

from mcp.server import Server
from mcp.types import Tool, TextContent
import httpx

app = Server("weather-server")

@app.tool()
async def get_weather(city: str) -> list[TextContent]:
    """查询指定城市的当前天气信息

    Args:
        city: 城市名称，如"北京"、"上海"
    """
    async with httpx.AsyncClient() as client:
        response = await client.get(
            f"https://api.weather.com/v1/current?q={city}"
        )
        data = response.json()

    result = f"城市：{city}\n温度：{data['temp']}°C\n天气：{data['condition']}\n湿度：{data['humidity']}%"
    return [TextContent(type="text", text=result)]

if __name__ == "__main__":
    import asyncio
    from mcp.server.stdio import stdio_server

    async def main():
        async with stdio_server() as (read, write):
            await app.run(read, write, app.create_initialization_options())

    asyncio.run(main())
```

**安装与使用：**
```bash
pip install mcp httpx
python weather_mcp_server.py
```

## 约束与限制

### 禁止行为
- 禁止在工具中硬编码API密钥（使用环境变量）
- 禁止在stdio模式下输出非MCP协议内容
- 禁止工具执行破坏性操作（如删除文件）而无确认机制

### 边界条件
- 单个工具执行超时建议不超过30秒
- 工具返回结果大小建议不超过1MB

### 容错机制

#### 输入缺失处理
```
当检测到工具功能描述缺失时：
→ 回复："请补充工具的功能描述和输入参数，例如：'查询天气工具，输入城市名，输出天气信息'"
```

#### 需求模糊处理
```
当需求表述模糊时：
→ 提供选项："您需要的传输方式是？
1. stdio（本地调用，推荐）
2. SSE（远程调用，需要HTTP服务）"
```

#### 参数错误处理
```
当inputSchema格式错误时：
→ 回复："工具{{工具名}}的inputSchema格式不正确，需使用标准JSON Schema格式定义参数"
```
