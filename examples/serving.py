"""项目 C：同一批合成请求，三种单请求规则和一种动态组批。时间单位为毫秒。"""
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction
from math import ceil, isfinite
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
    if type(n) is not int or n < 1 or not isfinite(rate) or rate <= 0:
        raise ValueError("请求数须为正整数，到达率须为正有限数")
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
            return 4 + (j.prompt + 3)//4 + 3 * (j.estimate - 1)
        return [min(ready, key=estimate)]
    # Batch 只在批次开始时接纳队首连续请求，不等待凑批，也不越过队首。
    group = []
    for i in ready[:4]:
        kv -= jobs[i].prompt + LIMIT
        if kv < 0:
            break
        group.append(i)
    return group


def validate_inputs(jobs, lengths, kv):
    if type(kv) is not int or kv <= 0:
        raise ValueError("缓存容量应为正整数")
    if not jobs or len(jobs) != len(lengths):
        raise ValueError("请求与实际长度必须一一对应且非空")
    for j, n in zip(jobs, lengths):
        if any(type(x) is not int for x in (j.arrival, j.prompt, j.estimate, n)):
            raise ValueError("时钟和词元计数须为整数")
        if (j.arrival < 0 or j.prompt < 1 or j.prompt + LIMIT > kv or
                not 1 <= n <= LIMIT or not 1 <= j.estimate <= LIMIT):
            raise ValueError("请求超出时间、长度或单请求容量限制")
    if any(a.arrival > b.arrival for a, b in zip(jobs, jobs[1:])):
        raise ValueError("须按到达时间排序")


def simulate(jobs, lengths, rule, kv=192):
    validate_inputs(jobs, lengths, kv)
    if rule not in RULES:
        raise ValueError("未知调度策略")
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
        now += 4 + (sum(jobs[k].prompt for k in batch) + 3)//4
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
    """按十进制概率取升序第 ceil(q*m) 项，避免 0.07 * 100 略大于 7。"""
    if not 0 < q <= 1:
        raise ValueError("分位水平须满足 0 < q ≤ 1")
    values = sorted(xs)
    return values[ceil(len(values) * Fraction(str(q))) - 1] if values else None


def verify(jobs, lengths, rows, kv=192):
    """只核对单服务器的批次可行性和耗时模型，不调用派工器，也不证明策略选择正确。"""
    _verified_batches(jobs, lengths, rows, kv)


def _verified_batches(jobs, lengths, rows, kv):
    validate_inputs(jobs, lengths, kv)
    batches = {}
    seen = set()
    for r in rows:
        if any(type(v) is not int for v in (r.idx, r.start, r.first, r.end)):
            raise ValueError("行号与事件时刻须为整数")
        if not 0 <= r.idx < len(jobs) or r.idx in seen:
            raise ValueError("请求编号越界或重复")
        seen.add(r.idx)
        if not jobs[r.idx].arrival <= r.start < r.first <= r.end:
            raise ValueError("时间顺序错误")
        batches.setdefault(r.start, []).append(r)
    if len(seen) != len(jobs):
        raise ValueError("缺单或重复计分")
    free = 0
    ordered = sorted(batches.items())
    for start, group in ordered:
        if start < free:
            raise ValueError("前一批尚未结束")
        total = sum(jobs[r.idx].prompt for r in group)
        if len(group) > 4 or total + len(group)*LIMIT > kv:
            raise ValueError("批大小或 KV 预算超限")
        first = start + 4 + (total + 3)//4
        # 每个同批请求 j 对第 i 个请求的解码耗时恰好贡献 min(d_i, d_j) 毫秒。
        steps = [lengths[r.idx]-1 for r in group]
        for r, d in zip(group, steps):
            end = first + 2*d + sum(min(d, other) for other in steps)
            if (r.first, r.end) != (first, end):
                raise ValueError("首词或完成时刻与批次耗时不符")
        free = max(r.end for r in group)
    return ordered


