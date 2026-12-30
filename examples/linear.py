"""第 02、04、10、11 章。先算出下界，再运行 python examples/linear.py。"""
from math import inf, isclose, isfinite
from scipy.optimize import Bounds, LinearConstraint, linprog, milp


def variable_cost(capacity, rate=5):
    if not isfinite(capacity) or capacity < 0 or not isfinite(rate):
        raise ValueError("容量须为非负有限数，单价须为有限数")
    if rate < 0:
        raise ValueError("外包量没有上限，负单价使目标无界")
    # 自有工时 x 每单位成本为 2。若 x > 12，减到 12 仍可行且严格省钱。
    cap = min(capacity, 12)
    result = linprog([2, rate], A_ub=[[-1, -1]], b_ub=[-12],
                     bounds=[(0, cap), (0, None)])
    if not result.success:
        raise RuntimeError(result.message)
    x, y = result.x
    # 优先用便宜的工时，独立复核最小费用。单价相同无需指定唯一方案。
    own = cap if rate >= 2 else 0
    expected = 2*own + rate*(12-own)
    if (min(x, y, capacity - x, x + y - 12) < -1e-8
            or not isfinite(result.fun)
            or not isclose(2*x + rate*y, result.fun, abs_tol=1e-8)
            or not isclose(result.fun, expected, abs_tol=1e-8)):
        raise RuntimeError("原始工时或最小费用未通过复核")
    return result.fun


def activation_cost(M, integer):
    if not isfinite(M) or M < 0 or integer not in (0, 1):
        raise ValueError("M 须为非负有限数，integer 仅取真或假")
    # 保留真实容量 10。只有 z 是开关，放松时 z 可取 [0,1] 中的任意值。
    bounds = Bounds([0, 0, 0], [10, inf, 1])
    demand = LinearConstraint([1, 1, 0], lb=12)
    switch = LinearConstraint([1, 0, -M], ub=0)
    result = milp([2, 5, 24], bounds=bounds, constraints=[demand, switch],
                  integrality=[0, 0, int(integer)])
    if not result.success:
        raise RuntimeError(result.message)
    x, y, z = result.x
    if integer:
        z = round(z)
    if (min(x, y, z, 10 - x, 1 - z, x + y - 12, M*z - x) < -1e-7
            or not isclose(2*x + 5*y + 24*z, result.fun, abs_tol=1e-7)):
        raise RuntimeError("原始约束或费用未通过复核，请检查 M 和数值精度")
    return result.fun


if __name__ == "__main__":
    for b in (10, 11, 12, 15):
        value = variable_cost(b)
        assert isclose(value, 60 - 3 * min(b, 12))
        print(f"容量 {b}，最低成本 {value:g}")
    assert isclose(variable_cost(10, rate=2), 24)
    for M, expected in [(6, (60, 60)), (10, (54, 54)), (100, (32.4, 54))]:
        lp, ip = [activation_cost(M, integer) for integer in (False, True)]
        assert isclose(lp, expected[0]) and isclose(ip, expected[1])
        print(f"M = {M}，松弛下界 {lp:g}，整数成本 {ip:g}")
