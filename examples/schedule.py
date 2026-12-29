"""第 16、21、22 章与项目 A。运行 python examples/schedule.py。"""
from ortools.sat.python import cp_model
if __package__:
    from .workshop import NOW, read_tasks, edd, timeline, cost, candidates, validate
else:
    from workshop import NOW, read_tasks, edd, timeline, cost, candidates, validate


def optimize(tasks, outage, seconds=None):
    """返回候选表、求解状态与成本下界。只有给定时限时才接受未证最优。"""
    validate(tasks)
    model = cp_model.CpModel()
    # 即使等到停机结束、工序全部释放，再逐道串行加工，也可在这个界内完工。
    latest = max([6] + [t["release"] for t in tasks.values()])
    horizon = latest + sum(t["duration"] for t in tasks.values())
    max_cost = horizon * sum(t["weight"] for t in tasks.values() if t["operation"] == "2")
    if (horizon > cp_model.INT_MAX // 2 or max_cost > cp_model.INT_MAX
            or any(t["due"] > cp_model.INT_MAX for t in tasks.values())):
        raise ValueError("时间或费用超出 CP-SAT 整数范围，请检查单位")
    start, end, resources, terms = {}, {}, {}, []
    for op, t in sorted(tasks.items()):
        start[op] = model.new_int_var(max(NOW, t["release"]), horizon, "s" + op)
        end[op] = model.new_int_var(NOW, horizon, "e" + op)
        interval = model.new_interval_var(start[op], t["duration"], end[op], op)
        resources.setdefault(t["machine"], []).append(interval)
        if t["fixture"]:
            resources.setdefault("fixture", []).append(interval)
        if t["operation"] == "2":
            late = model.new_int_var(0, horizon, "late" + op)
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
    model.minimize(sum(terms))
    solver = cp_model.CpSolver()
    solver.parameters.num_search_workers = 1  # 减少并行搜索造成的并列解差异。
    if seconds is not None:
        if not 0 < seconds < float("inf"):
            raise ValueError("求解时间上限必须为正有限秒数")
        solver.parameters.max_time_in_seconds = seconds
    status = solver.solve(model)
    if seconds is not None and status == cp_model.UNKNOWN:
        # 此时无可用排程。拖期非负，所以 0 仍是有效下界。
        return None, "UNKNOWN", 0
    if status != cp_model.OPTIMAL and not (seconds is not None and status == cp_model.FEASIBLE):
        raise RuntimeError(f"未证最优，状态为 {solver.status_name(status)}")
    plan = {op: (solver.value(start[op]), solver.value(end[op])) for op in start}
    return plan, solver.status_name(status), int(solver.best_objective_bound)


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
    ends = {op: b for op, _, b in rows}
    starts = sorted({a for _, a, _ in rows})
    occupied = set()
    for op, a, b in rows:
        r = tasks[op]
        if a < max(NOW, r["release"]) or b - a != r["duration"]:
            raise AssertionError((op, "开工时刻或工时有误"))
        if r["operation"] == "2" and a < ends.get(r["job"] + "1", NOW):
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
