# Week 1 每日精细执行指南（环境基线 + 原生 Tool-Calling Agent）

> **本周目标**：配齐现代 Python/Git/API 开发环境，吃透 Anthropic *Building Effective Agents* 的核心心智，**不借助任何重型框架**，亲手写出第一个支持多步工具调用的原生 Python Agent 并推送到 GitHub。  
> **预计投入**：18–20 小时（周一至周五每天 2–2.5h，周末每天 4–5h）。  
> **当前本机环境体检结果**：已安装 `Python 3.14.3`、`Git 2.54`；`uv` 与 `Docker` 尚未安装（`conda 4.5` 版本较旧，建议直接切换到现代极速包管理器 `uv`，并用 `uv` 创建稳定的 **Python 3.12** 虚拟环境，避免后续装 AI/ML 库出现 3.14 兼容问题）。

---

## Day 1（2h）：现代 Python 环境与 Git 仓库初始化

### 任务清单
1. **安装 `uv` 并创建本项目 Python 3.12 虚拟环境**（在 PowerShell 中逐行执行）：
   ```powershell
   # 1. 安装 uv（Windows PowerShell 官方命令）
   powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
   # 重开终端验证
   uv --version

   # 2. 进入 week01 目录，用 uv 创建 Python 3.12 虚拟环境并安装依赖
   cd "c:\Users\Administrator\Documents\研一\agent学习\week01"
   uv venv --python 3.12
   .\.venv\Scripts\Activate.ps1
   uv pip install -r requirements.txt
   ```
2. **准备大模型 API Key（任选其一，均兼容 OpenAI SDK）**：
   - 推荐国内高性价比：**DeepSeek**（`https://api.deepseek.com`）、**阿里云百炼 Qwen**（`https://dashscope.aliyuncs.com/compatible-mode/v1`）、或 **硅基流动 SiliconFlow**（`https://api.siliconflow.cn/v1`）。
   - 复制 `.env.example` 为 `.env`，填入你的 `LLM_BASE_URL`、`LLM_API_KEY`、`LLM_MODEL`。
3. **初始化本地 Git 仓库**：
   ```powershell
   cd "c:\Users\Administrator\Documents\研一\agent学习"
   git init
   git status   # 确认 .env 和 .venv 已被 .gitignore 忽略！
   ```
4. **算法热身（30 min）**：LeetCode `1. 两数之和`、`49. 字母异位词分组`（建立每天刷题习惯）。

### 今日验收标准
- [ ] `uv` 可正常使用，`.venv` 中 `python --version` 显示 `3.12.x`。
- [ ] `git status` 中看不到 `.env` 文件（防止密钥泄露）。

---

## Day 2（2–2.5h）：建立正确心智——精读 *Building Effective Agents*

