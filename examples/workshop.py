"""项目 A 的小规模验算器。与 workshop.csv 放在同一目录，运行 python3 workshop.py。"""

import csv
from itertools import permutations
from pathlib import Path

NOW = 2  # 每格半小时，机台和治具占用区间为 [开始, 结束)


def read_tasks(rush):
    tasks = {}
    with Path(__file__).with_name("workshop.csv").open(encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            job, step = row["job"], row["operation"]
            if job == "D" and not rush:
                continue
            if job != "D" and step == "1":  # A1、B1、C1 已在时刻 2 完工
                continue
            for col in ("duration", "fixture", "release", "due", "weight"):
                row[col] = int(row[col])
            tasks[job + step] = row
    return tasks


def earliest(op, plan, tasks, outage):
    """按给定顺序追加工序。若前序尚未排入，该顺序不可用。"""
    task = tasks[op]
    start = max(NOW, task["release"])
    if outage and task["machine"] == "M2":
        start = max(start, 6)  # M2 在 [2, 6) 停机
    prev = task["job"] + "1"
    if task["operation"] == "2" and prev in tasks:
        if prev not in plan:
            return None
        start = max(start, plan[prev][1])
    for other, (_, end) in plan.items():
        prior = tasks[other]
        if task["machine"] == prior["machine"] or (task["fixture"] and prior["fixture"]):
            start = max(start, end)
    return start


def edd(tasks, outage):
    """每个时刻按交期、工单字母扫描，受阻就跳过，允许多道工序同时开工。"""
    order = sorted(tasks, key=lambda op: (tasks[op]["due"], op))
    plan = {}
    t = NOW
    while len(plan) < len(tasks):
        for op in order:
            if op in plan:
                continue
            start = earliest(op, plan, tasks, outage)
            if start is not None and start <= t:
                plan[op] = (t, t + tasks[op]["duration"])
        t += 1
    return plan


def cost(plan, tasks):
    assert plan.keys() == tasks.keys()
    return sum(r["weight"] * max(0, plan[op][1] - r["due"])
               for op, r in tasks.items() if r["operation"] == "2")


def candidates(tasks, outage):
    # 固定冲突顺序后，尽早开工不会增加拖期。本例最多枚举 5! 种顺序。
    for order in permutations(tasks):
        plan = {}
        for op in order:
            start = earliest(op, plan, tasks, outage)
            if start is None:
                break
            plan[op] = (start, start + tasks[op]["duration"])
        else:
            yield plan


def timeline(plan):
    return "  ".join(f"{op}[{start},{end})" for op, (start, end) in
                     sorted(plan.items(), key=lambda pair: (pair[1][0], pair[0])))


if __name__ == "__main__":
    for label, outage, rush, expected in [
        ("正常", False, False, (3, 2)),
        ("仅停机", True, False, (6, 6)),
        ("仅插单", False, True, (11, 3)),
        ("停机并插单", True, True, (19, 19)),
    ]:
        tasks = read_tasks(rush)
        base = edd(tasks, outage)
        best = min(candidates(tasks, outage), key=lambda p: cost(p, tasks))
        a, b = cost(base, tasks), cost(best, tasks)
        assert (a, b) == expected, (label, a, b)
        print(f"{label}　加权拖期减少 {a - b} 格")
        print(f"  最早交期优先 {a:2}　{timeline(base)}")
        print(f"  穷举最优     {b:2}　{timeline(best)}")
