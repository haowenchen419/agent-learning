# Week 1：异步 LLM 客户端 & 零框架原生多步 Tool-Calling Agent

> **目标**：不依赖 LangChain 等重型框架，从底层吃透大模型异步流式通信、容错重试、并发加速、原生 Function Calling 消息循环、安全边界（AST 白名单 & 路径防穿越）与 `pytest` 自动化测试。

---

## 目录结构

| 文件 | 说明 |
| :--- | :--- |
| `01_async_llm_client.py` | 基于 `AsyncOpenAI` 的异步客户端：非流式 Token 统计、流式输出与 **TTFT** 统计、**指数退避 + 随机抖动**重试、`asyncio.gather` 多路并发 |
| `02_native_tool_agent.py` | 零框架原生多步 ReAct / Tool-Calling Agent：内置 `list_files`、`read_text_file`、`calculate`（AST 白名单）、`search_in_file`（Markdown 全文检索）4 个工具，支持单轮并行工具调用、错误自修复与最大步数熔断 |
| `test_agent_tools.py` | `pytest` 自动化单元测试：覆盖正常运算、恶意代码注入拦截（`ValueError`）、路径穿越拦截（`PermissionError`）与关键词检索边界 |
| `.env.example` | OpenAI 兼容接口配置模板（支持 DeepSeek / Qwen / SiliconFlow 等） |

---

## 实测结果摘要

1. **异步客户端性能（`01_async_llm_client.py`）**
   - 流式输出：`TTFT = 0.30s`（对比非流式等待整段 `1.11s–2.00s` 体感显著改善）
   - 3 路并发对比：单路耗时分别为 `0.47s / 0.74s / 0.77s`（串行需 `1.98s`），`asyncio.gather` 并发总耗时仅 **`0.77s`**（提速 ~2.6x）
2. **原生多步 Agent 行为（`02_native_tool_agent.py`）**
   - **Parallel Tool Calling**：单轮同时触发 `search_in_file("TTFT")` 与 `search_in_file("GRPO")`，2 步汇总全库笔记
   - **错误自修复闭环**：故意请求不存在的文件名 → 捕获错误回传给模型 → 模型自主调用 `list_files(".")` 定位真实文件 → 重新读取并汇总（4 步完成）
   - **纵深安全防御**：模型层拒答 + 工具层 `ast.parse(..., mode="eval")` 白名单与 `_safe_resolve()` 工作区锁定
3. **单元测试（`pytest -v`）**
   - `4 passed in 1.14s`（0 API 费用回归验证）

---

## 快速运行

```powershell
# 1. 创建并激活 Python 3.12 虚拟环境
uv venv --python 3.12
.\.venv\Scripts\Activate.ps1
uv pip install -r requirements.txt

# 2. 配置 API Key
Copy-Item .env.example .env
# 编辑 .env 填入 LLM_BASE_URL / LLM_API_KEY / LLM_MODEL

# 3. 运行实验与单测
python 01_async_llm_client.py
python 02_native_tool_agent.py
pytest -v
```
