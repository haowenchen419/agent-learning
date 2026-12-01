---
tags:
  - cheatsheet
  - code-patterns
  - interview-prep
updated: 2026-12-01
---

# ⚡ Agent 核心代码骨架速查卡（外挂大脑，忘了 10 秒唤醒！）

> 🏠 [[00_学习总看板]] | ✅ [[学习进度与每周打卡表]]  
> **用法**：不死背代码！隔几天手生时扫一眼这几张 10 行左右的极简骨架，立刻唤醒肌肉记忆。每学一个新核心范式就往这里追加一块。

---

## 1. 流式输出 + TTFT 首字延迟（Week 1）
```python
start = time.perf_counter()
first_token_time: float | None = None
chunks: list[str] = []

stream = await client.chat.completions.create(model=model, messages=messages, stream=True)
async for chunk in stream:
    if not chunk.choices:
        continue
    delta = chunk.choices[0].delta.content
    if delta:
        if first_token_time is None:                     # 只记录第一次收到字的时间
            first_token_time = time.perf_counter() - start
        print(delta, end="", flush=True)
        chunks.append(delta)

return "".join(chunks)                                   # 返回完整文本供程序后续使用
```

---

## 2. 万能弹性重试骨架：`for + try/except`（Week 1 & Week 2 通用！）
```python
for attempt in range(max_retries):                       # 0, 1, ..., max_retries - 1
    try:
        return await do_something()                      # 成功立刻 return 退出！
    except (RetryableErrorA, RetryableErrorB) as exc:    # 只抓可重试错误
        if attempt == max_retries - 1:                   # 最后一次失败：直接原样抛出，不白等
            raise
        # 补救动作（二选一）：
        # A. 网络超时/限流 → 指数退避 + 抖动: await asyncio.sleep(2**attempt + random.uniform(0, 0.5))
        # B. 模型格式校验失败 → 把错答案和 exc 报错塞回 messages，让下一轮自我修复
```

---

## 3. 原生多步 Tool-Calling Agent Loop（Week 1）
```python
for step in range(1, max_steps + 1):                     # 必须设最大步数熔断
    resp = await client.chat.completions.create(
        model=model, messages=messages, tools=TOOL_SCHEMAS, tool_choice="auto"
    )
    assistant_msg = resp.choices[0].message
    if not assistant_msg.tool_calls:                     # 无工具指令 → 任务完成
        return assistant_msg.content or ""

    messages.append(assistant_msg.model_dump(exclude_none=True))   # ① 先留痕（防 400）
    for tc in assistant_msg.tool_calls:                            # ② 支持单轮并行多工具
        result = execute_tool(tc.function.name, tc.function.arguments)
        messages.append({"role": "tool", "tool_call_id": tc.id, "content": result})  # ③ 一一配对回传
```

---

## 4. Pydantic 结构化输出 + 校验自修复（Week 2）
```python
schema_str = json.dumps(schema_cls.model_json_schema(), ensure_ascii=False)
# system prompt 塞入 schema_str，调用 API 加 response_format={"type": "json_object"}

for attempt in range(1, max_retries + 1):
    resp = await client.chat.completions.create(
        model=model, messages=messages, response_format={"type": "json_object"}
    )
    raw_json = resp.choices[0].message.content or ""
    try:
        return schema_cls.model_validate_json(raw_json)  # Pydantic 安检，通过直接返回强类型对象
    except ValidationError as exc:
        if attempt == max_retries:
            raise
        messages.append({"role": "assistant", "content": raw_json})
        messages.append({"role": "user", "content": f"校验失败，请按报错修复并只输出 JSON：\n{exc}"})
```
