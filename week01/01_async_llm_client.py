"""Week 1 - Task 01: 异步 LLM 客户端（含 Token 统计、流式输出与重试）.

运行方式：
    1. 复制 .env.example 为 .env 并填入 API Key
    2. python 01_async_llm_client.py

Day 2 目标：直接运行通基线版 chat_once()
Day 3 目标：独立完成底部的 3 个进阶 TODO（流式 TTFT、指数退避重试、并发压测）
"""

from __future__ import annotations

import asyncio
import os
import time
from dataclasses import dataclass

from dotenv import load_dotenv
from openai import AsyncOpenAI

load_dotenv()


@dataclass
class LLMConfig:
    base_url: str
    api_key: str
    model: str

    @classmethod
    def from_env(cls) -> "LLMConfig":
        base_url = os.getenv("LLM_BASE_URL", "").strip()
        api_key = os.getenv("LLM_API_KEY", "").strip()
        model = os.getenv("LLM_MODEL", "").strip()
        if not (base_url and api_key and model):
            raise ValueError(
                "请先复制 week01/.env.example 为 week01/.env，并填好 LLM_BASE_URL / LLM_API_KEY / LLM_MODEL"
            )
        return cls(base_url=base_url, api_key=api_key, model=model)


class SimpleAsyncLLMClient:
    def __init__(self, config: LLMConfig) -> None:
        self.config = config
        self.client = AsyncOpenAI(
            base_url=config.base_url,
            api_key=config.api_key,
            timeout=60.0,
        )

    async def chat_once(self, prompt: str, system_prompt: str = "You are a helpful assistant.") -> str:
        """基线版非流式调用：统计耗时与 Token 用量。"""
        start = time.perf_counter()
        resp = await self.client.chat.completions.create(
            model=self.config.model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": prompt},
            ],
            temperature=0.2,
        )
        elapsed = time.perf_counter() - start
        content = resp.choices[0].message.content or ""
        usage = resp.usage
        if usage:
            print(
                f"[chat_once] 耗时={elapsed:.2f}s | "
                f"prompt_tokens={usage.prompt_tokens}, "
                f"completion_tokens={usage.completion_tokens}, "
                f"total={usage.total_tokens}"
            )
        return content

    async def chat_stream(self, prompt: str, system_prompt: str = "You are a helpful assistant.") -> str:
        """Day 3 TODO 1: 实现流式输出（stream=True）。

        要求：
        1. 实时把增量文本打印到终端（flush=True）
        2. 统计并打印 TTFT（Time To First Token，首字延迟）与总耗时
        3. 返回完整拼接后的响应文本
        提示：可传入 stream_options={"include_usage": True} 尝试获取流式 usage
        """
        raise NotImplementedError("请完成 Day 3 TODO 1：流式输出与 TTFT 统计")

    async def chat_with_retry(self, prompt: str, max_retries: int = 3) -> str:
        """Day 3 TODO 2: 实现指数退避重试（Exponential Backoff）。

        要求：
        1. 捕获 APITimeoutError / RateLimitError / APIConnectionError
        2. 每次失败等待 2**attempt 秒（可加少量随机抖动 jitter）后重试
        3. 超过 max_retries 后抛出原异常
        """
        raise NotImplementedError("请完成 Day 3 TODO 2：指数退避重试")


async def main() -> None:
    cfg = LLMConfig.from_env()
    llm = SimpleAsyncLLMClient(cfg)

    print("=== Day 2 基线测试 ===")
    answer = await llm.chat_once("用三句话解释 Workflow 和 Agent 的本质区别。")
    print("\n模型回复：\n" + answer)

    # Day 3 TODO 3：完成上面的方法后，取消注释测试流式和并发请求
    # print("\n=== Day 3 流式测试 ===")
    # await llm.chat_stream("简述 ReAct 范式的核心循环。")
    #
    # print("\n=== Day 3 并发 vs 串行对比 ===")
    # prompts = [
    #     "用一句话解释什么是 KV-Cache。",
    #     "用一句话解释什么是 MCP 协议。",
    #     "用一句话解释什么是 GRPO。",
    # ]
    # t0 = time.perf_counter()
    # results = await asyncio.gather(*(llm.chat_once(p) for p in prompts))
    # print(f"3 路并发总耗时: {time.perf_counter() - t0:.2f}s")


if __name__ == "__main__":
    asyncio.run(main())
