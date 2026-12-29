"""项目 A。运行 python examples/replay.py [导出目录]，默认写入 outputs。"""
import argparse
import csv
from itertools import combinations
from pathlib import Path

if __package__:
    from .schedule import solve
    from .workshop import edd, read_tasks, read_csv, source_rows, integer
else:
    from schedule import solve
    from workshop import edd, read_tasks, read_csv, source_rows, integer

FIELDS = ("job", "operation", "machine", "start", "end")


def export(path, tasks, plan):
    with path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(FIELDS)
        for op, (start, end) in sorted(plan.items()):
            t = tasks[op]
            writer.writerow([t["job"], t["operation"], t["machine"], start, end])


def index(rows):
    table = {}
    for r in rows:
        if not {"job", "operation"} <= r.keys():
            raise ValueError("缺少工单号或工序号")
        key = (r["job"], r["operation"])
        if key in table:
            raise ValueError(f"重复工序 {key}")
        table[key] = r
    return table


def verify(rows, outage, rush):
    """独立读取工艺路线，用区间两两相交判定冲突，全部合格后才计分。"""
    source = index(source_rows())
    jobs = "ABCD" if rush else "ABC"
    required = {(j, k) for j in jobs for k in "12"}
    if required - source.keys():
        raise ValueError(f"原表缺少工序 {required - source.keys()}")
    # 时刻 2 已完工的三道工序无需再次派工。
    ends = {(j, "1"): 2 for j in "ABC"}
    pending = required - ends.keys()
    plan = index(rows)
    if pending != plan.keys():
        raise ValueError(f"缺失 {pending - plan.keys()}，多余 {plan.keys() - pending}")

    usage = {"M2": [(2, 6, "停机")]} if outage else {}
    for key, row in plan.items():
        task = source[key]
        name = "".join(key)
        if row.keys() != set(FIELDS):
            raise ValueError(f"{name} 排程字段有误")
        machine = row["machine"]
        start = integer(row["start"], name + " start")
        end = integer(row["end"], name + " end")
        if machine != task["machine"]:
            raise ValueError(f"{name} 机台错误")
        if start < max(2, task["release"]):
            raise ValueError(f"{name} 开工过早")
        if end <= start or end - start != task["duration"]:
            raise ValueError(f"{name} 工时错误")
        ends[key] = end
        block = (start, end, name)
        usage.setdefault(machine, []).append(block)
        if task["fixture"]:
            usage.setdefault("治具", []).append(block)

    for job in jobs:
        if int(plan[job, "2"]["start"]) < ends[job, "1"]:
            raise ValueError(f"{job} 前序尚未完成")
    for resource, blocks in usage.items():
        for (a, b, x), (c, d, y) in combinations(blocks, 2):
            left, right = max(a, c), min(b, d)
            if left < right:
                raise ValueError(f"{resource} 冲突 {x} 与 {y} [{left},{right})")

    total = 0
    for job in jobs:
        last = source[job, "2"]
        late = max(0, ends[job, "2"] - last["due"])
        total += last["weight"] * late
    return total


def reject_change(path, job, earlier, outage, reason):
    # 在内存副本中平移一段，保留原始 CSV。
    rows = read_csv(path)
    verify(rows, outage, rush=False)
    row = index(rows).get((job, "2"))
    if row is None:
        raise ValueError(f"没有可供修改的 {job}2")
    for key in ("start", "end"):
        row[key] = str(int(row[key]) - earlier)
    try:
        verify(rows, outage, rush=False)
    except ValueError as error:
        if reason not in str(error):
            raise
        print("拒绝", error)
    else:
        raise RuntimeError(f"漏查{reason}冲突")


def dispatch(candidate, baseline, outage, rush):
    # None 模拟到时仍没有候选表。回退也必须通过同一套验收。
    selected = baseline if candidate is None else candidate
    return selected, verify(read_csv(selected), outage, rush)


def main(directory):
    directory.mkdir(parents=True, exist_ok=True)
    for name, outage, rush in [("normal", False, False), ("outage", True, False),
                               ("rush", False, True), ("both", True, True)]:
        tasks = read_tasks(rush)
        scores = {}
        for method, planner in [("edd", edd), ("cp_sat", solve)]:
            path = directory / f"{name}_{method}.csv"
            export(path, tasks, planner(tasks, outage))
            scores[method] = verify(read_csv(path), outage, rush)
        base, best = scores["edd"], scores["cp_sat"]
        print(f"{name}  EDD {base}  CP-SAT {best}  减少 {base - best}")

    reject_change(directory / "normal_cp_sat.csv", "B", 1, False, "治具")
    reject_change(directory / "outage_cp_sat.csv", "A", 1, True, "停机")
    chosen, value = dispatch(None, directory / "rush_edd.csv", False, True)
    print(f"模拟超时，回退到 {chosen.name}，复核加权拖期 {value}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", nargs="?", type=Path, default=Path("outputs"))
    main(parser.parse_args().directory)
