"""项目 A。python examples/benchmark.py [输出目录]，省略目录时仅打印汇总。"""
import argparse
import csv
from fractions import Fraction
from pathlib import Path
from random import Random
from statistics import mean
from time import perf_counter

if __package__:
    from .schedule import check, optimize, solve
    from .workshop import NOW, candidates, cost, dispatch, earliest, edd
else:
    from schedule import check, optimize, solve
    from workshop import NOW, candidates, cost, dispatch, earliest, edd

SIZES = (4, 20, 50, 100)
SEEDS = (41, 42, 43)


def generate(size, seed):
    """从时刻 2 起，三台机器、单套治具，每单两道工序都未加工。"""
    rng = Random(seed)
    tasks = {}
    for i in range(1, size + 1):
        job = f"J{i:03d}"
        machines = rng.sample(("M1", "M2", "M3"), 2)
        durations = [rng.randint(1, 4) for _ in machines]
        release = NOW + rng.randint(0, size // 5)
        due = release + sum(durations) + rng.randint(0, 2 * size)
        weight = rng.randint(1, 5)
        for k, machine, duration in zip("12", machines, durations):
            tasks[job + k] = dict(job=job, operation=k, machine=machine,
                                  duration=duration, fixture=rng.randrange(2),
                                  release=release, due=due, weight=weight)
    return tasks


def swap_search(tasks, outage):
    """对 EDD 派工序列从左到右扫描一轮。每次交换后重排时间，严格改善才接受。"""
    best = edd(tasks, outage)
    order = list(best)  # 字典保留派工顺序
    for i in range(len(order) - 1):
        trial = order.copy()
        trial[i], trial[i + 1] = trial[i + 1], trial[i]
        plan = {}
        for op in trial:
            start = earliest(op, plan, tasks, outage)
            if start is None:  # 把后序移到了前序之前
                break
            plan[op] = start, start + tasks[op]["duration"]
        else:
            if cost(plan, tasks) < cost(best, tasks):
                best, order = plan, trial
    return best


RULES = {
    "EDD": edd,
    "SPT": lambda t, o: dispatch(t, o, lambda r: r["duration"]),
    "Greedy": lambda t, o: dispatch(t, o, lambda r: -Fraction(r["weight"], r["duration"])),
    "Swap": swap_search,
}


def properties():
    """三单六道工序，每例最多 6! 种排列。用穷举和独立检查器交叉验证。"""
    for seed in range(8):
        tasks, outage = generate(3, seed), bool(seed % 2)
        optimum = min(cost(p, tasks) for p in candidates(tasks, outage))
        plan = solve(tasks, outage)
        rows = [(op, a, b) for op, (a, b) in plan.items()]
        if check(rows, tasks, outage) != optimum or check(rows[::-1], tasks, outage) != optimum:
            raise AssertionError((seed, "最优值或行序不变性错误"))
        try:
            check(rows + rows[:1], tasks, outage)
        except AssertionError:
            pass
        else:
            raise AssertionError((seed, "未拒绝重复工序"))
        doubled = {op: dict(t, weight=2 * t["weight"]) for op, t in tasks.items()}
        if cost(solve(doubled, outage), doubled) != 2 * optimum:
            raise AssertionError((seed, "全部权重翻倍时最优值也应翻倍"))
    print("8 个小例通过：穷举、行序、重复工序、权重缩放")


def compare(size, seed, seconds):
    tasks = generate(size, seed)
    outage = True
    records = []
    for method in [*RULES, "CP-SAT"]:
        start = perf_counter()
        if method == "CP-SAT":
            plan, status, bound = optimize(tasks, outage, seconds)
        else:
            plan, status = RULES[method](tasks, outage), "RULE"
        elapsed = perf_counter() - start
        value = makespan = None
        if plan is not None:
            rows = [(op, a, b) for op, (a, b) in plan.items()]
            value = check(rows, tasks, outage)  # 不合格立即报错，不纳入均值
            makespan = max(end for _, end in plan.values())
        records.append(dict(size=size, seed=seed, method=method, status=status,
                            feasible=int(plan is not None), timed_out=int(status in ("FEASIBLE", "UNKNOWN")),
                            weighted_tardiness=value, makespan=makespan,
                            seconds=round(elapsed, 6), limit=seconds if method == "CP-SAT" else None))
    # 用同一模型的有效下界给五种排程打分，规则本身并未给出最优性证明。
    for row in records:
        value = row["weighted_tardiness"]
        if value is not None and (bound > value or (row["status"] == "OPTIMAL" and value != bound)):
            raise AssertionError((size, seed, "求解界与验解结果矛盾"))
        row["lower_bound"] = bound
        row["gap"] = None if value is None else (value - bound) / max(1, value)
    return records


def summarize(records):
    groups = {}
    for row in records:
        groups.setdefault((row["size"], row["method"]), []).append(row)
    for (size, method), group in groups.items():
        complete = all(r["feasible"] for r in group)
        summary = {"size": size, "method": method, "runs": len(group)}
        for field in ("feasible", "timed_out", "seconds"):
            summary[field + "_mean"] = round(mean(r[field] for r in group), 6)
        for field in ("weighted_tardiness", "makespan", "gap"):
            summary[field + "_mean"] = round(mean(r[field] for r in group), 6) if complete else None
        yield summary


def save(path, rows):
    with path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def main(directory, seconds):
    properties()
    records = []
    for size in SIZES:
        for seed in SEEDS:
            records.extend(compare(size, seed, seconds))
    summary = list(summarize(records))
    print("工单数 方法 验解通过率 超时率 平均秒数 平均加权拖期 平均最大完工时刻 平均间隙")
    for row in summary:
        print(*(v if v is not None else "—" for k, v in row.items() if k != "runs"))
    print(f"{len(records)} 条实验记录，{len(summary)} 行汇总")
    if directory is not None:
        directory.mkdir(parents=True, exist_ok=True)
        save(directory / "benchmark.csv", records)
        save(directory / "summary.csv", summary)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", nargs="?", type=Path)
    parser.add_argument("--seconds", type=float, default=0.2, help="每例 CP-SAT 搜索的秒数上限")
    args = parser.parse_args()
    main(args.directory, args.seconds)
