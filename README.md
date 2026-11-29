# Agent Engineering & Research Journey (2026–2027)

> 系统性构建现代 LLM Agent **工程落地 + 算法研究** 能力：从零框架原生 Tool-Calling 循环、上下文工程、MCP 与 Docker 代码沙箱，到模型推理部署、SFT/GRPO 后训练与自动化评测体系。

---

## 📌 项目定位与路线概览

| 阶段 | 时间 | 核心主题 | 当前状态 |
| :--- | :--- | :--- | :---: |
| **Week 1** | 2026.11 | 异步 LLM 客户端（流式 TTFT / 退避重试 / 并发）+ 零框架 4 工具原生 ReAct Agent + `pytest` + Docker 沙箱基线 | ✅ 已完成 |
| **Week 2** | 2026.12 | 通用 `AgentLoop`（Pydantic 结构化输出）+ 手写 PyTorch Multi-Head Attention + 精读 *ReAct / Reflexion* | ⏳ 即将开始 |
| **Week 3** | 2026.12 | Context Engineering（上下文监控、摘要压缩、持久化 Memory）+ KV-Cache / RoPE / Top-p 手写 | ⬜ 计划中 |
| **Week 4** | 2026.12 | 自定义 MCP Server + Docker 安全代码执行沙箱 + 精读 *SWE-agent* | ⬜ 计划中 |
| **Week 5** | 2026.12 | Agentic RAG（混合检索 + Rerank）+ LangGraph 状态图与断点恢复 | ⬜ 计划中 |
| **Week 6–9** | 2027.01 | vLLM / SGLang 部署压测 + LoRA SFT + GRPO 最小实验 + Langfuse Tracing & 自动化 Eval | ⬜ 计划中 |
| **Week 10–17** | 2027.02–03 | 双旗舰开源项目攻坚（含定量消融对比表与 Bad Case 拆解） | ⬜ 计划中 |

完整学习规划见：[Agent实习学习路线与精细计划.md](./Agent实习学习路线与精细计划.md)｜进度追踪见：[学习进度与每周打卡表.md](./学习进度与每周打卡表.md)

---

## 🚀 已完成实战模块

### [Week 1：异步 LLM 客户端 & 零框架原生多步 Agent](./week01/README.md)
- **异步客户端 (`week01/01_async_llm_client.py`)**
  - 实现非流式 Token 统计、流式输出（实测 `TTFT = 0.30s`）、临时异常分类的**指数退避 + 随机抖动**重试机制
  - `asyncio.gather` 3 路并发实测：总耗时 `0.77s` vs 串行 `1.98s`（**提速 ~2.6x**）
- **零框架多步 Tool-Calling Agent (`week01/02_native_tool_agent.py`)**
  - 纯原生 OpenAI 兼容协议手写多步 ReAct 循环，内置 4 个本地工具：`list_files`、`read_text_file`、`calculate`、`search_in_file`
  - 验证单轮 **Parallel Tool Calling**、**4 步错误自修复闭环**与最大步数熔断
  - 纵深安全防御：工具层使用 `ast.parse(..., mode="eval")` 白名单防代码注入 + `_safe_resolve()` 路径防穿越
- **自动化单测 (`week01/test_agent_tools.py`)**
  - `pytest -v`：**`4 passed in 1.14s`**（0 API 费用覆盖正常运算、AST 注入拦截、路径穿越拦截与全文检索）

---

## 📚 经典论文与工程博客精读

- [01. Building Effective Agents — Anthropic Engineering](./notes/papers/01_building_effective_agents.md)（Workflow 五大模式 / Autonomous Agent 选型 / ACI 接口工程）
- [02. LLM Powered Autonomous Agents — Lilian Weng](./notes/papers/02_lilian_weng_agents.md)（Planning / Memory / Tool Use 三大支柱与 2026 演进视角）

---

## 📂 仓库目录结构

```text
.
├── README.md                           # 仓库总览（本文件）
├── 00_学习总看板.md                    # Obsidian 个人总看板（双链 MOC）
├── Agent实习学习路线与精细计划.md       # 6 个月详细路线与项目蓝图
├── 学习进度与每周打卡表.md              # 每周进度与指标追踪
├── notes/
│   ├── daily/                          # 每日实战复盘与数据记录
│   └── papers/                         # 经典论文与工程博客精读笔记
└── week01/                             # Week 1 实战代码、单测与独立 README
```
