"""运行 python -m reader.check_serving。使用合成数据核对项目 C 与独立实作的数值。"""
import csv
from dataclasses import replace
from pathlib import Path

from examples.serving import Job, Row, RULES, report, simulate, trace, verify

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
    # 时间表可执行也可能偏离 FCFS。核对策略选择属于另一项测试。
    feasible = [Row(1, 0, 6, 6), Row(0, 6, 12, 12)]
    verify(pair, [1, 1], feasible, kv=40)
    expect(simulate(pair, [1, 1], "FCFS") != feasible, "区分验解与派工顺序")
    guard = simulate([Job(0, 48, 32), Job(1, 8, 1)], [32, 1], "Guard")
    expect(guard[1].start-1 == 108, "Guard 阈值不是硬上限")
    print(f"R1　单请求原点与平移 {score[-1]:.4f} / {shifted[-1]:.4f}，含前置空闲 {idle[-1]:.4f}，Guard 等待 108 ms")


def compare():
    for seed in range(32):
        tasks, lengths = trace(24, n=16, seed=seed)
        for rule in RULES:
            for kv in (80, 120, 192, 256):
                plan = simulate(tasks, lengths, rule, kv)
                a = report(tasks, lengths, plan, kv=kv)
                moved = [replace(j, arrival=j.arrival+1000) for j in tasks]
                result = simulate(moved, lengths, rule, kv)
                b = report(moved, lengths, reversed(result), kv=kv)
                c = report(moved, lengths, result, kv=kv, window_start=0)
                expect(a == b and c[:4] == a[:4] and c[4] < a[4], (seed, rule, kv))
    # 直接从教材的基准表提取版本化预期值，检查所有分位数与吞吐。
    book = (ROOT/"projects/C.md").read_text(encoding="utf-8")
    found = set()
    for line in book.splitlines():
        cols = [c.strip() for c in line.strip("|").split("|")]
        if len(cols) != 7 or cols[1] not in RULES or cols[0] not in ("8", "16", "24"):
            continue
        rate, rule = int(cols[0]), cols[1]
        tasks, lengths = trace(rate)
        scores = report(tasks, lengths, simulate(tasks, lengths, rule))
        expect([round(x, 2) for x in scores] == list(map(float, cols[2:])), (rate, rule, scores))
        found.add((rate, rule))
    expect(len(found) == 12, "基准表缺行")
    print("R1　512 组时钟平移、输出乱序与窗口对照，项目 C 基准表 12 行通过")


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
    print("R1　独立实作三张基准表与一次预测失准通过")


if __name__ == "__main__":
    counterexamples()
    compare()
    challenge()
