# 2027 暑期 Agent 开发/研究日常实习：6 个月精细学习路线与执行计划

> **适用画像**：研一在读 | 现有基础：Python + 基础 ML/DL（PyTorch） | 投入时间：15–25 小时/周  
> **时间窗口**：2026年11月底 – 2027年6月（约 26–28 周，有效投入约 450–600 小时）  
> **核心策略**：**前 2 个月“开发 + 研究”双线打通公共底座 → 第 9 周末明确分流（主攻工程开发 OR 算法研究）→ 第 3–4 个月打造 2 个硬核可量化简历项目 → 4–5 月简历/面试/投递闭环，6–7 月入职。**

---

## 一、全局战略与时间轴总览

### 1.1 为什么 2026–2027 年的 Agent 实习面试变难了？
招 Agent 实习生（字节、阿里/通义、腾讯、美团、百度、DeepSeek、月之暗面、智谱、MiniMax、阶跃星辰、顶尖 AI 实验室等）已完全跳过“调个 API / 拖个 Dify 工作流 / 写个 LangChain PDF 问答”的初级阶段。面试官真正看重的区分度是：

| 方向 | 淘汰线（简历易挂） | 录用线（高竞争力的核心信号） |
| :--- | :--- | :--- |
| **Agent 开发 / 工程岗** | 只会套壳框架、无评测指标、无异常处理、无并发/工程意识 | **手搓原生 Agent Loop + Context Engineering（上下文工程）+ MCP/沙箱工具集成 + 自动化 Eval 评测与 Tracing + 异步工程化部署** |
| **Agent 算法 / 研究岗** | 只会跑通 `LLaMA-Factory` 默认脚本、说不清 RL 原理、无消融实验 | **LLM 原理与后训练扎实 + Agentic RL（GRPO/多轮交互训练）或数据合成管线 + 标准 Benchmark 复现与消融分析 + Bad Case 深度拆解** |

### 1.2 六阶段全景时间轴（2026.11.30 – 2027.06.30）

```mermaid
flowchart LR
    P0["Phase 0 (W1)<br/>11月底-12月初<br/>环境与基线"] --> P1["Phase 1 (W2-W5)<br/>12月<br/>公共底座上: 原生Agent+LLM"]
    P1 --> P2["Phase 2 (W6-W9)<br/>1月<br/>公共底座下: 微调+RL+Eval"]
    P2 --> DG{"决策门<br/>1月底分流"}
    DG -->|Track A| P3A["Phase 3A (W10-W17)<br/>2-3月<br/>硬核工程双项目"]
    DG -->|Track B| P3B["Phase 3B (W10-W17)<br/>2-3月<br/>硬核算法/研究双项目"]
    P3A --> P4["Phase 4 (W18-W24)<br/>4-5月中旬<br/>简历+八股+手撕+投递"]
    P3B --> P4
    P4 --> P5["Phase 5 (W25-W28)<br/>5月下旬-6月<br/>Offer定夺与入职准备"]
```

### 1.3 每周时间分配模板（标准 20 小时/周，可弹性 15–25h）

