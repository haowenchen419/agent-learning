---
tags:
  - agent
  - week02
  - daily-plan
  - pydantic
  - attention
  - react
  - reflexion
---

# Week 2 每日精细执行指南（通用 AgentLoop + 结构化输出 + 手写 MHA + ReAct/Reflexion）

> 🏠 返回总览：[[00_学习总看板]] | ✅ 周打卡：[[学习进度与每周打卡表]] | ⬅️ 上周回顾：[[Week1_每日精细任务指南]]  
> **本周目标**：把 Week 1 的脚本升级为**面向对象、可复用、支持 Pydantic 结构化输出**的通用 Agent 底座；拿下大模型面试手撕榜首 **PyTorch Multi-Head Attention（含 Causal Mask）**；精读 ***ReAct*** 与 ***Reflexion***；LeetCode 累计冲至 **10 题**。  
> **协作方式**：继续坚持 **“先讲清原理 → 你先拆中文步骤 → 再写代码 → 逐行 Code Review”**！

---

## 环境准备（复用 Week 1 虚拟环境，2 分钟搞定）
不用重复配置 API Key（本周脚本已自动兼容读取 `week01/.env`），只需在已激活的 `week01/.venv` 里补装 `torch`（如果还没装）：
```powershell
cd "c:\Users\Administrator\Documents\研一\agent学习\week01"
.\.venv\Scripts\Activate.ps1
# CPU 版极速安装（学手写 MHA 形状和梯度完全够用；如需 GPU 版可到 pytorch.org 选对应 CUDA 命令）
uv pip install torch
```

---

## Day 1（2h）：Pydantic 结构化输出 + 校验自修复
- **核心实战**：完成 `week02/01_structured_output.py`
  - 用 `pydantic.BaseModel` 定义严格输出结构（如 `PaperCard`：标题、核心痛点、方法要点列表、置信度 0–1）。
  - 学习让大模型稳定输出 JSON，并用 `PaperCard.model_validate_json(...)` 校验；**一旦校验报错，把 Pydantic 报错信息喂回给模型自动修复重试！**
- **LeetCode（30 min）**：`128. 最长连续序列`（哈希集合 `set` 经典题）。

## Day 2（2h）：精读经典论文 #1 —— *ReAct* (ICLR 2023)
- **阅读与笔记**：精读 *ReAct: Synergizing Reasoning and Acting in Language Models*，产出 `notes/papers/03_react.md`。
  - 重点拆解：为什么 `Reason-only`（纯 CoT）容易幻觉、`Act-only` 容易迷路，而 `Thought → Action → Observation` 协同后效果大幅提升？
  - 对比论文里的“文本解析 ReAct”与你 Week 1 写的“原生 Function Calling ReAct”的异同（**面试必问！**）。
- **LeetCode（30 min）**：`283. 移动零`（双指针入门）。

## Day 3–4（每天 2–2.5h）：重构升级为通用 `ReActAgent` 类
- **核心实战**：完成 `week02/02_reusable_agent.py`
  - 把 Week 1 零散的函数封装成工程级类：`ToolSpec` + `ReActAgent` + `AgentTrace`（结构化记录每一步耗时、工具调用、Token 消耗与是否触发熔断）。
  - 新增 **Token 预算熔断（`max_total_tokens`）** 与 **可插拔工具注册（`agent.register_tool(...)`）**。
  - 为 `ReActAgent` 补写 `pytest` 单测（用 Mock 假大模型测循环逻辑，**学会 Mock 测试是中大厂加分神器！**）。
- **LeetCode（每天 30 min）**：`11. 盛最多水的容器`、`15. 三数之和`。

## Day 5–6（周末大块时间 4–5h）：手撕 PyTorch Multi-Head Attention（面试手撕 Top 1！）
- **核心实战**：完成 `week02/03_mha_from_scratch.py`
  - 彻底搞懂张量形状变换：`(B, T, D) → (B, T, H, d_k) → (B, H, T, d_k)`。
  - 手写 **Scaled Dot-Product Attention**（为什么除以 $\sqrt{d_k}$？面试必考！）与 **Causal Mask（因果掩码，为什么 Decoder 只能看过去不能看未来？）**。
  - 组装完整 `MultiHeadAttention(nn.Module)`，通过文件内置的**形状断言 + 因果防泄漏测试 + 梯度反传测试**。
- **LeetCode（40 min）**：`3. 无重复字符的最长子串`、`438. 找到字符串中所有字母异位词`。

## Day 7（周末 3–4h）：精读 *Reflexion* + Week 2 复盘归档
- **阅读与笔记**：精读 *Reflexion: Language Agents with Verbal Reinforcement Learning* (NeurIPS 2023)，产出 `notes/papers/04_reflexion.md`。
  - 重点搞懂：为什么叫“语言版强化学习（Verbal RL）”？Actor / Evaluator / Self-Reflection 三个角色如何配合？和后面 Week 7 真正的权重级 RL（GRPO）有什么本质区别？
- **LeetCode（30 min）**：`560. 和为 K 的子数组`、`53. 最大子数组和`（累计冲到 **10 题**！）。
- **收尾归档**：更新 [[学习进度与每周打卡表]]、写 `week02/README.md`、`git push` 到 GitHub！

---

## Week 2 总交付清单
- [ ] `week02/01_structured_output.py`（Pydantic 结构化输出 + 校验报错自修复）
- [ ] `week02/02_reusable_agent.py`（面向对象通用 `ReActAgent` 类 + 结构化 Trace + 预算熔断）
- [ ] `week02/03_mha_from_scratch.py`（手写 PyTorch MHA + Causal Mask，全测试通过）
- [ ] 2 篇论文精读笔记：`notes/papers/03_react.md`、`notes/papers/04_reflexion.md`
- [ ] LeetCode 累计完成 ≥ 10 题
