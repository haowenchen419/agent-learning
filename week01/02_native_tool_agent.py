"""Week 1 - Task 02: 纯 Python 原生多步 Tool-Calling Agent（零框架依赖）.

学习目标（Day 4–5）：
- 彻底搞懂 OpenAI 兼容 Tool Calling 的底层消息循环（assistant tool_calls -> tool role -> next turn）
- 自己实现安全边界、多工具分发、最大步数熔断、工具报错自修复与轨迹日志

运行方式：
    python 02_native_tool_agent.py
"""

from __future__ import annotations

import ast
import asyncio
import json
import operator
import os
from pathlib import Path
from typing import Any, Callable

from dotenv import load_dotenv
from openai import AsyncOpenAI

load_dotenv()

# 安全根目录：Agent 只能读写当前“agent学习”目录内的文件，防止路径穿越
WORKSPACE_ROOT = Path(__file__).resolve().parent.parent


# ---------------------------------------------------------------------------
# 1. 定义本地工具函数（Tool Implementations）
# ---------------------------------------------------------------------------

def _safe_resolve(relative_path: str) -> Path:
    """将相对路径解析到工作区内部，禁止访问工作区外的文件。"""
    target = (WORKSPACE_ROOT / relative_path).resolve()
    if WORKSPACE_ROOT not in target.parents and target != WORKSPACE_ROOT:
        raise PermissionError(f"安全拦截：禁止访问工作区之外的路径 -> {relative_path}")
    return target


def list_files(directory: str = ".") -> str:
    """列出工作区指定目录下的文件和子目录。"""
    target = _safe_resolve(directory)
    if not target.exists() or not target.is_dir():
        return f"错误：目录不存在 -> {directory}"
    items = []
    for p in sorted(target.iterdir()):
        if p.name.startswith(".") or p.name == "__pycache__":
            continue
        kind = "DIR " if p.is_dir() else "FILE"
        items.append(f"[{kind}] {p.relative_to(WORKSPACE_ROOT).as_posix()}")
    return "\n".join(items) if items else "(空目录)"


def read_text_file(file_path: str, max_chars: int = 3000) -> str:
    """读取工作区内的文本文件内容（带长度截断，防止撑爆上下文）。"""
    target = _safe_resolve(file_path)
    if not target.exists() or not target.is_file():
        return f"错误：文件不存在 -> {file_path}"
    text = target.read_text(encoding="utf-8", errors="replace")
    if len(text) > max_chars:
        return text[:max_chars] + f"\n\n... [内容已截断，总长 {len(text)} 字符，仅展示前 {max_chars} 字符]"
    return text


_ALLOWED_OPS: dict[type, Callable[..., Any]] = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
    ast.Mod: operator.mod,
    ast.USub: operator.neg,
}


def calculate(expression: str) -> str:
    """安全四则运算计算器（使用 AST 求值，绝不使用危险的 eval()）。"""
    def _eval_node(node: ast.AST) -> float:
        if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
            return float(node.value)
        if isinstance(node, ast.BinOp) and type(node.op) in _ALLOWED_OPS:
            return _ALLOWED_OPS[type(node.op)](_eval_node(node.left), _eval_node(node.right))
        if isinstance(node, ast.UnaryOp) and type(node.op) in _ALLOWED_OPS:
            return _ALLOWED_OPS[type(node.op)](_eval_node(node.operand))
        raise ValueError(f"不支持的表达式节点: {type(node).__name__}")

    tree = ast.parse(expression, mode="eval")
    result = _eval_node(tree.body)
    return str(result)


# 工具注册表：名称 -> Python 可调用对象
TOOL_REGISTRY: dict[str, Callable[..., str]] = {
    "list_files": list_files,
    "read_text_file": read_text_file,
    "calculate": calculate,
}

