"""第 21、22 章与项目 A–C。与排程器分开枚举，与逐词仿真分开计算。"""
from collections import Counter
from fractions import Fraction as Q
from itertools import accumulate, permutations
from math import ceil

from examples import benchmark, replay as factory, serving, workshop


def overlap(s, e, a, b):
    return max(0, min(e, b) - max(s, a))


def orders(tasks, outage):
    """给每个资源维护最早空闲时刻。固定顺序后尽早加工不会增加拖期。"""
    for order in permutations(tasks):
        free = {"M2": 6 if outage else 2}
        end = {}
        value = 0
        for key in order:
            task = tasks[key]
            last = task["operation"] == "2"
            pred = task["job"] + "1"
            if last and pred in tasks and pred not in end:
                break
            resources = [task["machine"]] + (["fixture"] if task["fixture"] else [])
            start = max(2, task["release"], end.get(pred, 2), *(free.get(r, 2) for r in resources))
            end[key] = start + task["duration"]
            free.update(dict.fromkeys(resources, end[key]))
            if last:
                value += task["weight"] * max(0, end[key] - task["due"])
        else:
            yield value, end


def verify(check):
    normal, rush = (workshop.read_tasks(flag) for flag in (False, True))
    tables = [list(orders(tasks, down)) for tasks in (normal, rush) for down in (False, True)]
    opt = [min(cost for cost, _ in table) for table in tables]
    base = [workshop.cost(workshop.edd(t, down), t)
            for t in (normal, rush) for down in (False, True)]

    def records(tasks, plan):
        return [dict(job=tasks[op]["job"], operation=tasks[op]["operation"],
                     machine=tasks[op]["machine"], start=start, end=end)
                for op, (start, end) in plan.items()]

    def rejected(rows, outage=False, inserted=False):
        try:
            factory.verify(rows, outage, inserted)
        except ValueError:
            return True
        return False

    events = [[(2, 5)], []]
    histories = [tuple(m for m in msgs if m[1] <= 3) for msgs in events]
    check("21.1.1", 1, histories[0] == () and 2 <= 3 < 5)
    check("21.1.1", 2, histories[0] == histories[1] and
          [any(t <= 3 for t, _ in msgs) for msgs in events] == [True, False])
    check("21.1.2", 1, overlap(2, 7, 4, 10) == 3 and not overlap(2, 7, 7, 8))
    check("21.1.2", 2, 10 - 6 - 2 - 1 == 1)
    check("21.2.1", 1, min(t for t in (2, 9, 5, 4) if t > 2) == 4)
    check("21.2.1", 2, normal["A2"]["machine"] == "M2" and normal["B2"]["machine"] == "M3"
          and min(end["B2"] for _, end in tables[1]) == 5 and min(end["A2"] for _, end in tables[1]) == 8)
    check("21.2.2", 1, [s for s in range(2, 10) if not overlap(s, s+3, 5, 9)] == [2, 9])
    check("21.2.2", 2, overlap(2, 6, 5, 9) == 1)
    check("21.3.1", 1, max(4, 6, 8) == 8)
    check("21.3.1", 2, max(4, 7) + 2 == 9)
    offers = [(0, base[2]), (400, opt[2])]
    check("21.3.2", 1, min(v for t, v in offers if t <= 300) == 11 and opt[2] == 3)
    original = records(normal, workshop.edd(normal, False))
    inserted = records(rush, workshop.edd(rush, False))
    check("21.3.2", 2, rush.keys() - normal.keys() == {"D1", "D2"}
          and rejected(original, True, True) and rejected(inserted, True, True))

    times = dict(A=3, B=7)
    finishes = [dict(zip(seq, accumulate(times[j] for j in seq))) for seq in ("AB", "BA")]
    check("22.1.1", 1, finishes[0]["B"] - finishes[0]["A"] == finishes[1]["B"] == 7)
    check("22.1.1", 2, [f["A"] for f in finishes] == [3, 10])
    check("22.1.2", 1, 280 + 35 == 315 > 300)
    backup = records(normal, workshop.edd(normal, True))
    check("22.1.2", 2, rejected(backup[:-1], True) and factory.verify(backup, True, False) == base[1] == 6)
    savings = [b - o for b, o in zip(base, opt)]
    check("22.2.1", 1, (base[2], opt[2], savings[2]) == (11, 3, 8))
    check("22.2.1", 2, savings == [1, 0, 8, 0] and sum(savings)/4 == 2.25
          and Q(savings[2], sum(savings)) == Q(8, 9))
    comparable = [6 - c for c in [6, 9, None] if c is not None]
    check("22.2.2", 1, comparable == [0, -3])
    check("22.2.2", 2, 10 - 2 == 8 and 16 / 8 == 2)
    check("22.3.1", 1, base[2] - min(v for t, v in offers if t <= 300) == 0)
    sample = {"D1": 3, "C2": 5, "D2": 4, "A2": 6, "B2": 9}
    sample_rows = records(rush, {k: (end-rush[k]["duration"], end) for k, end in sample.items()})
    check("22.3.1", 2, (4, sample) in tables[2] and factory.verify(sample_rows, False, True) == 4
          and base[2] - 4 == 7 < base[2] - opt[2] == 8)
    check("22.3.2", 1, Q(60, 100)*savings[0] + Q(10, 100)*savings[2] == Q(14, 10))
    check("22.3.2", 2, Q(6, 100) == Q(3, 50) and Q(50, 4*50) == Q(1, 4))

    def penalty(job, end):
        row = rush[job + "2"]
        return row["weight"] * max(0, end - row["due"])

    check("A.1", 1, (len(normal), len(rush)) == (6-3, 6-3+2))
    check("A.1", 2, sum(normal[k]["fixture"] for k, s in [("A2", 2), ("B2", 3)]
                        if s <= 3 < s + normal[k]["duration"]) == 2)
    check("A.2.1", 1, penalty("A", 8) + penalty("D", 6) == base[2] == 11)
    check("A.2.1", 2, [min((2, normal["A2"]["due"], "A"), (b, normal["B2"]["due"], "B"))[2]
                        for b in (2, 4)] == ["B", "A"])
    check("A.2.1", 3, penalty("D", 7) == 10 and penalty("D", 6) + penalty("D", 7) == 15)
    counts = Counter(("A2", "A2", "C2"))
    check("A.2.2", 1, sum(counts.values()) == len(normal) and (counts["A2"], counts["B2"]) == (2, 0))
    check("A.2.2", 2, not overlap(6, 8, 2, 6) and penalty("A", 8) == 6)
    check("A.3", 1, overlap(2, 4, 3, 6) == overlap(5, 7, 2, 6) == 1)
    check("A.3", 2, rejected(original, False, True) and factory.verify(inserted, False, True) == base[2] == 11)
    last = 2 + sum(r["duration"] for r in rush.values() if r["fixture"])
    check("A.4", 1, last == 8 and [penalty(j, last) for j in "ADB"] == [6, 15, 3] and opt[2] == 3)
    cases = [min((v, e["A2"], e["D2"]) for v, e in tables[3] if (e["A2"] < e["D2"]) == first)
             for first in (True, False)]
    check("A.4", 2, cases == [(26, 8, 9), (19, 9, 7)])
    doubled = {k: dict(t, weight=2*t["weight"]) for k, t in rush.items()}
    check("A.5.1", 1, min(v for v, _ in orders(doubled, False)) == 2*opt[2] == 6)
    reverse = list(reversed(original))
    extra_a = next(row for row in reverse if row["job"] == "A")
    check("A.5.1", 2, factory.verify(reverse, False, False) == base[0] and rejected(reverse + [extra_a]))
    inputs = [benchmark.generate(4, seed) for seed in (41, 42, 43)]
    edd = [workshop.cost(workshop.edd(t, True), t) for t in inputs]
    swap = [workshop.cost(benchmark.swap_search(t, True), t) for t in inputs]
    check("A.5.2", 1, edd == [19, 38, 49] and swap == [19, 38, 46]
          and (sum(edd), sum(swap)) == (106, 103) and (sum(edd)-sum(swap))/3 == 1)
    paths = [(3, 2, 1), (2, 3, 1), (2, 1, 3), (1, 2, 3)]
    check("A.5.2", 2, [sum(accumulate(p)) for p in paths] == [14, 13, 11, 10])
    check("A.5.3", 1, int(float(2**53 + 3)) == 2**53 + 4 == 9007199254740996)
    costs = {v for v, _ in orders(inputs[0], True)}
    check("A.5.3", 2, min(costs) == 12 and 14 in costs and 14-min(costs) == 2 and round(100*(14-2)/14, 1) == 85.7)
    check("A.5.3", 3, 19 - 16 == 3 and base[3] == opt[3] == 19)
    check("A.6", 1, 210 + 60 == 270 and 300 - 270 == 30)
    valid = [v for v in [8, None, 10] if v is not None]
    check("A.6", 2, Q(len(valid), 3) == Q(2, 3) and sum(valid)/len(valid) == 9)

    def value(weight, volume, p=Q(1, 2)):
        return 100*p if min(weight, volume) >= 2 else 0

    full, one, both = value(2, 2), value(1, 2), value(1, 1)
    check("B.1.1", 1, full - both == 50)
    check("B.1.1", 2, (full-one, one-both) == (50, 0) and 2*full-one-value(2, 1) == 100)
    check("B.1.2", 1, 60-full == 10 and value(2, 2, Q(4, 5)) == 80 > 60)
    low, high = Q(60, 200), Q(60, 100)
    check("B.1.2", 2, (low, high) == (Q(3, 10), Q(6, 10))
          and 2*value(2, 2, low) == 60 == value(2, 2, high) and 60-value(2, 2, low) == 30)
    queue(check)


