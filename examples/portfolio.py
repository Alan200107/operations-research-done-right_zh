"""第 05 章。两资产固定均值 (2, 6)，方差用百分点的平方。"""
from fractions import Fraction
from math import isfinite, sqrt
from numbers import Real

import numpy as np
from scipy.optimize import minimize


MU = np.array([2., 6.])
COV = np.diag([1., 4.])


def number(x):
    """本例只接受可转换成有限双精度浮点数的实数。"""
    if isinstance(x, Real) and not isinstance(x, bool):
        try:
            value = float(x)
            if isfinite(value):
                return value
        except OverflowError:
            pass
    raise ValueError("参数须为有限实数")


def parameters(target, cov, ridge):
    target, ridge = number(target), number(ridge)
    if target > 6:
        raise ValueError("收益门槛高于 6，无可行组合")
    if ridge < 0:
        raise ValueError("ridge 系数须非负")
    matrix = np.asarray(cov, dtype=object)
    if matrix.shape != (2, 2):
        raise ValueError("协方差矩阵须为 2×2")
    u, v, other, z = map(number, matrix.flat)
    if v != other:
        raise ValueError("协方差矩阵不对称")
    # 仅适用于两资产。对已读入的二进制数精确判定行列式符号，先验原矩阵再加 ridge。
    if u < 0 or z < 0 or Fraction(u)*Fraction(z) < Fraction(v)**2:
        raise ValueError("协方差矩阵须为半正定矩阵")
    if not isfinite(max(u, z) + ridge):
        raise ValueError("正则化后系数溢出")
    return target, u, v, z, ridge


def check(target, weights, objective, tol=1e-7, *, cov=COV, ridge=0.):
    """独立按标量式验解。返回一组 KKT 乘子中的收益乘子。"""
    target, u, v, z, ridge = parameters(target, cov, ridge)
    tol, objective = number(tol), number(objective)
    if tol <= 0:
        raise ValueError("残差容差须为正")
    pair = np.asarray(weights, dtype=object)
    if pair.shape != (2,):
        raise ValueError("须给出两个权重")
    a, b = map(number, pair)
    slack = 2*a + 6*b - target
    if max(abs(a+b-1), -a, -b, -slack) > tol:
        raise ValueError("预算、非负或收益约束未通过")

    # 独立复算目标及梯度，不取求解器返回的梯度、约束或乘子。
    value = (u*a*a + 2*(v*a)*b + z*b*b + ridge*(a*a+b*b)) / 2
    ga = (u+ridge)*a + v*b
    gb = v*a + (z+ridge)*b
    g = gb - ga  # 增加 b、减少 a 的方向导数
    if not all(map(isfinite, (slack, value, ga, gb, g))) or abs(value-objective) > tol:
        raise ValueError("目标复算失败或计算溢出")

    # g>0 时看左端点，r>=2 由收益约束给出，否则由 b>=0 给出。
    # g<0 时看右端点，由 a>=0 给出。退化时只需找到一组乘子。
    lam = max(g, 0.) / 4 if target >= 2 else 0.
    alpha = max(-g, 0.)  # -a <= 0
    beta = max(g, 0.) if target < 2 else 0.  # -b <= 0
    nu = 2*lam + alpha - ga
    residuals = (ga - 2*lam - alpha + nu, gb - 6*lam - beta + nu,
                 alpha*a, beta*b, lam*slack)
    if any(not isfinite(x) or abs(x) > tol for x in residuals):
        raise ValueError("驻点或互补松弛残差超过容差")
    return lam


def solve(target, *, cov=COV, ridge=0.):
    target, u, v, z, ridge = parameters(target, cov, ridge)
    matrix = np.array([[u+ridge, v], [v, z+ridge]])
    result = minimize(
        lambda w: w @ matrix @ w / 2, x0=[0., 1.],
        jac=lambda w: matrix @ w, method="SLSQP",
        bounds=[(0., None), (0., None)],
        constraints=[
            {"type": "eq", "fun": lambda w: w.sum()-1, "jac": lambda w: np.ones(2)},
            {"type": "ineq", "fun": lambda w: MU @ w-target, "jac": lambda w: MU},
        ],
        options={"ftol": 1e-12},
    )
    if not result.success:
        raise RuntimeError(result.message)
    lam = check(target, result.x, result.fun, cov=cov, ridge=ridge)
    return result.x, lam


if __name__ == "__main__":
    print("门槛    A     B    实际均值  标准差  乘子")
    for r in (2, 2.8, 3, 4, 5, 6):
        w, multiplier = solve(r)
        risk = sqrt(w @ COV @ w)
        print(f"{r:4.1f}  {w[0]:.2f}  {w[1]:.2f}     {MU @ w:.2f}   {risk:.3f}  {multiplier:.4f}")

    flat = np.ones((2, 2))
    for b in (.5, .75, 1.):
        check(4, (1-b, b), .5, cov=flat)
        print(f"等价最优 B={b:.2f}  原目标 0.500  后窗均值 {2*(1-b)+5*b:.2f}")
    for name, cov, rho in [("共线", [[1, 2], [2, 4]], 0.), ("加罚", flat, .2)]:
        w, _ = solve(4, cov=cov, ridge=rho)
        original = w @ cov @ w / 2
        print(f"{name} B={w[1]:.2f}  原目标 {original:.3f}  含罚目标 {original+rho*(w@w)/2:.3f}")
