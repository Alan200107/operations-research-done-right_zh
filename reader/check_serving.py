"""运行 python -m reader.check_serving。使用合成数据核对项目 C 与独立实作的数值。"""
import csv
from dataclasses import replace
from pathlib import Path
from unittest.mock import patch

from examples import serving
from examples.serving import Job, Row, RULES, audit, report, simulate, trace, verify

ROOT = Path(__file__).resolve().parents[1]


def expect(ok, label):
    if not ok:
        raise AssertionError(label)


def rejects(label, fn, *args, **kwargs):
    try:
        fn(*args, **kwargs)
    except ValueError:
        return
    raise AssertionError("未拒绝 " + label)


def counterexamples():
    for q in (0, -1, 1.01, float("nan")):
        rejects("越界的分位水平", serving.quantile, [1, 2], q)
    expect(serving.quantile(reversed(range(1, 101)), .07) == 7, "分位点进位错误")
    expect(serving.quantile([3, 1], 1) == 3, "最大值错误")
    expect(serving.quantile([], .95) is None, "无有效样本时应返回 None")
    base = [Job(0, 8, 1)]
    later = [Job(1000, 8, 1)]
    row = Row(0, 1000, 1006, 1006)
    score = report(base, [1], [Row(0, 0, 6, 6)])
    shifted = report(later, [1], [row])
    idle = report(later, [1], [row], window_start=0)
    expect(score == shifted == (6, 6, None, None, 1000/6), "单词请求与时钟平移")
    expect(idle == (*score[:4], 1000/1006), "前置空闲")
    for t in (-1, 1001, 0.5, False):
        rejects("观测起点", report, later, [1], [row], window_start=t)
    for invalid in ([], [row, row], [replace(row, start=999)], [replace(row, first=1007)],
                    [replace(row, end=1007)], [replace(row, idx=-1)]):
        rejects("事件覆盖或时间", report, later, [1], invalid)
    pair = [Job(0, 8, 1)]*2
    rows = [Row(0, 0, 8, 8), Row(1, 0, 8, 8)]
    verify(pair, [1, 1], rows, kv=80)
    rejects("KV 少一个槽", verify, pair, [1, 1], rows, kv=79)
    rejects("两批重叠", verify, pair, [1, 1], [Row(0, 0, 6, 6), Row(1, 5, 11, 11)])
    # 同时到达者按原行号破平局，行序本身不代表派工顺序。
    feasible = [Row(1, 0, 6, 6), Row(0, 6, 12, 12)]
    verify(pair, [1, 1], feasible, kv=40)
    rejects("FCFS 倒序", audit, pair, [1, 1], feasible, "FCFS", kv=40)
    # 输入为整数，预填充的上取整不能先转浮点。
    p = 2**53 + 1
    large = [Job(0, p, 1), Job(0, p-1, 1)]
    plan = simulate(large, [1, 1], "SJF", kv=p+32)
    audit(large, [1, 1], plan, "SJF", kv=p+32)
    expect(plan[0].idx == 1 and plan[1].first-plan[1].start == 5+2**51, "整数上取整")
    guard = simulate([Job(0, 48, 32), Job(1, 8, 1)], [32, 1], "Guard")
    expect(guard[1].start-1 == 108, "Guard 阈值不是硬上限")
    print(f"R1　单请求原点与平移 {score[-1]:.4f} / {shifted[-1]:.4f}，含前置空闲 {idle[-1]:.4f}，Guard 等待 108 ms")