def trace_metrics(jobs, lengths, rule, budget):
    """直接计算批内每个请求经历的解码轮数及各邻居与它同时活跃的轮数。"""
    todo = list(range(len(jobs)))
    now = 0
    ttft, tpot = [], []
    while todo:
        now = max(now, jobs[todo[0]].arrival)
        ready = [i for i in todo if jobs[i].arrival <= now]
        group = ready[:1]
        if rule == "SJF":
            group = [min(ready, key=lambda i: (ceil(jobs[i].prompt/4) + 3*jobs[i].estimate,
                                                jobs[i].arrival, i))]
        if rule == "Batch":
            loads = accumulate(jobs[i].prompt + 32 for i in ready[:4])
            group = ready[:sum(n <= budget for n in loads)]
            if not group:
                raise ValueError("队首超出容量")
        first = now + 4 + ceil(sum(jobs[i].prompt for i in group)/4)
        for i in group:
            d = lengths[i] - 1
            extra = 2*d + sum(min(d, lengths[j]-1) for j in group)
            ttft.append(first - jobs[i].arrival)
            if d:
                tpot.append(extra/d)
            now = max(now, first + extra)
            todo.remove(i)
    return tuple(sorted(data)[(p*len(data)-1)//100] for data in (ttft, tpot) for p in (95, 99))


def queue(check):
    arrivals = dict(X=0, L=1, A=2, B=3, C=4)
    lengths = dict(X=2, L=5, A=1, B=1, C=1)

    def replay(guard, actual_a=1):
        starts, ends = {}, {}
        now = 0
        while len(starts) < len(arrivals):
            ready = [j for j in arrivals if arrivals[j] <= now and j not in starts]
            if guard and now-arrivals[ready[0]] >= 3:
                job = ready[0]
            else:
                job = min(ready, key=lengths.get)
            starts[job] = now
            now += actual_a if job == "A" else lengths[job]
            ends[job] = now
        return starts, ends

    sjf = replay(False)[0]["L"]
    check("C.1", 1, sjf == 5 and sjf-arrivals["L"] == 4 and sjf+1-arrivals["L"] == 5)
    check("C.1", 2, replay(True, 6)[0]["L"] - arrivals["L"] == 7)
    start, end = replay(True)
    area = sum(arrivals[j] <= t < end[j] for j in end for t in range(10))
    wait = sum(start[j]-arrivals[j] for j in start)
    check("C.2.1", 1, max(end.values()) == 10 and area == 18 == wait + sum(lengths.values()) and area/10 == 1.8)
    check("C.2.1", 2, 16*Q(1, 4) == 4)
    check("C.2.1", 3, wait == 8 and wait/len(end) == 1.6 and wait/10 == .8)
    check("C.2.2", 1, 16/20 == .8 < 1 == 20/20)
    check("C.2.2", 2, [1/(20-rate) for rate in (16, 19)] == [.25, 1])
    check("C.2.2", 3, Q(1, 4) - Q(1, 20) == Q(1, 5))

    job = serving.Job
    pair = [job(0, 8, n) for n in (3, 2)]
    rows = sorted(serving.simulate(pair, [3, 2], "Batch"), key=lambda r: r.idx)
    check("C.3", 1, all(r.first == 4 + ceil(16/4) == 8 for r in rows))
    check("C.3", 2, rows[0].end == 15 and (rows[0].end-rows[0].first)/2 == 3.5)
    loads = [48, 64, 40]
    trio = [job(0, n-32, 1) for n in loads]
    batch = serving.simulate(trio, [1, 1, 1], "Batch", 100)
    check("C.3", 3, 48+40 <= 100 < 48+64 and [r.idx for r in batch if r.start == 0] == [0])
    test = [job(0, 24, 1), job(0, 8, 2)]
    predicted = [4 + ceil(j.prompt/4) + 3*(j.estimate-1) for j in test]
    actual = serving.simulate(test, [1, 3], "SJF")
    check("C.4", 1, predicted == [10, 9] and [(r.idx, r.end-r.start) for r in actual] == [(1, 12), (0, 10)])
    rates = []
    for t in (0, 1000):
        one = [job(t, 8, 1)]
        log = serving.simulate(one, [1], "FCFS")
        rates.append(serving.report(one, [1], log, rule="FCFS")[-1])
    check("C.4", 2, rates == [1000/6]*2 and round(rates[0], 2) == 166.67)
    jobs, sizes = serving.trace(16, n=400, seed=2026)

    def validate(rule, kv, expected):
        rows = serving.simulate(jobs, sizes, rule, kv)
        stats = serving.report(jobs, sizes, rows, rule=rule, kv=kv)
        return stats[:4] == trace_metrics(jobs, sizes, rule, kv) == expected

    check("C.4", 3, validate("FCFS", 192, (650, 782, 3, 3)) and validate("SJF", 192, (339, 1732, 3, 3)))
    check("C.5", 1, sum(j.prompt + 32 for j in pair) == 80 and rows[1].end-rows[1].first == 4
          and rows[0].end - rows[1].end == 3)
    check("C.5", 2, validate("Batch", 120, (323, 421, 4, 4)) and validate("Batch", 192, (149, 239, 5, 5))
          and 239 < 421 <= 500 and 4 < 5)
