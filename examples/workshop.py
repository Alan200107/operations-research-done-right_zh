"""项目 A 的小规模验算器。与 workshop.csv 放在同一目录，运行 python3 workshop.py。"""

import csv
from itertools import permutations
from pathlib import Path

NOW = 2  # 每格半小时，机台和治具占用区间为 [开始, 结束)
COMPLETED = {"A1": NOW, "B1": NOW, "C1": NOW}  # 仅这三道工序有早班完工记录
NUMBERS = ("duration", "fixture", "release", "due", "weight")
FIELDS = ("job", "operation", "machine", *NUMBERS)
SOURCE = Path(__file__).with_name("workshop.csv")


def read_csv(path):
    """保留所有行，先查重复表头和错列，避免 DictReader 静默覆盖数据。"""
    with Path(path).open(encoding="utf-8-sig", newline="") as f:
        reader = csv.reader(f)
        fields = next(reader, [])
        if not fields or len(set(fields)) != len(fields):
            raise ValueError(f"{path} 表头为空或重复")
        return [dict(zip(fields, row, strict=True)) for row in reader if row]


def integer(value, field):
    if type(value) is int or (isinstance(value, str) and value.isdecimal()):
        return int(value)
    raise ValueError(f"{field} 应为整数，收到 {value!r}")


def validate(tasks):
    """待排表中不能再次安排早班已经完成的工序。"""
    repeated = COMPLETED.keys() & tasks.keys()
    if repeated:
        raise ValueError(f"已完工工序混入待排表 {sorted(repeated)}")
    _validate_rows(tasks)


def _validate_rows(tasks):
    """每单两道工序。只有早班记录能补足省略的前序。"""
    if not tasks:
        raise ValueError("工序表为空")
    for op, row in tasks.items():
        if (set(row) != set(FIELDS) or row["operation"] not in ("1", "2")
                or not isinstance(row["job"], str) or not row["job"].strip()
                or op != row["job"] + row["operation"]):
            raise ValueError(f"{op} 工序字段或编号有误")
        if row["machine"] not in ("M1", "M2", "M3"):
            raise ValueError(f"{op} 未知机台")
        if any(type(row[k]) is not int or row[k] < 0 for k in NUMBERS):
            raise ValueError(f"{op} 参数须为非负整数")
        if row["duration"] == 0 or row["fixture"] > 1:
            raise ValueError(f"{op} 工时须为正，治具用量须为 0 或 1")
        first, last = row["job"] + "1", row["job"] + "2"
        if first not in tasks and first not in COMPLETED:
            raise ValueError(f"缺少前序 {first}")
        if last not in tasks:
            raise ValueError(f"缺少末道工序 {last}")


def source_rows(path=SOURCE):
    """项目 A 完整工艺表，不按情景过滤。"""
    rows = read_csv(path)
    if not rows or set(rows[0]) != set(FIELDS):
        raise ValueError("工单表缺少数据或字段有误")
    raw = {}
    for row in rows:
        op = row["job"] + row["operation"]
        if op in raw:
            raise ValueError(f"重复工序 {op}")
        for col in NUMBERS:
            row[col] = integer(row[col], f"{op} {col}")
        raw[op] = row
    expected = {j + k for j in "ABCD" for k in "12"}
    if raw.keys() != expected:
        raise ValueError(f"缺失 {expected - raw.keys()}，多余 {raw.keys() - expected}")
    _validate_rows(raw)
    for j in "ABCD":
        if any(raw[j+"1"][k] != raw[j+"2"][k] for k in ("release", "due", "weight")):
            raise ValueError(f"{j} 两道工序的释放时刻、交期或权重不一致")
    history = [raw[j+"1"] for j in "ABC"]
    if (any(r["duration"] != NOW or r["release"] for r in history)
            or len({r["machine"] for r in history}) != 3
            or sum(r["fixture"] for r in history) > 1):
        raise ValueError("A1、B1、C1 无法在 [0,2) 同时完成")
    return rows


def read_tasks(rush):
    # 仅保留重排起点以后待处理的工序，按编号排序以消除原表行序的影响。
    tasks = {}
    for row in source_rows():
        if row["job"] == "D":
            if not rush:
                continue
        elif row["operation"] == "1":
            continue
        tasks[row["job"] + row["operation"]] = row
    return dict(sorted(tasks.items()))


def earliest(op, plan, tasks, outage):
    """按给定顺序追加工序。若前序尚未排入，该顺序不可用。"""
    task = tasks[op]
    start = max(NOW, task["release"])
    if outage and task["machine"] == "M2":
        start = max(start, 6)  # M2 在 [2, 6) 停机
    prev = task["job"] + "1"
    if task["operation"] == "2":
        if prev in tasks:
            if prev not in plan:
                return None
            start = max(start, plan[prev][1])
        elif prev not in COMPLETED:
            raise ValueError(f"缺少前序 {prev}")
    for other, (_, end) in plan.items():
        prior = tasks[other]
        if task["machine"] == prior["machine"] or (task["fixture"] and prior["fixture"]):
            start = max(start, end)
    return start


def dispatch(tasks, outage, priority):
    """先选最早能开工的工序，再按给定优先级和编号打破平局。"""
    validate(tasks)
    order = sorted(tasks, key=lambda op: (priority(tasks[op]), op))
    plan = {}
    while len(plan) < len(tasks):
        # 跳过无人能开工的空档。并列时 min 保留优先级排序中的第一项。
        starts = [(op, earliest(op, plan, tasks, outage)) for op in order if op not in plan]
        ready = [(op, t) for op, t in starts if t is not None]
        if not ready:
            raise ValueError("剩余工序都在等待前序，无法继续排程")
        op, t = min(ready, key=lambda pair: pair[1])
        plan[op] = (t, t + tasks[op]["duration"])
    return plan


def edd(tasks, outage):
    """同一时刻能开工的工序按最早交期优先。"""
    return dispatch(tasks, outage, lambda task: task["due"])


def cost(plan, tasks):
    """仅给已校验的工单与完整排程计分，可行性由 schedule.check 独立检查。"""
    if plan.keys() != tasks.keys():
        raise ValueError("排程与待排工序不一致")
    return sum(r["weight"] * max(0, plan[op][1] - r["due"])
               for op, r in tasks.items() if r["operation"] == "2")


def candidates(tasks, outage):
    # 固定冲突顺序后，尽早开工不会增加拖期。本例最多枚举 5! 种顺序。
    validate(tasks)
    for order in permutations(sorted(tasks)):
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
