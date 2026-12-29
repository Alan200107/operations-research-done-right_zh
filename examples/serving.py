"""项目 C：同一批合成请求，三种单请求规则和一种动态组批。时间单位为毫秒。"""
from collections import Counter
from dataclasses import dataclass
from math import ceil
from random import Random

RULES = ("FCFS", "SJF", "Guard", "Batch")
LIMIT = 32  # 对外公布的生成长度上限，也是每个请求的输出预留量


@dataclass(frozen=True)
class Job:
    arrival: int
    prompt: int
    estimate: int


@dataclass(frozen=True)
class Row:
    idx: int
    start: int
    first: int
    end: int


def trace(rate, n=400, seed=2026):
    """同种子复用间隔样本和请求属性，只缩放到达时钟。"""
    rng = Random(seed)
    jobs, lengths = [], []
    t = 0.0
    for i in range(n):
        if i:
            t += rng.expovariate(rate) * 1000
        prompt = rng.choice((8, 24, 48))
        estimate = rng.choice((4, 12, 24))
        jobs.append(Job(round(t), prompt, estimate))
        lengths.append(max(1, min(LIMIT, estimate + rng.choice((-3, 0, 8)))))
    return jobs, lengths


def choose(rule, ready, now, jobs, kv):
    """ready 已按到达时刻、行号排序。这个函数看不到实际输出长度。"""
    if rule == "FCFS" or (rule == "Guard" and now - jobs[ready[0]].arrival >= 100):
        return ready[:1]
    if rule in ("SJF", "Guard"):
        def estimate(i):
            j = jobs[i]
            return 4 + ceil(j.prompt / 4) + 3 * (j.estimate - 1)
        return [min(ready, key=estimate)]
    # Batch 只在批次开始时接纳队首连续请求，不等待凑批，也不越过队首。
    group = []
    for i in ready[:4]:
        kv -= jobs[i].prompt + LIMIT
        if kv < 0:
            break
        group.append(i)
    return group


def simulate(jobs, lengths, rule, kv=192):
    if type(kv) is not int or kv <= 0:
        raise ValueError("缓存容量应为正整数")
    if rule not in RULES or not jobs or len(jobs) != len(lengths):
        raise ValueError("策略或请求条数有误")
    if any(a.arrival > b.arrival for a, b in zip(jobs, jobs[1:])):
        raise ValueError("须按到达时间排序")
    for j, n in zip(jobs, lengths):
        if any(type(x) is not int for x in (j.arrival, j.prompt, j.estimate, n)):
            raise ValueError("时钟和词元计数须为整数")
        if (j.arrival < 0 or j.prompt < 1 or j.prompt + LIMIT > kv or
                not 1 <= n <= LIMIT or not 1 <= j.estimate <= LIMIT):
            raise ValueError("请求超出时间、长度或单请求容量限制")
    now = i = 0
    rows, ready = [], []
    while i < len(jobs) or ready:
        if not ready:
            now = max(now, jobs[i].arrival)
        while i < len(jobs) and jobs[i].arrival <= now:
            ready.append(i)
            i += 1
        batch = choose(rule, ready, now, {k: jobs[k] for k in ready}, kv)
        start = now
        # 预填充结束时，每个请求获得首词。随后每轮为尚未完成者各生成一词。
        now += 4 + ceil(sum(jobs[k].prompt for k in batch) / 4)
        first = now
        active = batch.copy()
        generated = 1
        while active:
            for k in active:
                if lengths[k] == generated:
                    rows.append(Row(k, start, first, now))
                    ready.remove(k)
            active = [k for k in active if lengths[k] > generated]
            if active:
                now += 2 + len(active)
                generated += 1
    return rows


def quantile(xs, q):
    return sorted(xs)[ceil(len(xs) * q) - 1] if xs else None


def report(jobs, lengths, rows):
    """按请求计分。独立从进出事件积分，核对系统内累计停留时间。"""
    if sorted(r.idx for r in rows) != list(range(len(jobs))):
        raise ValueError("缺单或重复计分")
    ttft, tpot, events = [], [], Counter()
    for r in rows:
        t = jobs[r.idx].arrival
        if not t <= r.start < r.first <= r.end:
            raise ValueError("时间顺序错误")
        events[t] += 1
        events[r.end] -= 1
        ttft.append(r.first - t)
        n = lengths[r.idx]
        if n > 1:
            tpot.append((r.end - r.first) / (n - 1))
    area = count = last = 0
    for t, delta in sorted(events.items()):
        area += (t - last) * count
        count += delta
        last = t
    if count != 0 or area != sum(r.end - jobs[r.idx].arrival for r in rows):
        raise ValueError("系统人数与停留时间不守恒")
    return (quantile(ttft, .95), quantile(ttft, .99),
            quantile(tpot, .95), quantile(tpot, .99), len(rows) * 1000 / last)


def check():
    jobs = [Job(0, 8, 3), Job(0, 8, 1), Job(1, 8, 1)]
    lengths = [3, 1, 1]
    rows = simulate(jobs, lengths, "Batch")
    assert rows == [Row(1, 0, 8, 8), Row(0, 0, 8, 14), Row(2, 14, 20, 20)]
    assert report(jobs, lengths, rows) == (19, 19, 3, 3, 150)
    assert simulate(jobs, [3, 2, 1], "Batch")[:2] == [Row(1, 0, 8, 12), Row(0, 0, 8, 15)]
    assert simulate(jobs, lengths, "Batch", kv=40) == simulate(jobs, lengths, "FCFS")
    assert simulate(jobs, [1, 3, 1], "SJF")[0].idx == 1
    assert choose("Guard", [0, 1], 100, jobs, 192) == [0]
    assert report(jobs, [1] * 3, simulate(jobs, [1] * 3, "FCFS"))[2:4] == (None, None)


if __name__ == "__main__":
    check()
    print("每秒到达 策略 TTFT-P95 TTFT-P99 TPOT-P95 TPOT-P99 请求/秒")
    for rate in (8, 16, 24):
        jobs, lengths = trace(rate)
        for rule in RULES:
            rows = simulate(jobs, lengths, rule)
            a, b, c, d, throughput = report(jobs, lengths, rows)
            print(rate, rule, a, b, f"{c:.2f}", f"{d:.2f}", f"{throughput:.2f}")
    print("通过 3 组负载、4 种策略及队列守恒检查")
