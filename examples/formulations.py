"""第 14 章。默认运行 SciPy，--gurobi 运行四种模型并导出 LP、MPS 和 IIS。"""
from argparse import ArgumentParser
from math import isclose, isfinite
from numbers import Real
from pathlib import Path
from time import perf_counter

from scipy.optimize import Bounds, LinearConstraint, milp

CAP = (8, 7, 6)
FIX = (18, 14, 13)
UNIT = (1, 2, 3)
LINES = range(3)
DEMAND = 12
CASES = ("loose", "tight", "cover", "indicator")


def verify(x, z, objective, tol=1e-6):
    """按工单和设备容量复算，不依赖建模时的 M、割或求解器可行性标记。"""
    # 两个开关值的容差区间不能相交，否则 0.5 会同时接近 0 和 1。
    if not isinstance(tol, Real) or isinstance(tol, bool) or not 0 <= tol < 0.5:
        raise ValueError("容差须为 [0, 0.5) 内的有限实数")
    if len(x) != 3 or len(z) != 3 or not all(map(isfinite, [*x, *z, objective])):
        raise ValueError("返回值缺项或非有限")
    if any(min(abs(t), abs(t-1)) > tol for t in z):
        raise ValueError("开关不是整数")
    switches = [round(t) for t in z]
    if any(not -tol <= x[i] <= CAP[i]*switches[i]+tol for i in LINES):
        raise ValueError("关机生产或超过产能")
    cost = sum(UNIT[i]*x[i] + FIX[i]*switches[i] for i in LINES)
    if abs(sum(x)-DEMAND) > tol or not isclose(cost, objective, abs_tol=tol, rel_tol=0):
        raise ValueError("数量或成本不符")
    return cost


def scipy_case(case, integer=True, log=False):
    if case not in CASES[:3]:
        raise ValueError("这里仅比较显式线性约束")
    # 变量按 xA,xB,xC,zA,zB,zC 排列。每个版本都保留物理容量。
    rows = [LinearConstraint([1, 1, 1, 0, 0, 0], DEMAND, DEMAND)]
    for i in LINES:
        row = [0]*6
        row[i] = 1
        row[i+3] = -100 if case == "loose" else -CAP[i]
        rows.append(LinearConstraint(row, ub=0))
    if case == "cover":
        rows.append(LinearConstraint([0, 0, 0, 1, 1, 1], lb=2))
    result = milp([*UNIT, *FIX], integrality=[0]*3+[int(integer)]*3,
                  bounds=Bounds([0]*6, [*CAP, 1, 1, 1]), constraints=rows,
                  options={"disp": log, "time_limit": 10, "mip_rel_gap": 0.0})
    if integer and result.x is not None:
        verify(result.x[:3], result.x[3:], result.fun)
    return result


def build_gurobi(case, env, demand=DEMAND):
    import gurobipy as gp
    if case not in CASES:
        raise ValueError(case)
    model = gp.Model(case, env=env)
    x = model.addVars(LINES, ub={i: CAP[i] for i in LINES}, name="x")
    z = model.addVars(LINES, vtype=gp.GRB.BINARY, name="z")
    model.addConstr(x.sum() == demand, name="demand")
    if case == "indicator":
        for i in LINES:
            model.addGenConstrIndicator(z[i], False, x[i] == 0, name=f"off{i}")
    else:
        model.addConstrs((x[i] <= (100 if case == "loose" else CAP[i])*z[i]
                          for i in LINES), name="switch")
    if case == "cover":
        model.addConstr(z.sum() >= 2, name="at_least_two")
    model.setObjective(gp.quicksum(UNIT[i]*x[i]+FIX[i]*z[i] for i in LINES), gp.GRB.MINIMIZE)
    model.Params.Threads = 1
    model.Params.TimeLimit = 10
    model.Params.MIPGap = 0
    return model, x, z


def compare_gurobi(directory, log=False):
    import gurobipy as gp
    directory.mkdir(parents=True, exist_ok=True)
    with gp.Env(empty=True) as env:
        env.setParam("OutputFlag", int(log))
        env.start()
        print("Gurobi", gp.gurobi.version(), "case status cost bound gap nodes seconds violation")
        for case in CASES:
            model, x, z = build_gurobi(case, env)
            with model:
                for suffix in ("lp", "mps"):
                    model.write(str(directory/f"{case}.{suffix}"))
                model.optimize()
                cost = gap = violation = None
                if model.SolCount:
                    cost = verify([x[i].X for i in LINES], [z[i].X for i in LINES], model.ObjVal)
                    gap, violation = model.MIPGap, model.MaxVio
                bound = model.ObjBound if model.Status in (gp.GRB.OPTIMAL, gp.GRB.TIME_LIMIT) else None
                print(case, model.Status, cost, bound, gap, int(model.NodeCount),
                      round(model.Runtime, 6), violation)
        bad, _, _ = build_gurobi("tight", env, demand=22)
        with bad:
            bad.optimize()
            if bad.Status != gp.GRB.INFEASIBLE:
                raise RuntimeError("未确认不可行，不生成 IIS")
            bad.computeIIS()
            bad.write(str(directory/"capacity.ilp"))
            print("IIS", [c.ConstrName for c in bad.getConstrs() if c.IISConstr],
                  [v.VarName for v in bad.getVars() if v.IISUB])


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--gurobi", action="store_true")
    parser.add_argument("--log", action="store_true")
    parser.add_argument("--out", type=Path, default=Path("outputs/models"))
    args = parser.parse_args()
    print("SciPy case LP cost bound gap nodes seconds")
    for case in CASES[:3]:
        lp = scipy_case(case, integer=False)
        start = perf_counter()
        mip = scipy_case(case, log=args.log)
        elapsed = perf_counter()-start
        if not lp.success or not mip.success:
            raise RuntimeError((case, lp.message, mip.message))
        print(case, round(lp.fun, 6), round(mip.fun, 6), mip.mip_dual_bound, mip.mip_gap,
              mip.mip_node_count, round(elapsed, 6))
    if args.gurobi:
        compare_gurobi(args.out, args.log)


if __name__ == "__main__":
    main()