| 时段 | 建议时长 | 核心任务 | 执行要点 |
| :--- | :--- | :--- | :--- |
| **周一至周五（每天）** | 2–2.5h / 天<br>（共 10–12.5h） | • **30–40 min**：算法刷题 / PyTorch 手撕<br>• **60–80 min**：系统学习 / 论文精读 / 源码阅读<br>• **30 min**：写最小验证代码 + 当日笔记 | 刷题贵在不断档；论文精读坚持输出 1 页结构化笔记（动机/方法/实验/局限/可复用点） |
| **周六** | 4–6h | **整块编码 / 项目开发 / 实验跑通** | 把耗时 Debug、搭环境、跑微调/评测集中在整块时间 |
| **周日** | 4–6h | **项目推进 + 本周复盘 + 下周计划** | 每周日晚上更新 [学习进度与每周打卡表.md](file:///c:/Users/Administrator/Documents/%E7%A0%94%E4%B8%80/agent%E5%AD%A6%E4%B9%A0/%E5%AD%A6%E4%B9%A0%E8%BF%9B%E5%BA%A6%E4%B8%8E%E6%AF%8F%E5%91%A8%E6%89%93%E5%8D%A1%E8%A1%A8.md) |

---

## 二、逐周精细学习计划

### Phase 0：启动与工程基线（第 1 周｜2026.11.30 – 12.06）
**阶段目标**：配齐开发与实验工具链，建立规范的 Git / Python 工程习惯，跑通第一个不依赖框架的 Tool-Calling Demo。

- **Week 1：环境、工具链与行业全景**
  - **工程基线补齐**：`uv` / `conda` 虚拟环境管理、Git 分支与规范提交、Linux 常用命令、Docker 基础（拉镜像、写 `Dockerfile`、`docker compose`）、Python `typing` / `pydantic` / `asyncio` 基础语法。
  - **大模型 API 准备**：注册 OpenAI 兼容接口（如 DeepSeek / Qwen / 硅基流动 / OpenRouter），封装一个干净的异步调用客户端（支持流式输出、超时重试、Token 统计）。
  - **必读全景资料**：
    - Anthropic 工程博客：*Building Effective Agents*（建立正确的 Agent 架构心智，理解 Workflow 与 Agent 的边界）。
    - Lilian Weng 博客：*LLM Powered Autonomous Agents*（经典框架扫盲）。
  - **本周交付物**：一个 150 行以内的纯 Python 原生 Function Calling 天气/文件查询助手（不借助 LangChain），提交到自己的 GitHub 仓库。

---

### Phase 1：公共底座上篇——原生 Agent 架构 + LLM 核心原理（第 2–5 周｜2026.12.07 – 2027.01.03）
**阶段目标**：既能不靠框架从零写透现代 Agent 核心机制，又能讲清楚底层 LLM 的推理与注意力机制。**同步启动 LeetCode Hot 100（每周 6–8 题）**。

#### Week 2：原生 Agent Loop 与经典范式
- **理论与论文**：精读 *ReAct*、*Reflexion*、*Toolformer*；理解单步工具调用 vs 多轮规划（Plan-and-Execute / Orchestrator-Workers）。
- **核心代码实战**：
  - 手搓通用 `AgentLoop`：管理 `messages` 历史、JSON Schema 工具定义、参数解析与校验、工具执行报错自修复（把 Traceback 喂回模型重试）、最大步数/预算熔断。
  - 实现结构化输出（Structured Outputs / Pydantic 校验）。
- **LLM 基础同步**：手写一遍 PyTorch 版本的 **Scaled Dot-Product Attention & Multi-Head Attention**，彻底搞懂 `Q/K/V` 维度变化与因果掩码（Causal Mask）。

#### Week 3：Context Engineering（上下文工程）与 Memory
- **核心概念**：理解为什么“Agent 变傻往往不是模型弱，而是上下文脏”。重点掌握：
  - **Prompt Caching / KV-Cache 友好设计**（静态 System Prompt + 工具定义前置，动态状态后置）。
  - **上下文压缩与遗忘**：长轨迹摘要（Compaction）、工具大输出截断与落盘按需读取（Scratchpad / Filesystem-as-Memory）。
  - **记忆分层**：Working Memory（当前会话）、Episodic Memory（过往成功/失败经验）、Semantic Memory（用户/领域知识），阅读 *MemGPT / Letta* 或 *Generative Agents* 思路。
- **核心代码实战**：给 Week 2 的原生 Agent 增加**上下文窗口监控 + 自动摘要压缩 + 本地持久化记忆（SQLite/Markdown）**，测试 30 轮连续交互不崩溃。
- **LLM 基础同步**：搞懂 **KV-Cache 原理、GQA/MQA、RoPE 旋转位置编码、Decoding 策略**（Temperature / Top-k / Top-p / Repetition Penalty），用 PyTorch 手写 Top-p 采样。

#### Week 4：MCP 协议、执行沙箱与现代 Coding/Computer-Use Agent 范式
- **核心概念**：
  - **MCP（Model Context Protocol）**：理解 Host / Client / Server 架构、Tools / Resources / Prompts 暴露机制。
  - **沙箱与执行安全**：为什么不能直接在宿主机 `eval/exec`？学习用 Docker 容器隔离执行 Python/Bash 代码。
  - **Agentic Coding 范式**：精读 *SWE-agent (ACI: Agent-Computer Interface)* 论文与 *Claude Code / OpenHands* 架构设计思路——工具设计如何直接决定 Agent 成功率。
- **核心代码实战**：
  - 使用官方 Python MCP SDK，自己写一个 MCP Server（例如：本地代码库检索 + 受限终端执行），并接入自己的原生 Agent。
  - 封装一个基于 Docker 的安全代码执行工具（限制 CPU/内存/网络/超时）。

#### Week 5：Agentic RAG 与状态图编排（LangGraph）
- **核心概念**：
  - **从 Naive RAG 到 Agentic RAG**：文档分块策略、混合检索（BM25 + Embedding 向量检索 + RRF 融合）、Reranker 重排、Query 改写、让 Agent 自主决定何时检索/何时追问（类似 DeepResearch / Search Agent）。
  - **框架源码级理解**：学习 **LangGraph**（状态机、条件边、Checkpointer 断点续传、Human-in-the-Loop），对比自己手写的 Loop 理解框架何时该用、何时不该用。
- **核心代码实战**：构建一个小型“论文/代码库深度调研 Agent”（结合混合检索 + Web 搜索 + 反思重写），输出带精确引用出处的调研报告。
- **Phase 1 复盘**：整理过去 4 周的论文笔记与手写代码库，LeetCode 累计完成 ~30 题。

---

### Phase 2：公共底座下篇——模型微调、后训练 RL 与 Agent 评测（第 6–9 周｜2027.01.04 – 2027.01.31）
**阶段目标**：打通模型侧（推理/微调/RL）与评估侧（Eval/Tracing）全链路，为月底分流提供真实体感。

> **算力提示**：若实验室无空闲显卡，可在 AutoDL / 晨涧 / 阿里云 PAI 等平台按小时租用单张 4090（约 2 元/小时）或 A800/H800，整个 Phase 2 实验成本控制在 100–300 元以内即可完成高质量验证。

#### Week 6：开源模型推理部署与 SFT（监督微调）实战
- **理论与原理**：理解 Transformer 推理瓶颈（Prefill 计算密集 vs Decode 访存密集）、PagedAttention、Continuous Batching；深入理解 **LoRA / QLoRA** 数学原理与显存占用估算（模型权重 + 梯度 + 优化器状态 + 激活值）。
- **核心代码实战**：
  - 本地/云端用 **vLLM** 或 **SGLang** 部署一个 7B/8B 开源模型（如 `Qwen2.5-7B-Instruct` 或 `Qwen3` 系列），暴露 OpenAI 兼容接口并压测吞吐与 TTFT/TPOT。
  - 用 **LLaMA-Factory** 或 **TRL** 在 Tool-Calling / Function-Calling 数据集（如 Glaive / xLAM 子集）上做一次 LoRA SFT，对比微调前后格式准确率与工具调用准确率。
- **PyTorch 手撕**：手写一个简易 `LoRALinear` 层。

#### Week 7：后训练与 Agentic RL 入门（DPO / PPO / GRPO）
- **理论精读（极高频面试考点！）**：
  - 彻底搞懂 RLHF 演进：Reward Model → PPO（Clip、GAE、Actor/Critic/Ref/RM 四模型）→ DPO（隐式奖励推导）→ **GRPO（DeepSeek-R1 范式：去掉 Critic、组内相对优势估计、KL 正则）**。
  - 阅读 **DeepSeek-R1** 技术报告 + **Search-R1** / **SWE-RL** 等代表性 Agentic RL 论文，理解什么是 **RLVR（可验证奖励强化学习）** 以及多轮环境交互 RL 的难点（长视野信用分配、轨迹采样速度、Reward Hacking）。
- **核心代码实战**：
  - 使用 `TRL` 的 `GRPOTrainer` 或 `verl` 跑通一个最小可验证任务的 GRPO 实验（例如用 1.5B/3B 小模型做数学/格式约束/单步工具调用，观察 Reward 曲线、响应长度变化与 KL 散度）。

#### Week 8：Agent 评测体系（Eval）与可观测性（Tracing）
- **核心概念**：**没有评测就没有优化**。
  - 离线评测指标：任务完成率（Pass@1 / Pass@k）、工具选择 F1、参数准确率、平均步数、Token 成本、P95 延迟。
  - 评测方法：规则/单元测试验证（Deterministic）+ LLM-as-a-Judge（校准偏置与一致性）+ Trajectory Evaluation（轨迹级归因：规划错、检索错、工具参数错还是总结错？）。
  - 主流 Agent Benchmark 调研：**BFCL**（工具调用）、**Tau-bench**（多轮用户模拟与策略遵守）、**GAIA**（通用助手）、**SWE-bench Verified**（代码修复）、**OSWorld**（GUI 操作）。
- **核心代码实战**：
  - 部署 **Langfuse**（Docker 一键启动）或用 OpenTelemetry 接入自己 Phase 1 的 Agent，记录每次调用的完整 Trace。
  - 搭建自动化评测脚本：在 30–50 条测试样本（如 BFCL 子集或自建场景集）上跑对比实验（如：Prompt v1 vs v2，或原生 Loop vs 带上下文压缩），产出量化评测报告表。

#### Week 9：【决策门 Decision Gate】阶段复盘与方向分流
- **复盘任务**：
  1. 梳理前 8 周成果（GitHub 整理、笔记归档、LeetCode 累计 ~60 题）。
  2. 完成一次自测评估，结合以下维度决定 Phase 3 主攻路线：

| 评估维度 | 更适合主攻 **Track A（Agent 开发 / 工程）** | 更适合主攻 **Track B（Agent 算法 / 研究）** |
| :--- | :--- | :--- |
| **个人兴奋点** | 喜欢搭系统、写优雅的后端/架构、解决并发/稳定性/工程落地问题 | 喜欢看 arXiv 论文、调训练算法、做消融实验、想发顶会或读博 |
| **算力与实验室条件** | 实验室不偏大模型或缺乏多卡算力 | 实验室有卡（或有师兄带大模型后训练/Agent 研究） |
| **时间与岗位容错** | 岗位数量多、对论文无硬性要求、容易先拿日常实习 | 头部核心研究组门槛高，但一旦做出强实验/论文天花板高 |

> **双线复合建议**：即使选定主线，也建议保留 **70% 主线 + 30% 副线**。懂 SFT/GRPO 的 Agent 工程师、和懂沙箱/工程架构的 Agent 研究员，在面试中都极度稀缺！

---

### Phase 3：硬核简历项目攻坚（第 10–17 周｜2027.02.01 – 2027.03.28，共 8 周）
**核心原则**：简历只需要 **2 个极其扎实的旗舰项目**（每个投入 3.5–4 周），胜过 6 个浅尝辄止的 Demo。
**每个项目必须具备“四件套”**：
1. 清晰的架构图与设计取舍文档（为什么这么设计？对比了什么方案？）
2. 完整开源代码（模块清晰、有单测、一键运行）
3. **定量评测与消融对比表**（Baseline → 优化 v1 → 优化 v2 的指标提升）
4. **Bad Case 分类分析与迭代日志**（面试官最爱问：“遇到最难的坑是什么？怎么定位和解决的？”）

---

#### 路线 A（Track A）：Agent 开发 / 工程岗专项（W10–W17）

- **旗舰项目 A1（W10–W13）：具备沙箱执行、MCP 生态与上下文工程的领域自主 Agent 系统**
  - **推荐选题方向**（三选一，避免烂大街的普通问答）：
    1. **自主数据分析 / 科研助手 Agent**：接收自然语言问题 + CSV/数据库/代码库，在 Docker 沙箱中编写并执行 Python/SQL、自动排查报错、生成图表与带引用分析报告。
    2. **轻量级 SWE / 代码库维护 Agent**：针对 GitHub Issue，自主通过代码检索工具（ripgrep/AST 索引）定位 Bug、在隔离容器中修改代码并运行 `pytest` 验证直至测试通过。
    3. **多源深度研究（DeepResearch）系统**：Orchestrator-Subagent 分层并发架构，主 Agent 拆解子课题并并发调度多个检索子 Agent，结合摘要压缩避免上下文爆炸。
  - **必做工程亮点**：
    - 全异步架构（`FastAPI` + `asyncio` + SSE 流式推送中间思考与工具执行状态）。
    - **Context Engineering 实战**：Prompt Cache 命中率优化、工具输出截断与文件化引用、动态摘要压缩。
    - **稳定性工程**：并发限流、工具超时与降级、断点恢复（状态持久化到 Postgres/Redis/SQLite）、Human-in-the-Loop 高危操作审批。
    - **完整 Eval 闭环**：构建 50–100 条黄金测试集 + Langfuse Trace，量化展示你的工程优化将任务成功率提升 X%、平均 Token 成本降低 Y%、P95 延迟降低 Z%。

- **旗舰项目 A2（W14–W17）：Agent 评测、压测与可观测性平台 OR 端云协同/微调小模型路由系统**
  - **方案 1（强烈推荐，极贴合大厂痛点）——轻量化 Agent Eval & Trajectory Debugger 平台**：
    - 支持一键运行多版本 Agent 配置（不同模型/Prompt/工具集）在标准集（如 BFCL / Tau-bench / 自建集）上的批量并发评测。
    - 实现 **Trajectory-level 失败归因**（自动将失败归类为：规划错误 / 工具选择错误 / 参数幻觉 / 死循环 / 上下文截断）与对比看板。
  - **方案 2——大小模型协同路由（Router + 微调轻量工具模型）**：
    - 结合 Phase 2 能力，将高频简单工具调用路由给自部署的 vLLM 微调 7B 模型，复杂规划路由给闭源大模型，实测展示“准确率基本持平（-1% 以内）但推理成本下降 60%+、首字延迟下降 50%”。

- **同步工程内功补齐（贯穿 W10–W17）**：
  - Python 并发与性能调优（GIL、协程、连接池）、Redis 缓存与队列、Docker 多阶段构建。
  - 算法刷题：刷完 **LeetCode Hot 100** 一遍，重点掌握数组/双指针/链表/二叉树/回溯/二分/动态规划/图搜索/LRU。

---

#### 路线 B（Track B）：Agent 算法 / 研究岗专项（W10–W17）

- **旗舰项目 B1（W10–W13）：多轮交互环境中的 Agentic RL（GRPO）训练与消融研究**
  - **项目定位**：这是 2026–2027 年 Agent 算法岗**含金量最高**的简历敲门砖！
  - **核心设计**：
    - 选择一个**可自动化验证结果**的多轮环境（例如：代码执行与修复子集、SQL 查询环境、搜索问答环境如 Search-R1 范式、或合成工具调用环境）。
    - 基于 `verl` / `OpenRLHF` / `TRL`，以 3B/7B 开源模型（如 Qwen2.5 / Qwen3）为基座，搭建完整管线：**冷启动 SFT（合成高质量轨迹 + Rejection Sampling） → 多轮交互 GRPO 训练**。
    - **研究深度与消融实验（核心区分度）**：
      - 对比 `Base` vs `Prompting` vs `SFT` vs `SFT + GRPO` 的 Pass@1 / Pass@k。
      - 设计至少 2 组有洞见的消融实验，例如：
        1. **Reward 设计对比**：纯结果奖励（ORM）vs 格式+过程约束奖励（防止 Reward Hacking / 无效重复调工具）。
        2. **数据与采样策略**：不同 Group Size / 轨迹过滤策略 / Tool Output Masking（工具返回内容不计算 Loss）对训练稳定性和泛化性的影响。
    - 完整记录训练曲线（Reward、Response Length、Entropy、Tool Call 次数、KL 散度）与典型失败轨迹演化分析。

- **旗舰项目 B2（W14–W17）：高质量 Agent 轨迹数据合成管线 OR 推理时扩展（Test-Time Scaling）方法探索**
  - **方案 1——自动化 Agent 轨迹数据合成与清洗框架**：
    - 针对特定领域（如复杂多步 Tool-Use / 表格数据分析 / 网页信息抽取），设计“任务自动生成 → 环境沙箱验证 → 失败轨迹自反思修正 → 困难样本挖掘”的合成数据飞轮。
    - 用合成数据微调 7B 模型并在公开 Benchmark（BFCL / 自建 OOD 测试集）上验证其超越强基线的效果，同时做 Scaling Law 曲线（1k / 5k / 10k 数据的边际收益）。
  - **方案 2——Test-Time Scaling / 搜索规划算法复现与改进**：
    - 在推理阶段对比 Best-of-N、Self-Refine、Verifier-guided Tree Search（MCTS / Beam Search）在同等 Token/算力预算下的准确率-成本帕累托前沿（Accuracy-Cost Pareto Frontier）。
  - **学术产出延伸**：将 B1 或 B2 整理成一篇结构严谨的技术报告（ArXiv / GitHub / 知乎长文，若结合实验室课题甚至可冲刺 ACL/EMNLP/ICML/NeurIPS/ICLR Workshop 或主会）。

- **同步算法内功补齐（贯穿 W10–W17）**：
  - 每周精读 2–3 篇最新顶会/arXiv Agent 论文（重点追踪 Agentic RL、Long-Horizon Planning、Memory、GUI/SWE Agent、Multi-Agent Collaboration）。
  - 手撕深度学习与大模型高频代码：MHA/GQA、RoPE、RMSNorm、SwiGLU、CrossEntropy/KL、LoRA、DPO Loss、GRPO Advantage 计算、Beam Search。
  - 算法刷题：完成 **LeetCode Hot 100** 核心高频 80+ 题。

---

### Phase 4：简历包装、面试冲刺与精准投递（第 18–24 周｜2027.03.29 – 2027.05.16）

#### Week 18：简历精修与个人技术名片
- **一页中文简历原则**（教育背景 → 科研/实习经历 → 2 个核心 Agent 项目 → 技术栈与开源/博客）：
  - 用 **“背景痛点 + 核心技术动作 + 量化结果”** 写法，杜绝流水账。
  - 反例：“使用 LangGraph 开发了一个数据分析 Agent，支持查询数据库。”
  - 正例：“针对长周期工具调用中的上下文膨胀与报错中断问题，基于异步状态机设计了‘工具输出落盘 + 分层摘要压缩 + Docker 沙箱自修复’机制；在 80 条多步分析评测集上将任务端到端成功率从 54% 提升至 81%，单任务平均 Token 消耗降低 38%。”
- **加分项打包**：完善 2 个核心项目的 GitHub `README.md`（配架构图、评测结果图、Demo GIF），在知乎/掘金/博客发布 2–3 篇硬核复盘文章，把链接放到简历顶部。

#### Week 19–20：高频面试八股与手撕代码集中突击
- **LeetCode 二刷高频 50 题** + 限时模拟（20 分钟内写出无 Bug 代码并讲清复杂度）。
- **核心面试专题复盘清单**：
  1. **Agent 架构与系统设计**：
     - ReAct / Plan-and-Execute / Multi-Agent 各自的适用场景与代价？什么时候不该用 Multi-Agent？
     - 如何设计一个抗长上下文退化（Context Rot）的 Agent？
     - 工具数量达到 100+ 时，如何避免 Tool Schema 撑爆上下文并保持高召回率？
     - 工具调用参数幻觉、死循环、外部 API 超时如何系统性兜底？
     - 如何设计一个面向生产环境的 Agent 评测与上线灰度体系？
  2. **RAG 与检索**：
     - Chunk 策略、混合检索权重融合、Rerank 延迟优化、Agentic Search（grep/SQL）与向量检索的对比。
  3. **LLM 与后训练算法（算法岗深挖，开发岗掌握核心概念）**：
     - Attention 复杂度、KV-Cache 显存计算、Prefill vs Decode 瓶颈。
     - SFT 过拟合与灾难性遗忘怎么缓解？LoRA 秩选择与作用模块？
     - **手推 DPO 与 GRPO 目标函数**：GRPO 为什么能省掉 Critic？Group Size 大小有什么影响？多轮 Agent RL 中环境反馈 Token 为什么要 Mask？Reward Hacking 的常见表现与缓解手段？

#### Week 21–24：分批投递、模拟面试与闭环复盘
- **投递渠道（日常实习最有效路径）**：
  1. **BOSS 直聘 / 实习僧 / 牛客**（直接和业务组 Leader/算法工程师聊，响应最快）。
  2. **师兄师姐 / 校友内推**（优先找已在大厂/AI 独角兽做 Agent 的直系学长，命中率最高）。
  3. **大厂官网“日常实习”专区**（字节、阿里/通义、腾讯、美团、百度、小红书、快手、拼多多等）+ **AI 原生公司**（DeepSeek、Kimi/月之暗面、智谱、MiniMax、阶跃、百川、面壁、Manus/Cursor 生态及垂直 Agent 创业公司）。
- **三梯队投递节奏**：
  - **第 1 批（W21）**：投 10–15 家中小 AI 团队 / 非核心业务组做“面试热身”，暴露简历问法与知识盲区。
  - **每次面试后必做 30 分钟复盘**：记录所有被问倒的问题 → 当晚补齐标准答案 → 更新到个人面试复盘文档。
  - **第 2 批（W22–W23）**：带着迭代后的简历和流畅的项目讲述，集中主攻目标大厂核心 Agent 组 / 头部 AI 实验室。
  - **第 3 批（W24）**：补投与终面冲刺，争取手里拿到 2+ 个 Offer 做横向对比。

---

### Phase 5：Offer 选择与入职前准备（第 25–28 周｜2027.05.17 – 2027.06.30）
- **如何挑一份高含金量的 Agent 实习**：
  1. 看团队是否在做**核心真实场景**（Coding / DeepResearch / 垂类复杂工作流 / 基座后训练），而非边缘演示 Demo。
  2. 看 Mentor 背景与带人意愿（面试反问环节必问：“实习生进来前 1 个月会负责什么具体模块？团队目前最大的技术瓶颈是什么？”）。
  3. 看是否支持**论文产出**（研究向）或**核心系统上线**（工程向）以及研二转正通道。
- **入职前 2 周预习**：提前向 Mentor 询问团队技术栈（框架、推理引擎、训练框架、内部论文），提前熟悉代码风格与领域论文，争取入职 2 周内就产出第一个有效 PR 或实验结果。

---

## 三、精选高质量学习资源清单（宁缺毋滥）

### 3.1 必读工程博客与开源项目源码
- **工程心法**：
  - Anthropic: *Building Effective Agents* / *Effective Context Engineering for AI Agents* / *How we built our multi-agent research system*
  - OpenAI: *A Practical Guide to Building Agents*
- **优质源码（推荐按需精读核心模块）**：
  - 协议与编排：`modelcontextprotocol/python-sdk`、`langchain-ai/langgraph`
  - Coding / 执行型 Agent：`SWE-agent`、`OpenHands`、`aider`
  - 推理与训练：`vllm-project/vllm`、`sgl-project/sglang`、`hiyouga/LLaMA-Factory`、`huggingface/trl`、`volcengine/verl`
  - 评测与观测：`langfuse/langfuse`、`ShishirPatil/gorilla` (BFCL)、`sierra-research/tau-bench`

### 3.2 必读经典与前沿论文脉络（按阅读顺序）
1. **范式奠基**：*ReAct* (ICLR 2023)、*Toolformer* (NeurIPS 2023)、*Reflexion* (NeurIPS 2023)、*Tree of Thoughts* (NeurIPS 2023)
2. **记忆与规划**：*MemGPT* (2023)、*Generative Agents* (UIST 2023)
3. **代码与环境交互**：*SWE-bench* (ICLR 2024)、*SWE-agent* (NeurIPS 2024)、*OSWorld* (NeurIPS 2024)、*Tau-bench* (2024)
4. **后训练与 Agentic RL（算法岗核心）**：*DPO* (NeurIPS 2023)、*DeepSeekMath / GRPO* (2024)、*DeepSeek-R1* (2025)、*Search-R1* (2025)、*ReTool / SWE-RL* 及 2025–2026 年顶会最新 Multi-Turn Agentic RL 论文

---

## 四、给研一学生的 4 条避坑忠告

1. **不要陷入“框架收集癖”**：LangChain / LlamaIndex / CrewAI / AutoGen / Coze 不用全学！吃透**原生 API 手写 Loop + 1 个主流编排框架（推荐 LangGraph）+ MCP** 就足够降维打击绝大多数候选人。
2. **不要只看教程不写评测**：任何 Agent 项目，只要加上“定量测试集 + Baseline 对比 + 消融实验 + Bad Case 分析”，简历含金量立刻翻倍。
3. **算法刷题千万别拖到明年 4 月**：现在（12 月）开始每天半小时，4 个月轻松过完 Hot 100，面试前心态会极其稳健。
4. **提前和导师沟通好实习节奏**：研一下学期（3–4 月）尽早完成课程与实验室阶段性任务，拿出一份像样的组会汇报，通常更容易获得导师对暑期日常实习的放行。
