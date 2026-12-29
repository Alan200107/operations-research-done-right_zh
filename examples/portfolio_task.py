"""第 05 章独立练习。只填写 gap，保存后运行 python examples/portfolio_task.py。"""
from math import isclose
import sys


def gap(b, g, r):
    """已知 b 可行，g 是沿 b 增大方向的导数。返回一阶条件所给的成本差上界。"""
    raise NotImplementedError("请把这一行替换成自己的计算，不调用求解器。")


def test_gap(candidate):
    # 每行是 B 权重 b、斜率 g、收益门槛 r、应返回的上界。
    cases = [
        (.5, 1.5, 4, 0), (.75, 1.75, 4, .4375), (1., 2., 4, 1.),
        (.75, 0., 4, 0), (.25, -2., 2, 1.5), (.5, 1., 1, .5),
        (1., 3., 6, 0), (.875, .5, 5, .0625),
    ]
    for b, g, r, expected in cases:
        result = candidate(b, g, r)
        if not isclose(result, expected, abs_tol=1e-10):
            raise AssertionError(f"gap({b}, {g}, {r}) 应为 {expected}，实际为 {result}")
    print("方向检验通过 8 例")


if __name__ == "__main__":
    try:
        test_gap(gap)
    except NotImplementedError as exc:
        print("练习未通过，gap 尚未实现。", exc, file=sys.stderr)
        raise SystemExit(2) from None
