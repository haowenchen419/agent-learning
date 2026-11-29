"""Week 1 - 模块 2: 用 pytest 给 Agent 本地工具写自动化单元测试（0 API 费用，毫秒级验证）.

运行方式（在 week01 目录下、已激活 .venv）：
    pytest -v
"""

from __future__ import annotations

import importlib
import sys
from pathlib import Path

import pytest

# 把 week01 目录加入模块搜索路径；因为文件名以数字 02 开头，用 importlib 动态导入
sys.path.insert(0, str(Path(__file__).resolve().parent))
agent = importlib.import_module("02_native_tool_agent")


# ---------------------------------------------------------------------------
# 示范用例 1 & 2：测试计算器正常运算 + 恶意代码拦截
# ---------------------------------------------------------------------------

def test_calculate_basic() -> None:
    """正常四则运算应返回准确结果。"""
    assert agent.calculate("20 * 4.5 + 15") == "105.0"
    assert agent.calculate("(10 - 2) / 4") == "2.0"


def test_calculate_blocks_malicious_code() -> None:
    """恶意代码注入必须被 AST 白名单拦下并抛出 ValueError。"""
    with pytest.raises(ValueError):
        agent.calculate("__import__('os').system('echo hacked')")


# ---------------------------------------------------------------------------
# 下面 2 个由你照葫芦画瓢补全（每个只需 2–4 行！）
# ---------------------------------------------------------------------------

def test_safe_resolve_blocks_path_traversal() -> None:
    """TODO 1: 验证路径穿越攻击（例如 '../../Windows'）会被 _safe_resolve 拦截并抛出 PermissionError。

    提示：照着上面的 with pytest.raises(...): 写即可！
    """
    with pytest.raises(PermissionError):
        agent._safe_resolve("../../Windows")  


def test_search_in_file_basic() -> None:
    """TODO 2: 验证 search_in_file 的 2 个行为：
    1. 搜一个肯定存在的词（如 'TTFT'），返回结果里包含 'TTFT'（用 assert 'TTFT' in result）
    2. 搜空字符串 '   '，返回结果里包含 '不能为空'
    """
    result = agent.search_in_file("TTFT")  # 这里可以直接调用函数，检查返回值
    assert 'TTFT' in result

    result = agent.search_in_file("   ")  # 搜空字符串
    assert '不能为空' in result