# 传给大模型的 JSON Schema 工具描述（ACI 设计的核心！）
TOOL_SCHEMAS: list[dict[str, Any]] = [
    {
        "type": "function",
        "function": {
            "name": "list_files",
            "description": "列出当前学习工作区指定目录下的文件和子目录。不确定文件路径时请先调用此工具。",
            "parameters": {
                "type": "object",
                "properties": {
                    "directory": {
                        "type": "string",
                        "description": "相对于工作区根目录的路径，默认为 '.'",
                    }
                },
                "required": [],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "read_text_file",
            "description": "读取工作区内的文本文件内容，如 Markdown 学习计划、代码文件等。",
            "parameters": {
                "type": "object",
                "properties": {
                    "file_path": {
                        "type": "string",
                        "description": "相对于工作区根目录的文件路径，例如 '学习进度与每周打卡表.md'",
                    },
                    "max_chars": {
                        "type": "integer",
                        "description": "最大读取字符数，默认 3000",
                    },
                },
                "required": ["file_path"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "calculate",
            "description": "执行精确的数学四则运算（支持 + - * / ** % 和括号）。涉及数值计算请务必调用此工具。",
            "parameters": {
                "type": "object",
                "properties": {
                    "expression": {
                        "type": "string",
                        "description": "数学表达式，例如 '20 * 4.5 + 15'",
                    }
                },
                "required": ["expression"],
            },
        },
    },
]


# ---------------------------------------------------------------------------
# 2. 核心 Agent Loop（Day 5 由你亲手实现！）
# ---------------------------------------------------------------------------

def execute_tool(name: str, raw_arguments: str) -> str:
    """安全分发工具调用：捕获 JSON 解析错误与执行异常，返回可读报错供模型自修复。"""
    if name not in TOOL_REGISTRY:
        return f"错误：未知工具 '{name}'，可用工具为：{list(TOOL_REGISTRY.keys())}"
    try:
        args = json.loads(raw_arguments) if raw_arguments else {}
        if not isinstance(args, dict):
            return f"错误：工具参数必须是 JSON 对象，实际收到 {type(args).__name__}"
        return TOOL_REGISTRY[name](**args)
    except Exception as exc:
        return f"工具执行失败 ({type(exc).__name__}): {exc}"


async def run_agent_loop(
    client: AsyncOpenAI,
    model: str,
    user_query: str,
    max_steps: int = 8,
) -> str:
    """Day 5 核心 TODO：完成原生多步 Tool-Calling Agent 循环。

    实现步骤提示：
    1. 初始化 messages（包含清晰的 system prompt + user_query）与 total_tokens 计数器。
    2. 进入 for step in range(1, max_steps + 1) 循环：
       a) 调用 client.chat.completions.create(model=model, messages=messages, tools=TOOL_SCHEMAS, tool_choice="auto")
       b) 累加 resp.usage.total_tokens（若有）
       c) 取出 assistant_msg = resp.choices[0].message
       d) 若 assistant_msg.tool_calls 为空：说明模型已得出最终回答，打印统计信息并返回 assistant_msg.content
       e) 若不为空：
          - 先把 assistant_msg 追加进 messages（可用 assistant_msg.model_dump(exclude_none=True)）
          - 遍历每一个 tool_call，打印日志，调用 execute_tool(tc.function.name, tc.function.arguments)
          - 将每个工具返回结果按格式追加进 messages：
            {"role": "tool", "tool_call_id": tc.id, "content": result}
    3. 若循环走完 max_steps 仍未结束，返回一条优雅的“达到最大步数熔断”提示。
    """
    raise NotImplementedError("请完成 Day 5 核心任务：实现 run_agent_loop()")


async def main() -> None:
    base_url = os.getenv("LLM_BASE_URL", "").strip()
    api_key = os.getenv("LLM_API_KEY", "").strip()
    model = os.getenv("LLM_MODEL", "").strip()
    if not (base_url and api_key and model):
        raise ValueError("请先配置 week01/.env 文件")

    client = AsyncOpenAI(base_url=base_url, api_key=api_key, timeout=60.0)

    print(f"工作区根目录: {WORKSPACE_ROOT}")
    print("输入你的问题（输入 exit 退出）：\n")

    while True:
        query = input("You > ").strip()
        if not query or query.lower() in {"exit", "quit"}:
            break
        answer = await run_agent_loop(client, model, query)
        print(f"\nAgent > {answer}\n" + "-" * 60)


if __name__ == "__main__":
    asyncio.run(main())
