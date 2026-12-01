"""Week 2 - Task 01: Pydantic 结构化输出（Structured Outputs）+ 校验失败自修复循环.

学习目标（Day 1）：
- 理解为什么生产级 Agent 不能只靠正则/字符串解析模型输出，而必须用 Pydantic Schema 强校验
- 掌握 response_format={"type": "json_object"} + Pydantic model_validate_json()
- 实现“校验报错 → 把 ValidationError 喂回模型 → 自动重写修复”的工程闭环

运行方式：
    python 01_structured_output.py
"""

from __future__ import annotations

import asyncio
import json
import os
from pathlib import Path
from typing import TypeVar

from dotenv import load_dotenv
from openai import AsyncOpenAI
from pydantic import BaseModel, Field, ValidationError

# 自动兼容读取 week02/.env 或复用 week01/.env
_HERE = Path(__file__).resolve().parent
load_dotenv(_HERE / ".env")
load_dotenv(_HERE.parent / "week01" / ".env")

T = TypeVar("T", bound=BaseModel)


# ---------------------------------------------------------------------------
# 1. 定义期望的结构化输出模型（Pydantic Schema）
# ---------------------------------------------------------------------------

class NoteSummaryCard(BaseModel):
    """把一篇杂乱的技术笔记抽成严格结构化的知识卡片。"""

    title: str = Field(..., description="精炼的中文标题（不超过 25 字）")
    core_concepts: list[str] = Field(..., min_length=2, max_length=5, description="2–5 个核心技术概念")
    interview_question: str = Field(..., description="基于该内容拟出的 1 道高频面试题")
    interview_answer: str = Field(..., description="对应的精炼面试标准回答（50–150 字）")
    confidence: float = Field(..., ge=0.0, le=1.0, description="抽取置信度，范围 0.0 到 1.0")


# ---------------------------------------------------------------------------
# 2. 核心函数：带 Pydantic 校验与自动纠错的结构化抽取（Day 1 TODO）
# ---------------------------------------------------------------------------

async def extract_structured(
    client: AsyncOpenAI,
    model: str,
    raw_text: str,
    schema_cls: type[T],
    max_retries: int = 3,
) -> T:
    """Day 1 TODO：调用大模型输出 JSON，并用 schema_cls 校验；失败则反馈报错重试。

    步骤提示（先自己用中文理清，再翻译成 Python）：
    1. 用 json.dumps(schema_cls.model_json_schema(), ensure_ascii=False) 导出 JSON Schema 说明书。
    2. 构造 messages（system 要求只输出符合该 Schema 的合法 JSON，user 放 raw_text）。
    3. 进入 for attempt in range(1, max_retries + 1) 循环：
       a) 调用 client.chat.completions.create(..., response_format={"type": "json_object"})
       b) 取出模型回复 raw_json = resp.choices[0].message.content or ""
       c) 尝试 return schema_cls.model_validate_json(raw_json)
       d) 若捕获 ValidationError as exc：
          - 若已是最后一次尝试则 raise
          - 把模型刚才错误的回复 + 具体的 ValidationError 报错信息追加进 messages，让下一轮自我修复！
    """
    schema_str = json.dumps(schema_cls.model_json_schema(), ensure_ascii=False, indent=2)
    messages: list[dict[str, str]] = [
        {
            "role": "system",
            "content": (
                "你是严谨的信息抽取助手。你必须**只输出**一个合法的JSON对象，"
                "严格符合以下JSON Schema，不得输出任何额外说明或Markdown 代码块: \n"
                f"{schema_str}"
            ),
        },
        {
            "role": "user",
            "content":f"请从以下学习笔记中抽取结构化知识卡片：\n\n{raw_text}",
        },
    ]

    # 万能重试骨架：最多给模型max_retries次机会
    for attempt in range(1, max_retries + 1):
        # 尝试发请求 + Pydantic 校验
        resp = await client.chat.completions.create(
            model=model,
            messages=messages,
            response_format={"type": "json_object"},
            temperature=0.1,
        )
        raw_json = resp.choices[0].message.content or ""

        try:
            card = schema_cls.model_validate_json(raw_json)
            print(f"[extract_structured] 第 {attempt}次尝试校验通过!")
            return card
        except ValidationError as exc:
            print(f"[extract_structured] 第 {attempt}次校验失败: {exc.error_count()} 处错误")
            if attempt == max_retries:
                raise

            messages.append({"role": "assistant", "content": raw_json})
            messages.append(
                {
                    "role": "user",
                    "content":(
                        "你刚才输出的 JSON 未通过 Schema 校验，请根据以下报错严格修复并重新只输出JSON: \n"
                        f"{exc}"
                    ),
                }
            )
    raise RuntimeError("Unreachable")



async def main() -> None:
    client = AsyncOpenAI(
        base_url=os.getenv("LLM_BASE_URL", "").strip(),
        api_key=os.getenv("LLM_API_KEY", "").strip(),
        timeout=60.0,
    )
    model = os.getenv("LLM_MODEL", "").strip()

    # 读取 Week 1 写好的第一篇精读笔记作为真实测试素材
    sample_file = _HERE.parent / "notes" / "papers" / "01_building_effective_agents.md"
    raw_text = sample_file.read_text(encoding="utf-8")[:2500]

    card = await extract_structured(client, model, raw_text, NoteSummaryCard)
    print("=== 结构化抽取结果（已通过 Pydantic 强校验）===")
    print(card.model_dump_json(indent=2))


if __name__ == "__main__":
    asyncio.run(main())
