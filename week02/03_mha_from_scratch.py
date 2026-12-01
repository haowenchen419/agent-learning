"""Week 2 - Task 03: 手写 PyTorch Scaled Dot-Product Attention & Multi-Head Attention（含因果掩码）.

学习目标（Day 5–6，大模型/Agent 算法与开发面试手撕 Top 1）：
- 彻底搞懂张量维度变化：(B, T, D) -> (B, H, T, d_k) -> (B, T, D)
- 理解为什么要除以 sqrt(d_k)（防止点积方差过大导致 softmax 梯度消失）
- 实现 Decoder 必备的 Causal Mask（上三角掩码，防止当前位置偷看未来 token）
- 通过底部的 3 项自动化断言测试（输出形状、因果不泄漏、反向传播梯度正常）

运行方式：
    python 03_mha_from_scratch.py
"""

from __future__ import annotations

import math

import torch
import torch.nn as nn
import torch.nn.functional as F


def scaled_dot_product_attention(
    q: torch.Tensor,
    k: torch.Tensor,
    v: torch.Tensor,
    causal: bool = True,
) -> tuple[torch.Tensor, torch.Tensor]:
    """Day 5 TODO 1: 手写缩放点积注意力。

    参数形状：
        q, k, v: (B, H, T, d_k)
        causal: 是否启用下三角因果掩码（GPT / DeepSeek / Qwen 等 Decoder 模型必开）

    返回：
        out:  (B, H, T, d_k)  注意力加权后的输出
        attn: (B, H, T, T)    softmax 后的注意力权重矩阵

    提示步骤：
    1. 计算缩放注意力分数 scores = (q @ k.transpose(-2, -1)) / math.sqrt(d_k)
    2. 若 causal=True：构造上三角布尔掩码 torch.triu(torch.ones(T, T, device=q.device, dtype=torch.bool), diagonal=1)，
       用 scores = scores.masked_fill(mask, float("-inf")) 屏蔽未来位置
    3. 对最后一维做 F.softmax(scores, dim=-1) 得到 attn
    4. out = attn @ v，返回 (out, attn)
    """
    raise NotImplementedError("请完成 Day 5 TODO 1：scaled_dot_product_attention()")


class MultiHeadAttention(nn.Module):
    """Day 6 TODO 2: 手写多头自注意力层（MHA）。"""

    def __init__(self, d_model: int, num_heads: int) -> None:
        super().__init__()
        assert d_model % num_heads == 0, "d_model 必须能被 num_heads 整除"
        self.d_model = d_model
        self.num_heads = num_heads
        self.d_k = d_model // num_heads

        # 定义 Q / K / V 和输出投影的 4 个线性层
        self.w_q = nn.Linear(d_model, d_model, bias=False)
        self.w_k = nn.Linear(d_model, d_model, bias=False)
        self.w_v = nn.Linear(d_model, d_model, bias=False)
        self.w_o = nn.Linear(d_model, d_model, bias=False)

    def forward(self, x: torch.Tensor, causal: bool = True) -> tuple[torch.Tensor, torch.Tensor]:
        """
        输入 x: (B, T, d_model)
        返回:
            out:  (B, T, d_model)
            attn: (B, num_heads, T, T)

        提示步骤：
        1. 取出 B, T, D = x.shape
        2. 分别通过 w_q / w_k / w_v 投影，并用 .view(B, T, H, d_k).transpose(1, 2) 变形为 (B, H, T, d_k)
        3. 调用上面的 scaled_dot_product_attention(q, k, v, causal=causal)
        4. 将输出从 (B, H, T, d_k) 还原拼接回 (B, T, D)：
           out = out.transpose(1, 2).contiguous().view(B, T, D)
        5. 通过输出投影层 self.w_o(out) 并返回 (out, attn)
        """
        raise NotImplementedError("请完成 Day 6 TODO 2：MultiHeadAttention.forward()")


# ---------------------------------------------------------------------------
# 自动化自检脚本（写完直接运行 python 03_mha_from_scratch.py 验证！）
# ---------------------------------------------------------------------------

def _run_self_tests() -> None:
    torch.manual_seed(42)
    B, T, D, H = 2, 6, 32, 4
    mha = MultiHeadAttention(d_model=D, num_heads=H)
    x = torch.randn(B, T, D, requires_grad=True)

    out, attn = mha(x, causal=True)

    # 1. 形状检查
    assert out.shape == (B, T, D), f"输出形状错误: {out.shape}"
    assert attn.shape == (B, H, T, T), f"注意力权重形状错误: {attn.shape}"

    # 2. 概率归一化检查（每一行权重和为 1）
    row_sums = attn.sum(dim=-1)
    assert torch.allclose(row_sums, torch.ones_like(row_sums), atol=1e-5), "Softmax 行和不为 1"

    # 3. 因果掩码严格检查（上三角必须全为 0，绝不能偷看未来 token！）
    upper_mask = torch.triu(torch.ones(T, T, dtype=torch.bool), diagonal=1)
    assert torch.all(attn[:, :, upper_mask] == 0), "因果掩码失效：泄漏了未来信息！"

    # 4. 梯度反传检查
    out.sum().backward()
    assert x.grad is not None and torch.isfinite(x.grad).all(), "梯度反传异常"

    print("ALL 4 MHA TESTS PASSED! (shape / softmax / causal-mask / backward)")


if __name__ == "__main__":
    _run_self_tests()
