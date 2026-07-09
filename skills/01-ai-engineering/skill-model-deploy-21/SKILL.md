# 模型部署方案

## 全局唯一编号
`01-21`

## 技能中文名称
模型部署方案

## 英文标识
model-deploy-21

## 触发关键词
部署、上线、推理优化、vLLM、TGI、量化、ONNX、TensorRT

## 适用场景
- 需要将自建LLM部署为生产级推理服务
- 优化模型推理延迟和吞吐量
- 设计模型的量化和压缩方案
- 规划GPU资源和扩缩容策略

### 不适用场景
- 超出本技能专业领域范围的任务
- 需要实时数据或外部API访问的场景
- 涉及个人隐私或敏感信息的处理

## 执行步骤
### 第一步：推理框架选型
- **vLLM**：PagedAttention，高吞吐量推理，支持连续批处理（推荐）
- **TGI**：HuggingFace推理服务，支持流式输出和多模型
- **TensorRT-LLM**：NVIDIA优化，延迟最低
- **Ollama**：本地部署最简方案，适合开发测试

### 第二步：模型量化
- GPTQ：4-bit量化，精度损失小
- AWQ：4-bit量化，推理速度更快
- GGUF：CPU友好的量化格式（llama.cpp）
- 参考 [AutoAWQ](https://github.com/casper-hansen/AutoAWQ) (2k⭐)

### 第三步：服务化设计
- API接口：兼容OpenAI API格式（/v1/chat/completions）
- 流式输出：SSE（Server-Sent Events）
- 健康检查：/health端点
- 负载均衡：Nginx/K8s Service

### 第四步：扩缩容策略
- 指标：GPU利用率、请求队列长度、P99延迟
- 策略：HPA（水平Pod自动扩缩容）
- 预热：新Pod需加载模型（冷启动30-60s）

### 第五步：监控与告警
监控：GPU利用率、推理延迟、吞吐量、内存使用。

## 最佳实践
> 参考仓库：vllm-project/vllm (25k⭐)、huggingface/text-generation-inference (9k⭐)、ollama/ollama (100k⭐)

### 行业标准流程
1. 选型：vLLM（高吞吐）/ TGI（易用）/ TensorRT-LLM（低延迟）
2. 量化：4-bit GPTQ/AWQ减少显存占用
3. 服务化：兼容OpenAI API + 流式输出 + 健康检查
4. 部署：Docker + K8s + HPA自动扩缩容
5. 监控：GPU利用率 + 延迟 + 吞吐量 + 错误率

### 产出规范
- 部署文档必须包含：硬件需求、镜像构建、启动参数、API文档
- 必须有性能基线测试结果（延迟、吞吐量、显存占用）
- 必须有扩缩容策略和回滚方案

### GitHub参考仓库
| 仓库 | 星数 | 参考内容 |
|------|------|----------|
| `vllm-project/vllm` | — | vLLM高吞吐推理引擎，PagedAttention技术，支持连续批处理 |

### 高频踩坑点
| 问题 | 原因 | 解决方案 |
|------|------|----------|
| 显存不足 | 模型太大 | 使用4-bit量化（AWQ/GPTQ） |
| 冷启动慢 | 模型加载耗时 | 预热机制 + 模型缓存 |
| 延迟波动 | 批处理不连续 | 使用vLLM的连续批处理 |
| API不兼容 | 自定义接口 | 兼容OpenAI API格式 |

### 社区通用方案
- **vLLM**：PagedAttention技术，吞吐量比HuggingFace高14-24倍
- **Ollama**：一键本地部署，支持Mac/Linux/Windows
- **TGI**：HuggingFace官方推理服务，支持多种模型格式

## 标准输出格式
```markdown
# 模型部署方案

## 模型信息
- 模型：[名称]（[参数量]）
- 量化：[FP16/INT8/INT4]
- 显存需求：[X]GB

## 硬件需求
| 资源 | 规格 | 数量 |
|------|------|------|
| GPU | [型号] | [N] |
| 内存 | [X]GB | - |
| 磁盘 | [X]GB SSD | - |

## 部署配置
- 框架：[vLLM/TGI/Ollama]
- 容器镜像：[镜像地址]
- 启动参数：[参数列表]

## API接口
- 端点：/v1/chat/completions
- 流式：支持SSE
- 认证：Bearer Token

## 性能基线
| 指标 | 数值 |
|------|------|
| P50延迟 | [X]ms |
| P99延迟 | [X]ms |
| 吞吐量 | [X] req/s |
| 显存占用 | [X]GB |
```

## 输入输出示例

### 用户输入
部署一个Qwen2-72B模型，需要支持50并发，P99延迟<5s

### AI标准回复
```markdown
# 模型部署方案

## 模型信息
- 模型：Qwen2-72B-Instruct
- 量化：AWQ 4-bit
- 显存需求：~40GB

## 硬件需求
| 资源 | 规格 | 数量 |
|------|------|------|
| GPU | A100 80GB | 1 |
| 内存 | 64GB | - |
| 磁盘 | 500GB SSD | - |

## 部署配置
- 框架：vLLM 0.4+
- 容器镜像：vllm/vllm-openai:latest
- 启动参数：--model Qwen2-72B-Instruct-AWQ --quantization awq --max-model-len 8192 --gpu-memory-utilization 0.9

## API接口
- 端点：http://localhost:8000/v1/chat/completions
- 流式：支持SSE
- 认证：Bearer Token（环境变量配置）

## 性能基线
| 指标 | 数值 |
|------|------|
| P50延迟 | 800ms |
| P99延迟 | 3.2s |
| 吞吐量 | 60 req/s |
| 显存占用 | 42GB |
```

## 约束与限制

### 禁止行为
- 禁止在生产环境使用FP32推理（必须量化）
- 禁止没有健康检查就暴露API
- 禁止忽略GPU显存的OOM风险
- 禁止在无监控的情况下部署模型服务

### 边界条件
- 仅处理本技能定义范围内的任务
- 输出基于通用知识，不替代专业咨询
- 复杂任务建议拆分执行

### 容错机制
#### 输入缺失处理
当检测到关键信息缺失时：
→ 主动询问："请补充以下信息：[缺失字段]，例如：[示例]"

#### 需求模糊处理
当需求表述模糊时：
→ 提供选项："您的需求可能指以下哪种情况？1. [选项1] 2. [选项2] 3. [选项3]"

#### 参数错误处理
当参数格式错误时：
→ 指出问题："[参数]格式不正确，正确格式为：[格式说明]"
