"""第 02、04、09、10 章。先算出下界，再运行 python examples/linear.py。"""
from math import inf, isclose
from scipy.optimize import Bounds, LinearConstraint, linprog, milp


def variable_cost(capacity, rate=5):
    # x + y ≥ 12 改写成 -x - y ≤ -12。x 是自有工时，y 是外包工时。
    result = linprog([2, rate], A_ub=[[-1, -1]], b_ub=[-12],
                     bounds=[(0, capacity), (0, None)])
    assert result.success, result.message
    x, y = result.x
    assert x <= capacity + 1e-8 and x + y >= 12 - 1e-8
    return result.fun


def activation_cost(M, integer):
    # 保留真实容量 10。只有 z 是开关，放松时 z 可取 [0,1] 中的任意值。
    bounds = Bounds([0, 0, 0], [10, inf, 1])
    demand = LinearConstraint([1, 1, 0], lb=12)
    switch = LinearConstraint([1, 0, -M], ub=0)
    result = milp([2, 5, 24], bounds=bounds, constraints=[demand, switch],
                  integrality=[0, 0, int(integer)])
    assert result.success, result.message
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
