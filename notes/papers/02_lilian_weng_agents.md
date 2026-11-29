---
tags:
  - paper-note
  - agent-architecture
  - planning
  - memory
  - tool-use
  - week01
date: 2026-11-29
source: Lilian Weng Blog (Lil'Log)
---

# 精读笔记：LLM Powered Autonomous Agents（Lilian Weng）

> 🏠 [[00_学习总看板]] | 📅 [[Week1_每日精细任务指南]] | 📄 上一篇：[[01_building_effective_agents]]  
> **作者 / 机构 / 年份**：Lilian Weng（时任 OpenAI 应用研究负责人），2023.06  
> **原文链接**：https://lilianweng.github.io/posts/2023-06-23-agent/  
> **一句话总结（TL;DR）**：确立了至今通用的大模型智能体核心范式——**$\text{Agent} = \text{LLM（大脑）} + \text{Planning（规划）} + \text{Memory（记忆）} + \text{Tool Use（工具使用）}$**，系统梳理了规划反思、长短期记忆与外部工具扩展的技术脉络及核心瓶颈。

---

## 1. 背景与核心痛点（Motivation）
- 单纯的大语言模型只擅长“一次性文本补全”，面临 **知识过时、复杂多步推理易错、记忆受限于上下文窗口、无法与外部世界交互** 四大局限。
- 以 LLM 为核心控制器，配上规划、记忆与工具三大组件，才能构成解决开放复杂任务的自主智能体。

---

## 2. 核心架构三大支柱（结合 2026 演进视角）

### 2.1 Planning（规划 = 任务拆解 + 自我反思）
- **任务拆解**：CoT（单线思维链）、ToT（树状多分支搜索 + 剪枝）、Plan-and-Execute（先规划再执行）。
- **自我反思**：
  - **ReAct**：Thought → Action → Observation 交替迭代（已在 [[2026-11-28]] 手搓实现）。
  - **Reflexion**：任务失败后总结语言化“错题反思”写入记忆，供下一轮重试避坑（Week 2 精读）。
- **2026 年演进更新**：DeepSeek-R1 / o1 等推理模型通过后训练 RL（如 GRPO）已将深度思考内化进模型权重；但多步工具环境中的试错与动态纠偏依然依赖 ReAct 循环。

### 2.2 Memory（记忆 = 短期记忆 + 长期记忆）
- **短期记忆（Short-Term Memory）**：上下文窗口内的信息（如 `week01/02_native_tool_agent.py` 中的 **`messages` 列表**），读写极快但容量受限、成本随步数增长。
- **长期记忆（Long-Term Memory）**：外部持久化存储（向量数据库 / SQLite / 文件系统），按需检索召回（如工作区 **`notes/` 目录 + `search_in_file` 工具** 构成的极简长期记忆）。
- **2026 年演进更新**：除向量检索 RAG 外，现代 Coding Agent 广泛采用 **Filesystem-as-Memory（文件系统即记忆）+ 主动检索 + Context Compaction（上下文压缩）**。

### 2.3 Tool Use（工具使用）
- 补足 LLM 三大短板：获取最新外部信息、执行确定性计算/代码、修改外部状态。
- 从早期的 Toolformer / MRKL / HuggingGPT，演进为如今的 **原生 Function Calling + 标准化 MCP 协议**（Week 4 实战）。

---

## 3. 个人内化思考（为什么 1M 长窗口仍需检索与压缩？）
即使上下文窗口扩大到 128K–1M，依然不能把所有资料一股脑塞进 `messages`，核心有 **3 个原因**：
1. **成本控制**：API 无状态，每进一轮都要对全量历史重新计费（$O(N^2)$ 增长），且超长 Prefill 会拉高 TTFT 延迟。
2. **大工程容量依然不够**：大型代码库、企业知识库或几十步长轨迹工具输出，不经检索与压缩最终仍会撑爆窗口上限。
3. **注意力退化（Context Rot / Lost in the Middle）**：塞入大量无关噪声会分散模型注意力，导致关键信息遗漏和推理准确率明显下降。

---

## 4. 局限性与面试高频点
- **局限性**：成文于 2023 年中，未涵盖 2024–2026 的关键新范式（MCP 协议、上下文工程 Prompt Caching/Compaction、Agentic RL / GRPO 多轮交互训练、自动化 Trajectory Eval）。
- **高频面试题**：
  - *Q：请画一下你理解的现代 Agent 核心架构，并对比长短期记忆如何协同？*  
    *A：以 LLM 为规划与决策核心，短期记忆由当前会话 `messages` 承载（配合上下文截断与压缩控成本、防退化），长期记忆落盘在外部检索库/文件系统（按需通过工具/RAG 召回），工具层通过安全沙箱与清晰 ACI 执行并把确定性反馈回传给模型形成闭环。*
