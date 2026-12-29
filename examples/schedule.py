"""第 16、21、22 章与项目 A。运行 python examples/schedule.py。"""
from sys import float_info

from ortools.sat.python import cp_model
if __package__:
    from .workshop import COMPLETED, NOW, read_tasks, edd, timeline, cost, candidates, validate
else:
    from workshop import COMPLETED, NOW, read_tasks, edd, timeline, cost, candidates, validate

MAX_EXACT = 2**53  # binary64 在 [0, 2**53] 内能逐个精确表示整数。


def optimize(tasks, outage, seconds=None):
    """返回候选表、求解状态与成本下界。只有给定时限时才接受未证最优。"""
    validate(tasks)
    if seconds is not None and (type(seconds) not in (int, float) or not 0 < seconds <= float_info.max):
        raise ValueError("求解时间上限必须为正有限秒数")
    # 即使等到停机结束、工序全部释放，再逐道串行加工，也可在这个界内完工。
    latest = max([6] + [t["release"] for t in tasks.values()])
    horizon = latest + sum(t["duration"] for t in tasks.values())
    # 用 Python 整数先界定整个目标域，不能只检查最终找到的候选。
    max_late = {op: max(0, horizon - t["due"]) for op, t in tasks.items() if t["operation"] == "2"}
    max_cost = sum(tasks[op]["weight"] * limit for op, limit in max_late.items())
    if (horizon > MAX_EXACT or max_cost > MAX_EXACT
            or any(max(t["due"], t["weight"]) > MAX_EXACT for t in tasks.values())):
        raise ValueError("排程时域、交期、权重和总拖期费用上界均须 ≤ 2**53，请检查单位")

    model = cp_model.CpModel()
    start, end, resources, terms = {}, {}, {}, []
    for op, t in sorted(tasks.items()):
        start[op] = model.new_int_var(max(NOW, t["release"]), horizon, "s" + op)
        end[op] = model.new_int_var(NOW, horizon, "e" + op)
        interval = model.new_interval_var(start[op], t["duration"], end[op], op)
        resources.setdefault(t["machine"], []).append(interval)
        if t["fixture"]:
            resources.setdefault("fixture", []).append(interval)
        if t["operation"] == "2":
            late = model.new_int_var(0, max_late[op], "late" + op)
            model.add_max_equality(late, [0, end[op] - t["due"]])
            terms.append(t["weight"] * late)

    for op, t in sorted(tasks.items()):
        prev = t["job"] + "1"
        if t["operation"] == "2" and prev in tasks:
            model.add(start[op] >= end[prev])
    if outage:
        resources.setdefault("M2", []).append(model.new_fixed_size_interval_var(2, 4, "outage"))
    for intervals in resources.values():
        model.add_no_overlap(intervals)
    objective = sum(terms)
    model.minimize(objective)
    problem = model.validate()  # 单项精确也不能保证各变量的域合计满足求解器限制。
    if problem:
        raise ValueError(f"超出 CP-SAT 模型支持范围或模型有误，{problem}")
    solver = cp_model.CpSolver()
    solver.parameters.num_search_workers = 1  # 减少并行搜索造成的并列解差异。
    solver.parameters.absolute_gap_limit = 0.0
    solver.parameters.relative_gap_limit = 0.0
    if seconds is not None:
        solver.parameters.max_time_in_seconds = seconds
    status = solver.solve(model)
    if seconds is not None and status == cp_model.UNKNOWN:
        # 此时无可用排程。拖期非负，所以 0 仍是有效下界。
        return None, "UNKNOWN", 0
    if status != cp_model.OPTIMAL and not (seconds is not None and status == cp_model.FEASIBLE):
        raise RuntimeError(f"未证最优，状态为 {solver.status_name(status)}")
    plan = {op: (solver.value(start[op]), solver.value(end[op])) for op in start}
    score = check([(op, *span) for op, span in plan.items()], tasks, outage)
    if solver.value(objective) != score:
        raise RuntimeError("模型整数目标与独立验算不一致")
    # 本模型是无偏移、无缩放的整数最小化。直接取整数界，避免转换浮点报告。
    lower = max(0, solver.response_proto.inner_objective_lower_bound)
    if lower > score or (status == cp_model.OPTIMAL and lower != score):
        raise RuntimeError("求解状态、整数下界与独立验算不一致")
    return plan, solver.status_name(status), score if status == cp_model.OPTIMAL else lower


def solve(tasks, outage):
    """四个手算情景要求最优性证明。"""
    plan, _, _ = optimize(tasks, outage)
    return plan


def check(rows, tasks, outage):
    """直接检查排程行。只用工单和时间，不访问求解器模型。"""
    validate(tasks)
    rows = list(rows)
    if len(rows) != len(tasks) or {op for op, _, _ in rows} != set(tasks):
        raise AssertionError("工序遗漏、重复或编号错误")
    if any(type(a) is not int or type(b) is not int for _, a, b in rows):
        raise AssertionError("起止时刻须为整数")
    ends = COMPLETED.copy()
    ends.update((op, b) for op, _, b in rows)
    starts = sorted({a for _, a, _ in rows})
    occupied = set()
    for op, a, b in rows:
        r = tasks[op]
        if a < max(NOW, r["release"]) or b - a != r["duration"]:
            raise AssertionError((op, "开工时刻或工时有误"))
        if r["operation"] == "2" and a < ends[r["job"] + "1"]:
            raise AssertionError((op, "前序未完成"))
        if outage and r["machine"] == "M2" and a < 6:
            raise AssertionError((op, "停机", a))
        # 本例逐格查。长工序只需查各段起点，重叠一定始于其中一个起点。
        ticks = range(a, b) if b - a <= len(rows) else (t for t in starts if a <= t < b)
        for t in ticks:
            for key in [r["machine"]] + (["fixture"] if r["fixture"] else []):
                if (key, t) in occupied:
                    raise AssertionError((op, key, t))
                occupied.add((key, t))
    return sum(r["weight"] * max(0, ends[k] - r["due"])
               for k, r in tasks.items() if r["operation"] == "2")


if __name__ == "__main__":
    for outage, rush in [(False, False), (True, False), (False, True), (True, True)]:
        tasks = read_tasks(rush)
        optimum = min(cost(p, tasks) for p in candidates(tasks, outage))
        print(f"停机={outage}，插单={rush}，穷举最优值 {optimum}")
        for name, plan in [("最早交期", edd(tasks, outage)), ("CP-SAT", solve(tasks, outage))]:
            rows = [(op, a, b) for op, (a, b) in plan.items()]
            value = check(rows, tasks, outage)
            if name == "CP-SAT":
                assert value == optimum
            print(f"  {name}  {value}　{timeline(plan)}")
