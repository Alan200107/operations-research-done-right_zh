"""第 09 章 · 多一套治具值多少？运行 python3 examples/fixtures.py。"""

from fractions import Fraction
from itertools import permutations
from math import ceil, isfinite
from numbers import Real

COST = ((1, 4), (4, 1))  # 每行代表一张工单，每列代表一台机台。只有对角项占用治具。


def has_shape(x):
    try:
        return len(x) == 2 and len(x[0]) == len(x[1]) == 2
    except (TypeError, KeyError):
        return False


def capacity(k):
    if not isinstance(k, Real) or not isfinite(k) or k < 0:
        raise ValueError("治具容量必须是非负有限数")
    return k


def cost(x):
    if not has_shape(x):
        raise ValueError("成本表只接受两行两列的分配矩阵")
    return sum(COST[i][j] * x[i][j] for i in range(2) for j in range(2))


def violations(x, k, integer=True):
    """直接核对原始约束，不依赖求解时的参数化。"""
    capacity(k)
    if not has_shape(x):
        return ["分配矩阵必须为两行两列"]
    if any(not isinstance(v, Real) or not isfinite(v) for row in x for v in row):
        return ["变量必须是有限实数"]
    errors = []
    if any(v < 0 or v > 1 for row in x for v in row):
        errors.append("变量超出 [0, 1]")
    if integer and any(v not in (0, 1) for row in x for v in row):
        errors.append("存在非整数分配")
    if any(sum(row) != 1 for row in x):
        errors.append("工单行和不为 1")
    if any(sum(col) != 1 for col in zip(*x)):
        errors.append("机台列和不为 1")
    if x[0][0] + x[1][1] > k:
        errors.append("治具不足")
    return errors


def integer_optimum(k):
    # p[i] 是分配给工单 i 的机台。两台机台只有两种排列。
    plans = []
    for p in permutations(range(2)):
        x = [[0, 0], [0, 0]]
        for i, j in enumerate(p):
            x[i][j] = 1
        if not violations(x, k):
            plans.append(x)
    return min(plans, key=cost)


def lp_optimum(k):
    # 行和、列和均为 1，故两条对角项相等，记为 t。
    # 治具要求 2t ≤ k。成本 8 − 6t 随 t 递减，取可行区间的右端点。
    t = min(1, Fraction(capacity(k)) / 2)
    return ((t, 1 - t), (1 - t, t))


if __name__ == "__main__":
    for k in (0, 1, 2):
        lp, ip = lp_optimum(k), integer_optimum(k)
        assert not violations(lp, k, integer=False)
        assert not violations(ip, k)
        print(f"{k} 套治具  t = {lp[0][0]}  LP 成本 {cost(lp)}  "
              f"整数成本 {cost(ip)}  绝对差 {cost(ip) - cost(lp)}")

    x = lp_optimum(1)
    rounded = tuple(tuple(ceil(v) for v in row) for row in x)
    print("一套治具时，四项都是 1/2。按整数方案检查，" + "、".join(violations(x, 1)) + "。")
    print("逐项向上取整后，" + "、".join(violations(rounded, 1)) + "。")
