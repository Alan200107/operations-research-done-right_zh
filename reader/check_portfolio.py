"""从仓库根目录运行 python -B -O -m reader.check_portfolio。"""
from math import inf, isfinite, nan, nextafter

from examples.portfolio import check, solve
from reader.check import require


def reject(fn, *args, **kwargs):
    try:
        fn(*args, **kwargs)
    except ValueError:
        return
    raise AssertionError(f"{fn.__name__} 未拒绝 {args} {kwargs}")


def portfolios():
    for r in (2, 2.8, 3, 4, 5, 6):
        (a, b), lam = solve(r)
        best = max(0.2, (r-2)/4)
        require(max(abs(a-(1-best)), abs(b-best)) < 1e-7, f"门槛 {r} 的权重错误")
        # r=6 的收益乘子可以取任意不小于 1 的值。
        valid = lam >= 1-1e-7 if r == 6 else abs(lam-(5*best-1)/4) < 1e-7
        require(isfinite(lam) and valid, f"门槛 {r} 的收益乘子错误")

    flat = [[1, 1], [1, 1]]
    weights, _ = solve(4, cov=flat)
    check(4, weights, 0.5, cov=flat)
    for b in (0.5, 0.75, 1):
        check(4, (1-b, b), 0.5, cov=flat)
    for w, value in [((1, 1), 2), ((-0.25, 1.25), 0.5), ((0.75, 0.25), 0.5), ((0, 1), 1)]:
        reject(check, 4, w, value, cov=flat)

    # 两个可手算的严格凸限制。全投 B 时可行且目标正确，仍须因存在下降方向被拒。
    for cov, ridge, optimum, all_b in [([[1, 2], [2, 4]], 0, 1.125, 2), (flat, 0.2, 0.55, 0.6)]:
        weights, _ = solve(4, cov=cov, ridge=ridge)
        require(max(abs(x-0.5) for x in weights) < 1e-7, "预算线上的唯一解错误")
        check(4, weights, optimum, cov=cov, ridge=ridge)
        reject(check, 4, (0, 1), all_b, cov=cov, ridge=ridge)
    reject(check, 4, (0.5, 0.5), 0.5, cov=flat, ridge=0.2)

    # 调换共线资产的次序，分别让 -a 或 -b 的乘子为正。门槛 2 时可分摊给收益约束。
    rising, falling = [[1, 2], [2, 4]], [[4, 2], [2, 1]]
    require(check(4, (0, 1), 0.5, cov=falling) == 0, "全投 B 时收益约束松弛")
    require(check(1, (1, 0), 0.5, cov=rising) == 0, "全投 A 时收益约束松弛")
    require(0 <= check(2, (1, 0), 0.5, cov=rising) <= 0.25, "门槛 2 的退化乘子错误")
    for matrix in (rising, falling):
        reject(check, 1, (0.5, 0.5), 1.125, cov=matrix)


def cross_check():
    # 独立限制到预算线，投影一元抛物线的顶点。平坦时只核对可行性与目标。
    for i in range(-3, 4):
        for j in range(-3, 4):
            cov = [[i*i, i*j], [i*j, j*j]]
            for rho in (0., .2):
                curvature = (i-j)**2 + 2*rho
                for r in (-1, 2, 2.00001, 2.8, 3, 4, 5.999999, 6):
                    (a, b), _ = solve(r, cov=cov, ridge=rho)
                    low = max(0., (r-2)/4)
                    require(low-1e-7 <= b <= 1+1e-7 and abs(a+b-1) <= 1e-7, "预算线外的候选")
                    if curvature:
                        vertex = (i*(i-j)+rho) / curvature
                        best = min(1., max(low, vertex))
                        require(abs(b-best) <= 1e-6, f"解析权重不符 {i, j, rho, r}")
                    else:
                        require(abs((i*a+j*b)**2/2-i*i/2) <= 1e-7, "常数目标不符")


def invalid_data():
    check(4, (0.5, 0.5), 0.625 + 1e-9)
    reject(check, 4, (0.5, 0.5), 0.625 + 1e-9, tol=1e-11)
    reject(check, 4, (0.5, 0.5), 0.625, tol=0)
    for target in ("坏参数", nan, inf, nextafter(6, inf)):
        reject(solve, target)
        reject(check, target, (0, 1), 2)
    for bad in (nan, inf, -1):
        reject(solve, 4, ridge=bad)
        reject(check, 4, (0.5, 0.5), 0.625, tol=bad)
    indefinite = [[1, 1+1e-10], [1+1e-10, 1]]
    for matrix, value in [([[1, 0]], 0.625), ([[1, nan], [nan, 4]], 0.625),
                          ([[-1e-10, 0], [0, -1e-10]], 0.),
                          ([[1, 1e-10], [0, 4]], 0.625), (indefinite, 0.5)]:
        reject(solve, 4, cov=matrix)
        reject(check, 4, (0.5, 0.5), value, cov=matrix)
    reject(solve, 4, cov=indefinite, ridge=0.2)
    reject(check, 4, (0.5, 0.5), nan)
    reject(check, 4, (nan, 0.5), 0.625)


if __name__ == "__main__":
    portfolios()
    cross_check()
    invalid_data()
    print("组合 QP 通过　六个门槛、等价最优解、预算线唯一解、岭惩罚、错误输入与 784 组解析对照")