def _audit_choice(rule, ready, now, served, kv):
    """只用此刻可见的 Job 与本批编号寻找反例。看不到实际长度或完成时间。"""
    fifo = sorted(ready, key=lambda i: (ready[i].arrival, i))
    head = fifo[0]
    if rule == "Batch":
        # 验解已查批大小和容量。这里查是否跳号，是否还能加入紧邻的下一条。
        k = len(served)
        if served != set(fifo[:k]):
            skipped = next(i for i in fifo[:k] if i not in served)
            raise ValueError(f"Batch 在 {now} ms 跳过请求 {skipped}，实际批成员为 {sorted(served)}")
        if k < min(4, len(fifo)) and sum(ready[i].prompt + LIMIT for i in fifo[:k+1]) <= kv:
            raise ValueError(f"Batch 在 {now} ms 少装了可容纳的请求 {fifo[k]}")
        return
    if len(served) != 1:
        raise ValueError(f"{rule} 在 {now} ms 应只派一个请求")
    chosen, = served
    if rule == "FCFS" or (rule == "Guard" and now >= ready[head].arrival + 100):
        if chosen != head:
            raise ValueError(f"{rule} 在 {now} ms 应选队首 {head}，实际选了 {chosen}")
        return

    def priority(i):
        job = ready[i]
        # 去掉与候选无关的常数 4-3，用整数上取整独立比较优先级。
        return (-(-job.prompt // 4) + 3*job.estimate, job.arrival, i)

    for other in fifo:
        if priority(other) < priority(chosen):
            raise ValueError(f"{rule} 在 {now} ms 错选 {chosen}，请求 {other} 更优先")


def audit(jobs, lengths, rows, rule, kv=192):
    """先验解，再按日志重建每次决策。日志行可乱序，同批只核对成员集合。"""
    if rule not in RULES:
        raise ValueError("未知调度策略")
    batches = _verified_batches(jobs, lengths, rows, kv)
    ready = {}
    free = arrived = 0
    for start, group in batches:
        # 先确定最早应派工的时刻，不能用故意拖晚的开工时间扩大候选集。
        now = free if ready else max(free, jobs[arrived].arrival)
        if start != now:
            raise ValueError(f"{rule} 无故空闲，应在 {now} ms 派工，实际为 {start} ms")
        while arrived < len(jobs) and jobs[arrived].arrival <= now:
            ready[arrived] = jobs[arrived]
            arrived += 1
        served = {row.idx for row in group}
        _audit_choice(rule, ready, now, served, kv)
        for i in served:
            del ready[i]
        free = max(row.end for row in group)


def report(jobs, lengths, rows, *, rule=None, window_start=None, kv=192):
    """无标签时给可行表计分。声称使用某策略时须传 rule，同时审计派工。"""
    rows = tuple(rows)
    if rule is None:
        verify(jobs, lengths, rows, kv)
    else:
        audit(jobs, lengths, rows, rule, kv)
    if window_start is None:
        window_start = jobs[0].arrival
    if type(window_start) is not int or not 0 <= window_start <= jobs[0].arrival:
        raise ValueError("观测起点应为不晚于首个到达的非负整数毫秒")
    ttft, tpot, events = [], [], Counter()
    for r in rows:
        t = jobs[r.idx].arrival
        events[t] += 1
        events[r.end] -= 1
        ttft.append(r.first - t)
        n = lengths[r.idx]
        if n > 1:
            tpot.append((r.end - r.first) / (n - 1))
    area = count = 0
    last = window_start
    for t, delta in sorted(events.items()):
        area += (t - last) * count
        count += delta
        last = t
    if count != 0 or area != sum(r.end - jobs[r.idx].arrival for r in rows):
        raise ValueError("系统人数与停留时间不守恒")
    elapsed_ms = last - window_start
    return (quantile(ttft, .95), quantile(ttft, .99),
            quantile(tpot, .95), quantile(tpot, .99), len(rows) * 1000 / elapsed_ms)


def check():
    jobs = [Job(0, 8, 3), Job(0, 8, 1), Job(1, 8, 1)]
    lengths = [3, 1, 1]
    rows = simulate(jobs, lengths, "Batch")
    assert rows == [Row(1, 0, 8, 8), Row(0, 0, 8, 14), Row(2, 14, 20, 20)]
    assert report(jobs, lengths, rows, rule="Batch") == (19, 19, 3, 3, 150)
    assert simulate(jobs, [3, 2, 1], "Batch")[:2] == [Row(1, 0, 8, 12), Row(0, 0, 8, 15)]
    assert simulate(jobs, lengths, "Batch", kv=40) == simulate(jobs, lengths, "FCFS")
    assert simulate(jobs, [1, 3, 1], "SJF")[0].idx == 1
    assert choose("Guard", [0, 1], 100, jobs, 192) == [0]
    assert report(jobs, [1] * 3, simulate(jobs, [1] * 3, "FCFS"))[2:4] == (None, None)

    # 先到的长请求占用 109 毫秒。即使启用保护，下一条请求也要等 108 毫秒。
    guard = [Job(0, 48, 32), Job(1, 8, 1)]
    assert simulate(guard, [32, 1], "Guard")[1].start - guard[1].arrival == 108
    single = [Job(1000, 8, 1)]
    one = [Row(0, 1000, 1006, 1006)]
    base = report([Job(0, 8, 1)], [1], [Row(0, 0, 6, 6)])
    assert report(single, [1], one) == base == (6, 6, None, None, 1000/6)
    assert report(single, [1], one, window_start=0)[-1] == 1000/1006
    assert report(jobs, lengths, rows[::-1], kv=80)[-1] == 150

    def reject(*args, **kwargs):
        try:
            report(*args, **kwargs)
        except ValueError:
            return
        raise AssertionError("未拒绝非法记录")

    reject(jobs, lengths, rows[:-1])
    reject(jobs, lengths, rows + rows[:1])
    reject(jobs, lengths, rows, kv=79)
    reject(jobs, lengths, [*rows[:2], Row(2, 13, 19, 19)])
    reject(single, [1], one, kv=39)
    reject(single, [1], one, window_start=1001)
    reject(single, [1], one, window_start=-1)
    reject([Job(0, 8, 1)]*5, [1]*5, [Row(i, 0, 14, 14) for i in range(5)], kv=200)
    reject(single, [1], [Row(0, 1000, 1006, 1007)])
    reject(single, [2], one)
    reject(single, [1], [Row(0, 999, 1005, 1005)])


if __name__ == "__main__":
    check()
    print("每秒到达 策略 TTFT-P95 TTFT-P99 TPOT-P95 TPOT-P99 请求/秒")
    for rate in (8, 16, 24):
        jobs, lengths = trace(rate)
        for rule in RULES:
            rows = simulate(jobs, lengths, rule)
            a, b, c, d, throughput = report(jobs, lengths, rows, rule=rule)
            print(rate, rule, a, b, f"{c:.2f}", f"{d:.2f}", f"{throughput:.2f}")
    print("通过 3 组负载、4 种策略及队列守恒检查，12 份日志均已审计派工")
