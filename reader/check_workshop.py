"""从仓库根目录运行 python -B -O -m reader.check_workshop。手排基线，每次只改一处。"""
import re
from unittest.mock import patch

from examples import replay, schedule, workshop
from reader.check import ROOT, require


def reject(error, reason, fn, *args):
    try:
        fn(*args)
    except error as exc:
        if reason not in str(exc):
            raise AssertionError(f"{fn.__name__} 应定位到 {reason}，实际为 {exc}") from exc
        return
    raise AssertionError(f"{fn.__name__} 未拒绝 {reason}")


def fault_injection():
    tasks = workshop.read_tasks(True)
    # B2 结束于 5。停机在 6 结束，D2 与 A2 的机台和治具在 7 交接。
    base = dict(A2=7, B2=2, C2=2, D1=4, D2=6)

    def audit(starts, reasons=None, *, order=tuple(base), source=tasks):
        rows = [(op, starts[op], starts[op]+source[op]["duration"]) for op in order]
        table = [dict(job=op[:-1], operation=op[-1], machine=source[op]["machine"],
                      start=str(a), end=str(b)) for op, a, b in rows]
        if reasons:
            reject(AssertionError, reasons[0], schedule.check, rows, source, True)
            reject(ValueError, reasons[1], replay.verify, table, True, True)
        elif schedule.check(rows, source, True) != 19 or replay.verify(table, True, True) != 19:
            raise AssertionError("合法表成本应为 A 的 9 加上 D 的 10")

    audit(base)
    audit(dict(base, D1=5), order=tuple(reversed(base)))  # D1 完工即可开始 D2
    audit(base, ("遗漏", "缺失"), order=[op for op in base if op != "D1"])
    audit(base, ("重复", "重复"), order=[*base, "B2"])
    audit(dict(base, B2=1), ("开工", "开工过早"))
    audit(dict(base, D1=6), ("前序", "前序"))
    audit(dict(base, D1=3), ("M1", "M1 冲突"))  # C2 与 D1 都不用治具
    audit(dict(base, B2=4), ("fixture", "治具"))  # B2 与 D2 用不同机台
    audit(dict(base, D2=5), ("停机", "停机"))  # B2 和 D1 都已完工
    # 现场原表中 D 的释放时刻刚好等于重排起点。换一份原表，排除只检查起点的实现。
    original = workshop.source_rows()
    for release in (4, 5):
        records = [dict(r, release=release) if r["job"] == "D" else r for r in original]
        source = {r["job"]+r["operation"]: r for r in records if r["job"] == "D"}
        with patch.object(replay, "source_rows", return_value=records):
            audit(base, None if release == 4 else ("开工", "开工过早"), source={**tasks, **source})
    print("双验解器通过　半开边界、行序、遗漏前序行、重复、释放、前序次序、机台、治具、停机")


def incomplete_jobs():
    tasks = workshop.read_tasks(True)
    done = {row["job"]+"1": row for row in workshop.source_rows() if row["operation"] == "1"}
    for op in workshop.COMPLETED:
        repeat = {**tasks, op: done[op]}
        for fn, args in [(workshop.edd, (repeat, False)), (schedule.optimize, (repeat, False)),
                         (schedule.check, ([], repeat, False))]:
            reject(ValueError, "已完工", fn, *args)
    pair = {"J901"+k: dict(tasks["D"+k], job="J901") for k in "12"}
    workshop.validate(pair)
    for plan in (workshop.edd(pair, False), schedule.solve(pair, False)):
        if schedule.check([(op, *times) for op, times in plan.items()], pair, False) != 0:
            raise AssertionError("完整新单在交期 5 前可完工")
    for present, missing in [("J9012", "J9011"), ("J9011", "J9012")]:
        single = {present: pair[present]}
        rows = [(present, 2, 3)]
        for fn, args in [(workshop.validate, (single,)), (workshop.edd, (single, False)),
                         (schedule.optimize, (single, False)), (schedule.check, (rows, single, False))]:
            reject(ValueError, missing, fn, *args)
    print("工艺完整性通过　新单的前序和后序均须有据可查")


def short_route():
    fast = (ROOT/"reader/fast.html").read_text(encoding="utf-8")
    challenge = (ROOT/"reader/challenge.html").read_text(encoding="utf-8")
    lessons = [int(x) for x in re.findall(r"<li><b>(\d+) 分钟</b>", fast)]
    hands_on = [int(x) for x in re.findall(r"<small>(\d+) 分钟</small>", challenge)]
    require(lessons == [20, 25, 15, 20, 25, 25, 20, 25, 10, 15, 10, 10] and
            sum(lessons[:8]) == 175 and sum(lessons[8:]) == 45 and sum(hands_on) == 240
            and 20 + sum(lessons) + sum(hands_on) == 480, "快速路线学时有误")
    tasks = workshop.read_tasks(False)
    source = [[name, t["machine"], str(t["duration"]), "需" if t["fixture"] else "否",
               str(t["due"]), str(t["weight"])] for name, t in tasks.items()]
    table = fast.split('<table id="shift">')[1].split("</table>")[0]
    require([re.findall(r"<td>(.*?)</td>", row) for row in re.findall(r"<tr>(<td>.*?)</tr>", table)]
            == source, "面试工单与项目 A 不符")
    good = [("A2", 2, 4), ("B2", 4, 7), ("C2", 2, 4)]
    optimum = min(workshop.cost(p, tasks) for p in workshop.candidates(tasks, False))
    require(schedule.check(good, tasks, False) == optimum == 2
            and workshop.cost(workshop.edd(tasks, False), tasks) == 3, "面试答案或基线有误")
    for rows, why in [(good[:-1], "遗漏"), ([good[0], ("B2", 3, 6), good[2]], "fixture")]:
        try:
            schedule.check(rows, tasks, False)
        except AssertionError as exc:
            require(why in str(exc), f"面试故障定位错误 {exc}")
        else:
            require(False, "面试坏表未被拒绝")
    print("快速路线通过　20 + 175 + 240 + 45 = 480 分钟，面试最优值 2，基线 3，拒绝漏单与治具冲突")


if __name__ == "__main__":
    short_route()
    fault_injection()
    incomplete_jobs()