### 任务清单
1. **精读 Anthropic 必读工程文**：搜索并完整阅读 *Building Effective Agents*（Anthropic Engineering Blog）。
2. **写一篇结构化笔记**：复制 [论文精读笔记模板.md](file:///c:/Users/Administrator/Documents/%E7%A0%94%E4%B8%80/agent%E5%AD%A6%E4%B9%A0/notes/papers/%E8%AE%BA%E6%96%87%E7%B2%BE%E8%AF%BB%E7%AC%94%E8%AE%B0%E6%A8%A1%E6%9D%BF.md)，在 `notes/papers/` 下新建 `01_building_effective_agents.md`，重点回答以下 4 个问题：
   - **Workflow** 与 **Agent** 的本质区别是什么？什么时候优先用 Workflow？
   - 5 种常见 Workflow 模式（Prompt Chaining / Routing / Parallelization / Orchestrator-Workers / Evaluator-Optimizer）各自适合什么场景？
   - 为什么 Anthropic 强调先用原生 API 而不是一上来就套重型框架？
   - 什么是 **ACI（Agent-Computer Interface）**？为什么工具文档设计比 Prompt 雕花更重要？
3. **跑通第一个脚本**：运行 `python 01_async_llm_client.py`，确认 API 正常返回。
4. **算法刷题（30 min）**：LeetCode `128. 最长连续序列`、`283. 移动零`。

### 今日验收标准
- [ ] 产出 `notes/papers/01_building_effective_agents.md`。
- [ ] `01_async_llm_client.py` 成功调通 API 并打印响应与 Token 消耗。

---

## Day 3（2–2.5h）：Python 异步工程化 + 完善 LLM 客户端

### 任务清单
1. **攻克 `01_async_llm_client.py` 中的 3 个进阶 TODO**：
   - **TODO 1**：实现 **流式输出（Streaming）** 并准确统计 **TTFT（首字延迟）** 和总耗时。
   - **TODO 2**：实现 **指数退避重试（Exponential Backoff）**，针对网络超时/429 限流自动重试（最多 3 次）。
   - **TODO 3**：支持 `asyncio.gather` 并发同时发起 3 个请求，对比串行与并发耗时。
2. **理解核心工程语法**：彻底搞懂 `async/await`、`pydantic.BaseModel` 数据校验、类型注解 `typing`。
3. **算法刷题（30 min）**：LeetCode `11. 盛最多水的容器`、`15. 三数之和`。

### 今日验收标准
- [ ] 完成了 `01_async_llm_client.py` 全部 3 个 TODO，并发测试明显快于串行。

---

## Day 4（2.5h）：吃透 Function Calling 协议与工具定义

### 任务清单
1. **理解 OpenAI 兼容 Tool Calling 底层消息流**：
   - `user` 提问 → `assistant` 返回 `tool_calls`（含 `id`, `function.name`, `function.arguments`）→ 本地执行对应 Python 函数 → 构造 `role="tool"`, `tool_call_id=...`, `content=...` 追加进 `messages` → 再次请求模型 → 直到模型不再返回 `tool_calls`，输出最终答案。
2. **阅读 `02_native_tool_agent.py` 骨架代码**：
   - 看懂如何用 JSON Schema 描述工具参数（为什么参数描述和类型约束越清晰，模型调用越准？）。
   - 看懂安全边界：`read_text_file` 为什么要限制路径不能跳出工作区（防止路径穿越漏洞）？
3. **算法刷题（30 min）**：LeetCode `3. 无重复字符的最长子串`。

### 今日验收标准
- [ ] 能用白板/草稿纸不看文档画出多轮 Tool Calling 的 `messages` 数组结构变化。

---

## Day 5（2.5h）：手搓原生 Agent Loop（核心实操！）

### 任务清单
1. **独立补全 `02_native_tool_agent.py` 中的核心 `run_agent_loop()` 函数**，实现：
   - 多轮循环（设置 `max_steps=8` 防止死循环烧干 Token）。
   - 解析模型返回的所有 `tool_calls`（注意：模型可能在同一轮并行请求调用多个工具！）。
   - **错误自修复机制**：如果模型传入了非法 JSON 或工具执行报错，不要让程序崩溃，而是把错误信息封装成 `role="tool"` 的结果喂回模型，观察模型能否自己纠错重试。
   - 完整打印每一步的轨迹日志（Step 编号、调用的工具名与参数、工具返回预览、最终累计 Token 消耗）。
2. **设计 3 个测试用例验证你的 Agent**：
   - 单步调用：`"帮我看看当前目录里有哪些文件？"`
   - 多步串联：`"读取学习进度与每周打卡表.md，告诉我 Phase 1 一共有几周，并计算 20 * 4.5 + 15 的值"`
   - 报错自修复测试：故意问一个不存在的文件，看 Agent 是否会先 `list_files` 找真实文件名再读取。
3. **算法刷题（30 min）**：LeetCode `438. 找到字符串中所有字母异位词`。

### 今日验收标准
- [ ] `02_native_tool_agent.py` 成功通过上述 3 个多步/容错测试，没有任何第三方 Agent 框架依赖。

---

## Day 6（周末 4–5h）：阅读经典综述 + Docker 基础环境搭建

### 任务清单
1. **精读 Lilian Weng 经典博文**：*LLM Powered Autonomous Agents*，记下 Planning / Memory / Tool Use 三大支柱笔记（存到 `notes/papers/02_lilian_weng_agents.md`）。
2. **安装 Docker Desktop（为 Week 4 安全代码沙箱铺路）**：
   - 在 Windows 开启 WSL2 并安装 Docker Desktop，运行 `docker run hello-world` 和 `docker run --rm python:3.12-slim python -c "print('sandbox ok')"` 验证成功。
3. **给你的 Week 1 Agent 做一个小扩展**：
   - 新增第 4 个工具（例如：`search_in_files` 按关键词搜索本目录 Markdown 内容），并写 2 个 `pytest` 单元测试验证工具函数本身的边界情况。

### 今日验收标准
- [ ] Docker 可在 Windows 正常运行 `python:3.12-slim` 容器。
- [ ] `02_native_tool_agent.py` 拥有 4 个稳定工具 + 基础单测。

---

## Day 7（周末 3–4h）：GitHub 整理、代码 Review 与周复盘

### 任务清单
1. **代码规范化与开源提交**：
   - 在 GitHub 创建你的个人学习仓库（如 `agent-engineering-journey`），为 `week01/` 写一份清晰的 `README.md`（说明架构流程、运行方式、实测对话轨迹截图/日志）。
   - 使用清晰的 Commit Message 提交本周代码并 Push 到 GitHub。
2. **找我做一次 Code Review**：把你写好的 `01_async_llm_client.py` 和 `02_native_tool_agent.py` 让我帮你逐行点评，模拟面试官提问！
3. **更新打卡表**：在 [学习进度与每周打卡表.md](file:///c:/Users/Administrator/Documents/%E7%A0%94%E4%B8%80/agent%E5%AD%A6%E4%B9%A0/%E5%AD%A6%E4%B9%A0%E8%BF%9B%E5%BA%A6%E4%B8%8E%E6%AF%8F%E5%91%A8%E6%89%93%E5%8D%A1%E8%A1%A8.md) 勾选 W1 任务并填写本周复盘日志。

### Week 1 总交付清单
- [ ] `uv` + Python 3.12 + Git + Docker 开发环境就绪
- [ ] 2 篇高质量工程文章精读笔记
- [ ] 异步 LLM 客户端（流式 + TTFT + 退避重试 + 并发）
- [ ] 纯 Python 原生多步 Tool-Calling Agent（含报错自修复 + 4 个工具）
- [ ] LeetCode 完成 8 题
