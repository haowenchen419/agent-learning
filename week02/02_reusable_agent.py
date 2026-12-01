"""Week 2 - Task 02: 面向对象封装可复用 ReActAgent（结构化 Trace + Token 预算熔断）.

学习目标（Day 3–4）：
- 把 Week 1 过程式脚本重构为可扩展、可测试的工程化 Agent 类
- 用 Pydantic 记录完整的 AgentTrace（每步动作、耗时、Token、终止原因），为 Week 8 Eval 埋下底座
- 支持动态 register_tool() 与 max_total_tokens 预算硬熔断
"""

from __future__ import annotations

import asyncio
import json
import os
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Callable, Literal

from dotenv import load_dotenv
from openai import AsyncOpenAI
from pydantic import BaseModel, Field

_HERE = Path(__file__).resolve().parent
load_dotenv(_HERE / ".env")
load_dotenv(_HERE.parent / "week01" / ".env")


# ---------------------------------------------------------------------------
# 1. 结构化轨迹模型（Trajectory Schema，面试和做 Eval 的核心数据结构）
# ---------------------------------------------------------------------------

class ToolCallRecord(BaseModel):
    tool_name: str
    arguments: str
    output_preview: str
    succeeded: bool
    latency_ms: float


class StepRecord(BaseModel):
    step: int
    prompt_tokens: int = 0
    completion_tokens: int = 0
    tool_calls: list[ToolCallRecord] = Field(default_factory=list)


class AgentResult(BaseModel):
    query: str
    final_answer: str
    stop_reason: Literal["completed", "max_steps", "token_budget_exceeded"]
    total_tokens: int
    total_latency_s: float
    steps: list[StepRecord] = Field(default_factory=list)


@dataclass
class ToolSpec:
    name: str
    description: str
    parameters: dict[str, Any]
    func: Callable[..., str]

    def to_openai_schema(self) -> dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": self.name,
                "description": self.description,
                "parameters": self.parameters,
            },
        }


# ---------------------------------------------------------------------------
# 2. 通用 ReActAgent 类（Day 3–4 TODO）
# ---------------------------------------------------------------------------

class ReActAgent:
    def __init__(
        self,
        client: AsyncOpenAI,
        model: str,
        system_prompt: str,
        max_steps: int = 8,
        max_total_tokens: int = 12000,
    ) -> None:
        self.client = client
        self.model = model
        self.system_prompt = system_prompt
        self.max_steps = max_steps
        self.max_total_tokens = max_total_tokens
        self._tools: dict[str, ToolSpec] = {}

    def register_tool(self, tool: ToolSpec) -> None:
        """动态注册一个新工具（覆盖同名工具或直接新增）。"""
        self._tools[tool.name] = tool

    def _execute_tool(self, name: str, raw_arguments: str) -> tuple[str, bool, float]:
        """执行指定工具，返回 (output_text, succeeded, latency_ms)。"""
        t0 = time.perf_counter()
        if name not in self._tools:
            return f"错误：未知工具 '{name}'", False, (time.perf_counter() - t0) * 1000
        try:
            args = json.loads(raw_arguments) if raw_arguments else {}
            if not isinstance(args, dict):
                return "错误：工具参数必须为 JSON 对象", False, (time.perf_counter() - t0) * 1000
            out = self._tools[name].func(**args)
            return out, True, (time.perf_counter() - t0) * 1000
        except Exception as exc:
            return f"工具执行失败 ({type(exc).__name__}): {exc}", False, (time.perf_counter() - t0) * 1000

    async def run(self, user_query: str) -> AgentResult:
        """Day 3–4 TODO：实现带结构化 Trace 和 Token 预算熔断的通用 ReAct 循环。

        要求：
        1. 记录每一步的 StepRecord（含 prompt/completion tokens 与每个 ToolCallRecord）
        2. 每步结束后检查 total_tokens >= self.max_total_tokens，超限则提前熔断，stop_reason="token_budget_exceeded"
        3. 模型不再调用工具时返回 AgentResult(stop_reason="completed", ...)
        4. 走完 max_steps 仍未结束时返回 AgentResult(stop_reason="max_steps", ...)
        """
        raise NotImplementedError("请完成 Week 2 Day 3–4 TODO：实现 ReActAgent.run()")


async def main() -> None:
    print("请在完成 ReActAgent.run() 后，在这里注册工具并运行端到端测试。")


if __name__ == "__main__":
    asyncio.run(main())