def compare():
    # 固定时刻 0 的可见字段，改变真长和未来请求。后续时间可变，首次选择必须不变。
    prefix = [Job(0, 24, 1), Job(0, 8, 2)]
    expected = {"FCFS": {0}, "SJF": {1}, "Guard": {1}, "Batch": {0, 1}}
    for future, actual in [(Job(1, 8, 1), [1, 3, 1]), (Job(100, 48, 32), [32, 1, 32])]:
        jobs = [*prefix, future]
        for rule, first in expected.items():
            rows = simulate(jobs, actual, rule)
            audit(jobs, actual, rows, rule)
            expect({r.idx for r in rows if r.start == 0} == first, (rule, "初次派工使用了未知信息"))
    for seed in range(32):
        tasks, lengths = trace(24, n=16, seed=seed)
        for rule in RULES:
            for kv in (80, 120, 192, 256):
                plan = simulate(tasks, lengths, rule, kv)
                a = report(tasks, lengths, plan, rule=rule, kv=kv)
                moved = [replace(j, arrival=j.arrival+1000) for j in tasks]
                result = simulate(moved, lengths, rule, kv)
                b = report(moved, lengths, reversed(result), rule=rule, kv=kv)
                c = report(moved, lengths, result, rule=rule, kv=kv, window_start=0)
                expect(a == b and c[:4] == a[:4] and c[4] < a[4], (seed, rule, kv))
    # 直接从教材的基准表提取版本化预期值，检查所有分位数与吞吐。
    book = (ROOT/"projects/C.md").read_text(encoding="utf-8")
    found = {}
    for line in book.splitlines():
        cols = [c.strip() for c in line.strip("|").split("|")]
        if len(cols) != 7 or cols[1] not in RULES or cols[0] not in ("8", "16", "24"):
            continue
        rate, rule = int(cols[0]), cols[1]
        tasks, lengths = trace(rate)
        plan = simulate(tasks, lengths, rule)
        # 切断调度器后，独立审计正确标签与另外三种标签。
        with patch.object(serving, "simulate", side_effect=AssertionError("重跑了仿真")), \
             patch.object(serving, "choose", side_effect=AssertionError("重用了派工器")):
            scores = report(tasks, lengths, reversed(plan), rule=rule)
            for other in RULES:
                if other != rule:
                    rejects(f"{rate} {rule} 错标为 {other}", audit, tasks, lengths, plan, other)
        expect([round(x, 2) for x in scores] == list(map(float, cols[2:])), (rate, rule, scores))
        expect((rate, rule) not in found, "基准表重复")
        found[rate, rule] = plan, scores
    expect(len(found) == 12, "基准表缺行")
    first, s = found[16, "FCFS"]
    guard, t = found[16, "Guard"]
    starts = {r.idx: r.start for r in first}
    expect(s == t and sum(a.idx != b.idx for a, b in zip(first, guard)) == 90
           and sum(r.start != starts[r.idx] for r in guard) == 91, "相同指标下的派工差异")
    print("512 组平移、乱序与窗口对照，基准表 12 行通过，独立拒绝 36 个错误标签")


def challenge():
    # 检查题目中的固定顺序和手算分数，不为读者提供选单器。
    with (ROOT/"examples/queue.csv").open(encoding="utf-8", newline="") as f:
        data = list(csv.DictReader(f))
    rows = {r["id"]: int(r["arrival_ms"]) for r in data}
    expect(len(rows) == len(data) == 5 and all(r["actual_ms"] == r["estimate_ms"] for r in data), "实作输入")
    duration = {r["id"]: int(r["actual_ms"]) for r in data}
    for order, wait, hits in [("XLABC",3,2), ("XABCL",6,4), ("XABLC",5,3), ("XALBC",10,2)]:
        now = min(rows.values())
        starts = {}
        for job in order:
            expect(now >= rows[job], "尚未到达")
            starts[job] = now
            now += 7 if order == "XALBC" and job == "A" else duration[job]
        expect(starts["L"]-rows["L"] == wait and
               sum(starts[j]+1-rows[j] <= 4 for j in order) == hits, order)
        expect(now == (1022 if order == "XALBC" else 1016), (order, now))
        if order != "XALBC":
            last = order[-1]
            shifted = starts[last] - 1
            prev = order[-2]
            expect(rows[last] <= shifted < starts[prev] + duration[prev],
                   "末项提前 1 毫秒应仅触发重叠")
    print("队列题三张基准表与一次预测失准复算通过，未检查读者代码")


if __name__ == "__main__":
    counterexamples()
    compare()
    challenge()
