"""从仓库根目录运行 python -B -O -m reader.check_bounds。"""
from unittest.mock import patch

from ortools.sat.python import cp_model

from examples import benchmark, schedule, workshop
from reader.check import require
from reader.check_workshop import reject


def precision():
    tasks = workshop.read_tasks(False)

    def one(weight, at=6):
        return {"A2": dict(tasks["A2"], duration=1, release=at, due=at, weight=weight)}

    edge = 2**53
    large = one(edge + 3, at=2)
    exact = schedule.check([("A2", 2, 3)], large, False)
    require(exact == 9007199254740995 and int(float(exact)) == exact + 1, "未复现浮点上舍入")
    for invalid in (large, one(edge + 1), one(1, edge), {"A2": dict(tasks["A2"], due=edge+1)}):
        reject(ValueError, "2**53", schedule.optimize, invalid, False)
    # H=8，两个最大拖期均为 1。每项单独可表示，总和超限。
    pair = {k: dict(tasks[k], duration=1, due=7, weight=edge//2 + 1) for k in ("A2", "B2")}
    reject(ValueError, "2**53", schedule.optimize, pair, False)
    # H 恰取边界，目标恒为零。变量数量过多仍会超出 CP-SAT 的整模型限制。
    many = benchmark.generate(205, 42)
    release = edge - sum(r["duration"] for r in many.values())
    for row in many.values():
        row.update(release=release, due=0, weight=0)
    reject(ValueError, "CP-SAT 模型", schedule.optimize, many, False)
    for w in (0, 1, edge-1, edge):
        plan, status, bound = schedule.optimize(one(w), False)
        require(plan == {"A2": (6, 7)} and status == "OPTIMAL"
                and type(bound) is int and bound == w, f"边界成本 {w}")
    print("整数界通过　9007199254740995 舍入后多 1，拒绝越界输入，含总成本检查")


def statuses():
    for outage, rush, expected in [(False, False, 2), (True, False, 6),
                                    (False, True, 3), (True, True, 19)]:
        tasks = workshop.read_tasks(rush)
        for seconds in (None, 2):
            plan, status, lower = schedule.optimize(tasks, outage, seconds)
            require(status == "OPTIMAL" and lower == expected == workshop.cost(plan, tasks),
                    f"早班成本 {expected} 或最优证明有误")
    tasks = benchmark.generate(4, 41)
    for seconds in (0, -1, True, "1", float("inf"), float("nan"), 10**400):
        reject(ValueError, "秒数", schedule.optimize, tasks, True, seconds)
    require(schedule.optimize(tasks, True, 1e-9) == (None, "UNKNOWN", 0), "无候选时误报解或界")
    report = benchmark.compare(4, 41, 1e-9)
    cp = report[-1]
    require(cp["status"] == "UNKNOWN" and cp["timed_out"] == 1 and cp["feasible"] == 0
            and all(cp[k] is None for k in ("weighted_tardiness", "makespan", "gap"))
            and all(row["lower_bound"] == 0 for row in report), "空候选的计分或共享界有误")

    # 固定搜索在首解处停止，不依靠机器速度正好卡在找到解和证优之间。
    solve = cp_model.CpSolver.solve

    def first_solution(solver, model):
        solver.parameters.cp_model_presolve = False
        solver.parameters.stop_after_first_solution = True
        return solve(solver, model)

    with patch.object(cp_model.CpSolver, "solve", first_solution):
        plan, status, lower = schedule.optimize(tasks, True, 2)
    optimum = min(workshop.cost(p, tasks) for p in workshop.candidates(tasks, True))
    score = schedule.check([(op, *v) for op, v in plan.items()], tasks, True)
    require(status == "FEASIBLE" and type(lower) is int and 0 < lower <= optimum < score,
            f"限时界或状态错误 {status} {lower} {optimum} {score}")
    with patch.object(schedule, "check", return_value=0) as wrong:
        reject(RuntimeError, "独立验算", schedule.optimize, tasks, True)
        wrong.assert_called_once()
    print(f"求解状态通过　OPTIMAL 2/6/3/19，FEASIBLE 下界 {lower} ≤ 穷举 {optimum} < 首解 {score}，UNKNOWN 无表、下界 0")


if __name__ == "__main__":
    precision()
    statuses()
