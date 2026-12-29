"""运行 python -B -O -m reader.check_policy。只用手排的可行时间表测试策略标签。"""
from examples.serving import Job, Row, RULES, audit, report, verify
from reader.check_serving import expect, rejects


def case(jobs, lengths, rows, *, ok=(), bad=(), kv=192):
    # 负例必须先过耗时和资源检查，防止物理不可行掩盖策略错误。
    verify(jobs, lengths, rows, kv=kv)
    baseline = report(jobs, lengths, rows, kv=kv)
    for rule in ok:
        audit(jobs, lengths, rows[::-1], rule, kv=kv)
        labeled = report(jobs, lengths, reversed(rows), rule=rule, kv=kv)
        expect(labeled == baseline, (rule, "审计后计分变化", rows))
    for rule in bad:
        rejects(f"错误派工 {rule} {rows}", audit, jobs, lengths, rows, rule, kv=kv)
        rejects(f"错误标签 {rule} {rows}", report, jobs, lengths, rows, rule=rule, kv=kv)


def order():
    # 预计耗时 10、9 毫秒，实际耗时 10、12 毫秒。只看输出估计或偷看实长都会选错。
    jobs = [Job(0, 24, 1), Job(0, 8, 2)]
    fcfs = [Row(0, 0, 10, 10), Row(1, 10, 16, 22)]
    sjf = [Row(1, 0, 6, 12), Row(0, 12, 22, 22)]
    case(jobs, [1, 3], fcfs, ok=["FCFS"], bad=["SJF", "Guard", "unknown"])
    case(jobs, [1, 3], sjf, ok=["SJF", "Guard"], bad=["FCFS"])
    case(jobs, [1, 1], [Row(1, 0, 6, 6), Row(0, 6, 16, 16)], ok=["SJF", "Guard"])

    # 两项都预计 9 毫秒。提示长度 17 必须向上取整，平局才由原行号决定。
    tied = [Job(0, 8, 2), Job(0, 17, 1)]
    single = ["FCFS", "SJF", "Guard"]
    case(tied, [1, 1], [Row(0, 0, 6, 6), Row(1, 6, 15, 15)], ok=single)
    case(tied, [1, 1], [Row(1, 0, 9, 9), Row(0, 9, 15, 15)], bad=single)

    # 第二次派工时若预计耗时相同，应优先较早到达者。改变估计后优先级翻转。
    early = [Row(0, 0, 6, 6), Row(1, 6, 12, 12), Row(2, 12, 18, 18)]
    late = [Row(0, 0, 6, 6), Row(2, 6, 12, 12), Row(1, 12, 18, 18)]
    jobs = [Job(0, 8, 1), Job(1, 8, 1), Job(2, 8, 1)]
    case(jobs, [1]*3, early, ok=single)
    case(jobs, [1]*3, late, bad=single)
    jobs[1] = Job(1, 8, 3)
    case(jobs, [1]*3, late, ok=["SJF", "Guard"])
    case(jobs, [1]*3, early, bad=["SJF", "Guard"])


def threshold():
    # 109 毫秒刚到的短请求也能参加选择。长请求已等 100 毫秒时保护生效。
    first = Row(0, 0, 16, 109)
    oldest = [first, Row(1, 109, 115, 115), Row(2, 115, 121, 121)]
    shortest = [first, Row(2, 109, 115, 115), Row(1, 115, 121, 121)]
    for waited in (99, 100, 108):
        jobs = [Job(0, 48, 32), Job(109-waited, 8, 24), Job(109, 8, 1)]
        yes, no = (shortest, oldest) if waited == 99 else (oldest, shortest)
        case(jobs, [32, 1, 1], yes, ok=["Guard"])
        case(jobs, [32, 1, 1], no, bad=["Guard"])


def batches():
    pair = [Job(0, 8, 1)] * 2
    separate = [Row(0, 0, 6, 6), Row(1, 6, 12, 12)]
    case(pair, [1, 1], separate, kv=79, ok=["Batch"])
    case(pair, [1, 1], separate, kv=80, bad=["Batch"])
    case(pair, [1, 1], [Row(0, 0, 8, 8), Row(1, 0, 8, 8)], kv=80,
         ok=["Batch"], bad=["FCFS", "SJF", "Guard"])

    # 40 + 80 超过预算，虽能装下 40 + 40，也不得越过中间请求。
    jobs = [Job(0, p, 1) for p in (8, 48, 8)]
    fifo = [Row(0, 0, 6, 6), Row(1, 6, 22, 22), Row(2, 22, 28, 28)]
    skip = [Row(0, 0, 8, 8), Row(2, 0, 8, 8), Row(1, 8, 24, 24)]
    case(jobs, [1]*3, fifo, kv=80, ok=["Batch"])
    case(jobs, [1]*3, skip, kv=80, bad=["Batch"])

    four = [Row(i, 0, 12, 12) for i in range(4)] + [Row(4, 12, 18, 18)]
    three = [Row(i, 0, 10, 10) for i in range(3)] + [Row(i, 10, 18, 18) for i in (3, 4)]
    case([pair[0]]*5, [1]*5, four, kv=200, ok=["Batch"])
    case([pair[0]]*5, [1]*5, three, kv=200, bad=["Batch"])


def idle():
    jobs = [Job(10, 8, 1), Job(20, 8, 1)]
    case(jobs, [1, 1], [Row(0, 10, 16, 16), Row(1, 20, 26, 26)], ok=RULES)
    case(jobs, [1, 1], [Row(0, 11, 17, 17), Row(1, 20, 26, 26)], bad=RULES)
    case(jobs, [1, 1], [Row(0, 10, 16, 16), Row(1, 21, 27, 27)], bad=RULES)
    case(jobs, [1, 1], [Row(0, 20, 28, 28), Row(1, 20, 28, 28)], bad=["Batch"])
    jobs[1] = Job(11, 8, 1)
    case(jobs, [1, 1], [Row(0, 10, 16, 16), Row(1, 16, 22, 22)], ok=RULES)
    case(jobs, [1, 1], [Row(0, 10, 16, 16), Row(1, 17, 23, 23)], bad=RULES)


if __name__ == "__main__":
    order()
    threshold()
    batches()
    idle()
    print("策略审计通过　标签互换、估计与平局、Guard 边界、连续组批及空转")
