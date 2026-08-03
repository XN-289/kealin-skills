# MCP Server 开发模板

> 复制本模板替换 `<...>`。最易踩的坑：stdio 下 stdout 被业务日志污染。

## 工具/资源定义清单

```yaml
tools:
  - name: "<动词_名词>"
    description: "<做什么>。当<何时用>时使用。<边界>。"
    input_schema:              # JSON Schema
      type: object
      properties:
        "<param>": {type: string, description: "<含义>"}
      required: ["<param>"]
    timeout_ms: 10000          # 必设超时
resources:
  - name: "<名词>"
    description: "<提供什么数据>"
    uri: "<scheme://path>"
transport: stdio                # stdio | sse | http
```

## stdio 传输的铁律

```
stdout 是 MCP 协议通道，只能输出协议消息。
所有业务日志、调试 print、第三方库的输出，必须重定向到 stderr 或文件。
违反这条 = 客户端解析失败/连接崩溃，且极难排查。
```

Python 示例：
```python
import logging, sys
logging.basicConfig(stream=sys.stderr, level=logging.INFO)  # 不要用 stdout
# 第三方库若默认写 stdout，需重定向
```

## 错误处理（结构化，不抛裸异常）

```python
def handle_tool(params):
    try:
        validate(params)            # JSON Schema 校验
        result = do_work(params, timeout=10)
        return {"content": [{"type": "text", "text": str(result)}]}
    except TimeoutError:
        return {"isError": True, "content": [{"type":"text","text":"执行超时"}]}
    except ValidationError as e:
        return {"isError": True, "content": [{"type":"text","text": f"参数无效: {e}"}]}
    except Exception as e:
        return {"isError": True, "content": [{"type":"text","text": f"内部错误: {e}"}]}
```

## 启动与测试说明

```yaml
startup:
  install: "pip install mcp <其他依赖>"
  run: "python server.py"        # stdio 模式
  permissions:
    - file_read: "/data/..."      # 声明所需权限
    - network: outbound_https
testing:
  tool: "mcp inspector"           # 或真实客户端
  checklist:
    - 工具是否正确列出
    - 参数校验是否生效（传非法参数看是否结构化报错）
    - stdio 模式下 stdout 是否干净（抓 stdout 看有无业务日志）
    - 超时是否返回结构化错误而非卡死
```