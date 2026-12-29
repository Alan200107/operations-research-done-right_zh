"""第 14、19、20 章与项目 A。运行 python examples/schedule.py。"""
from ortools.sat.python import cp_model
from workshop import NOW, read_tasks, edd, timeline, cost, candidates


def solve(tasks, outage):
    model = cp_model.CpModel()
    # 即使等到停机结束再逐道串行加工，也可在这个界内完工。
    horizon = 6 + sum(t["duration"] for t in tasks.values())
    start, end, resources, terms = {}, {}, {}, []
    for op, t in tasks.items():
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

    for op in tasks:
        if op.endswith("2") and op[0] + "1" in tasks:
            model.add(start[op] >= end[op[0] + "1"])
    if outage:
        resources["M2"].append(model.new_fixed_size_interval_var(2, 4, "outage"))
    for intervals in resources.values():
        model.add_no_overlap(intervals)
    model.minimize(sum(terms))
    solver = cp_model.CpSolver()
    status = solver.solve(model)
    if status != cp_model.OPTIMAL:
        raise RuntimeError(f"未证最优，状态为 {solver.status_name(status)}")
    return {op: (solver.value(start[op]), solver.value(end[op])) for op in tasks}


def check(rows, tasks, outage):
    """直接检查排程行。只用工单和时间，不访问求解器模型。"""
    assert len(rows) == len(tasks) and {op for op, _, _ in rows} == set(tasks)
    ends = {op: b for op, _, b in rows}
    occupied = set()
    for op, a, b in rows:
        r = tasks[op]
        assert a >= max(NOW, r["release"]) and b - a == r["duration"], op
        if r["operation"] == "2":
            assert a >= ends.get(r["job"] + "1", NOW), op
        for t in range(a, b):
            assert not (outage and r["machine"] == "M2" and 2 <= t < 6), op
            for key in [r["machine"]] + (["fixture"] if r["fixture"] else []):
                assert (key, t) not in occupied, (op, key, t)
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
