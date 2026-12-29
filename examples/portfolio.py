"""第 05 章。两资产的均值与波动用百分点表示，方差用百分点的平方。"""
from math import isfinite, sqrt

import numpy as np
from scipy.optimize import minimize


MU = np.array([2., 6.])
COV = np.diag([1., 4.])


def check(target, weights, objective, tol=1e-7):
    """从原始参数核对原始可行性、目标值及一组手推的 KKT 乘子。"""
    a, b = weights
    if not all(map(isfinite, (target, a, b, objective))):
        raise ValueError("输入含有非有限数")
    # 本例在目标 6 时也可取两个非负约束的乘子为 0。
    lam = max(0., (5*b - 1) / 4)
    nu = 2*lam - a
    slack = 2*a + 6*b - target
    residual = max(
        abs(a+b-1), -a, -b, -slack,
        abs((a*a+4*b*b)/2 - objective),
        abs(a-2*lam+nu), abs(4*b-6*lam+nu), abs(lam*slack),
    )
    if residual > tol:
        raise ValueError(f"最大残差 {residual:g} 超过容差")
    return lam


def solve(target):
    if not isfinite(target) or target > 6:
        raise ValueError("收益门槛须为有限数且不能高于 6")
    result = minimize(
        lambda w: w @ COV @ w / 2, x0=[0., 1.],
        jac=lambda w: COV @ w, method="SLSQP",
        bounds=[(0., None), (0., None)],
        constraints=[
            {"type": "eq", "fun": lambda w: w.sum()-1, "jac": lambda w: np.ones(2)},
            {"type": "ineq", "fun": lambda w: MU @ w-target, "jac": lambda w: MU},
        ],
        options={"ftol": 1e-12},
    )
    if not result.success:
        raise RuntimeError(result.message)
    lam = check(target, result.x, result.fun)
    return result.x, lam


if __name__ == "__main__":
    print("门槛    A     B    实际均值  标准差  乘子")
    for r in (2, 2.8, 3, 4, 5, 6):
        w, multiplier = solve(r)
        risk = sqrt(w @ COV @ w)
        print(f"{r:4.1f}  {w[0]:.2f}  {w[1]:.2f}     {MU @ w:.2f}   {risk:.3f}  {multiplier:.4f}")
