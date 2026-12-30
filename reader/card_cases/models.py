"""第 14–20 章按原题数据独立复算。"""

from fractions import Fraction as Q
from itertools import accumulate, combinations, permutations, product


def verify(check):
    # 14 固定开关后，按单价递增装满产线。松弛按等效单价再算一次。
    cap, c, f = (8, 7, 6), (1, 2, 3), (18, 14, 13)

    def dot(x, y):
        return sum(a * b for a, b in zip(x, y))

    def fill(z):
        x = []
        for u, on in zip(cap, z):
            x.append(min(12 - sum(x), u * on))
        return tuple(x)

    costs = {z: dot(c, fill(z)) + dot(f, z)
             for z in product((0, 1), repeat=3) if dot(cap, z) >= 12}
    ab = (1, 1, 0)
    best = min(costs.values())
    check("14.1.1", 1, fill(ab) == (8, 4, 0) and costs[ab] == best == 48)
    check("14.1.1", 2, costs[ab] - dot(c, (6, 6, 0)) - dot(f, ab) == -2
          and sorted(costs.values()) == [48, 51, 56, 61])
    check("14.1.2", 1, all(min(8, m * z) == 8 * z for z in (0, 1) for m in (8, 100))
          and 8 < 12 <= 100 * 1)
    check("14.1.2", 2, min(map(sum, costs)) == 2 and max(cap) == 8 < 12)

    def prices(m):
        return tuple(v + Q(w, u) for v, w, u in zip(c, f, m))

    loose, tight = prices((100,) * 3), prices(cap)
    check("14.2.1", 1, loose[0] == Q("1.18") and tight[0] == Q("3.25"))
    # 从每条线固定费中拆出最小固定费，开关和至少为 2，其余按实际产量下界计。
    extra = tuple(v + Q(w - min(f), u) for v, w, u in zip(c, f, cap))
    x = fill((1, 1, 1))
    z = (1, Q(4, 7), Q(3, 7))
    lp = dot(loose, x), dot(tight, x), 2 * min(f) + dot(extra, x)
    check("14.2.1", 2, all(a < b < d for a, b, d in (loose, tight, extra))
          and sum(z) == 2 and all(v <= u * t for v, u, t in zip(x, cap, z))
          and lp == (18, 42, Q(333, 7)) and best - lp[2] == Q(3, 7)
          and lp[2] == dot(c, x) + dot(f, z) and dot(f, z) == Q(221, 7))
    check("14.2.1", 3, dot(c, x) + dot(f, (0, 0, 0)) == 16 == costs[ab] - 32)
    check("14.2.2", 1, all(min(100 * t, u) == u * t for t in (0, 1) for u in cap)
          and lp[0] == 18 < lp[1] == 42)
    lower, upper = lp[1], costs[ab]
    check("14.2.2", 2, lower <= best <= upper < costs[1, 1, 1] == 61
          and Q(upper - lower, upper) == Q("0.125"))
    check("14.3.1", 1, 0 <= upper - best <= upper - lower == 6 > 5)
    pools = [(costs[1, 1, 1], upper), ()]
    check("14.3.1", 2, [min(p) if len(p) > 0 else None for p in pools] == [48, None])
    switch = Q(1, 10**7)
    check("14.3.1", 3, 10**8 * switch == 10 >= 8 > cap[0] * round(switch) == 0)
    # 删除需求行可取零。删某条上界则将缺口交给该线。
    witnesses = [tuple(u + (22 - sum(cap) if j == i else 0) for j, u in enumerate(cap))
                 for i in range(3)]
    check("14.3.2", 1, sum(cap) == 21 < 22 and witnesses[0] == (9, 7, 6)
          and all(sum(w) == 22 and all(w[j] <= cap[j] for j in range(3) if j != i)
                  for i, w in enumerate(witnesses)))
    check("14.3.2", 2, sum(map(min, witnesses[0], cap)) == 21 < sum(witnesses[0]) == 22)

    # 15 按单机固定顺序计算每张订单的完工、延迟及按时率。
    def schedule(jobs, order, start=0):
        done, late = [], []
        for j in order:
            r, p, due = jobs[j]
            start = max(start, r) + p
            done.append(start)
            late.append(start - due)
        return done, late

    def rate(late):
        return Q(sum(v <= 0 for v in late), len(late))

    def tardy(late):
        return [max(0, v) for v in late]

    check("15.1.1", 1, (11 - 9, 14 - 11, 14 - 9) == (2, 3, 5))
    jobs = [(0, 1, 10), (0, 4, 4)]
    first, second = (0, 1), (1, 0)
    ab, ba = schedule(jobs, first), schedule(jobs, second)
    check("15.1.1", 2, ab[1] == [-9, 1])
    check("15.1.1", 3, [v - sum((0, 2)) for v in (9, 11)] == [7, 9])
    check("15.1.2", 1, [(max(l), max(tardy(l))) for l in ([-3, -1], [-3, 2])]
          == [(-1, 0), (2, 2)])
    check("15.1.2", 2, [(sum(tardy(l)), rate(l)) for l in ([3, 0, 0, 0], [1, 1, 1, 0])]
          == [(3, Q(3, 4)), (3, Q(1, 4))])
    check("15.2.1", 1, schedule(jobs, first, 2)[0] == [3, 7] and ab[0] == [1, 5])
    check("15.2.1", 2, sum(ba[0]) == 9 and sum(ab[0]) == 6 and sum(ab[0]) - sum(ba[0]) == 1 - 4)
    totals = {p: sum(accumulate(p)) for p in permutations((1, 2, 4))}
    check("15.2.1", 3, totals[1, 2, 4] == min(totals.values()) == 11
          and totals[4, 2, 1] == 17 and all(v == dot(p, (3, 2, 1)) for p, v in totals.items()))
    check("15.2.2", 1, max(ba[1]) == 0 < max(ab[1]) == 1)
    pair = [(0, 3, 8), (0, 3, 5)]
    check("15.2.2", 2, max(schedule(pair, first)[1]) == 1 and schedule(pair, second)[1] == [-2, -2])
    four = [(0, 5, 5)] + [(0, 1, 6)] * 3
    stats = {p: (max(l), rate(l)) for p in permutations(range(4)) for _, l in [schedule(four, p)]}
    check("15.2.2", 3, stats[0, 1, 2, 3] == (2, Q(1, 2)) and min(v[0] for v in stats.values()) == 2
          and stats[1, 2, 3, 0] == (3, Q(3, 4)))
    start = max(4, 6)
    check("15.3.1", 1, (start, start + 3, start - 4) == (6, 9, 2))
    check("15.3.1", 2, [3 * max(0, 8 - (s + 2)) for s in (0, 6)] == [18, 0])
    urgent = [jobs[0], (0.5, 4, 4)]
    now, wait = [max(schedule(urgent, p)[1]) for p in (first, second)]
    check("15.3.2", 1, now == 1 > wait == 0.5)
    check("15.3.2", 2, wait == max(r + p - d for r, p, d in urgent) == 0.5)

    # 16 逐格登记占用，用离散工时枚举正常和停机两种场景。
    def slots(s, p):
        return set(range(s, s + p))

    a = slots(2, 2)
    check("16.1.1", 1, a == {2, 3} and max(a) + 1 == 4)
    check("16.1.1", 2, [divmod(v, 15) for v in (45, 120, 60)] == [(3, 0), (8, 0), (4, 0)])
    check("16.1.2", 1, min(s for r in range(2, 7) for s in range(2, 7) if s >= r + 1) == 3)

    def fixture_cost(s, t):
        return 3 * max(0, s + 2 - 6) + max(0, t + 3 - 5)

    # C2 独立且可在 2 开工，罚值为零。
    horizon = 6 + sum((2, 3, 2))
    plans = {(s, t): fixture_cost(s, t) for s, t in product(range(2, 21), repeat=2)
             if slots(s, 2).isdisjoint(slots(t, 3))}
    outage = {(s, t): cost for (s, t), cost in plans.items() if s >= 6}
    check("16.1.2", 2, horizon == 13 and min(outage.values()) == 6 ==
          min(v for (s, t), v in outage.items() if max(s + 2, t + 3, 4) <= horizon))
    check("16.2.1", 1, a.isdisjoint(slots(4, 3)) and a & slots(3, 3) == {3})
    down = slots(2, 4)
    check("16.2.1", 2, max(down) + 1 == 6 and slots(2, 6) - down == {6, 7})
    check("16.2.1", 3, min(s + 2 for s in range(2, 12) if slots(s, 2).isdisjoint(down)) == 8)
    use_a = {(r, s) for r in ("M2", "fixture") for s in a}
    use_b = {(r, s) for r in ("M3", "fixture") for s in slots(3, 3)}
    check("16.2.2", 1, use_a & use_b == {("fixture", 3)})
    check("16.2.2", 2, plans[2, 4] == 2)
    check("16.2.2", 3, plans[5, 2] == 3 > plans[2, 4] == min(plans.values()) == 2)
    check("16.3.1", 1, [max(0, min(4, t + 3) - max(2, t)) for t in (3, 4)] == [1, 0])
    check("16.3.1", 2, max(a) + 1 == 4 and max(a | slots(4, 1)) + 1 == 5)
    rows = ["A2", "A2", "C2"]
    check("16.3.2", 1, [rows.count(i) for i in ("A2", "B2", "C2")] == [2, 0, 1])
    spans = [(1, 8), (2, 3), (5, 6)]
    check("16.3.2", 2, [(i, j) for i, j in combinations(range(3), 2)
                         if spans[j][0] < spans[i][1]] == [(0, 1), (0, 2)])

    # 17 从边表复算里程、客户 4 的到达时刻与连通性。
    def evaluate(route):
        times = [0] + list(accumulate(abs(i - j) for i, j in zip(route, route[1:])))
        return times[-1], times[route.index(4)]

    def reverse(route, i, j):
        return route[:i] + route[i:j+1][::-1] + route[j+1:]

    direct = (0, 1, 2, 3, 4, 5, 0)
    check("17.1.1", 1, evaluate(direct)[0] ==
          min(evaluate((0,) + p + (0,))[0] for p in permutations(range(1, 6))) == 10)
    succ = (1, 2, 0, 4, 5, 3)
    seen, v = set(), 0
    while v not in seen:
        seen.add(v)
        v = succ[v]
    check("17.1.1", 2, sorted(succ) == list(range(6)) and seen == {0, 1, 2})
    group = {3, 4, 5}
    check("17.1.2", 1, sum(succ[i] not in group for i in group) == 0
          and sum(i in group and j not in group for i, j in zip(direct, direct[1:])) == 1)
    q = (4, 3, 2)
    check("17.1.2", 2, sum(q[:2]) - 5 == 2 and (q[0], sum(q[1:])) == (4, 5))
    arrival = 1 + 2
    start = max(arrival, 5)
    check("17.2.1", 1, start == 5 and start - arrival == 2)
    check("17.2.1", 2, 5 <= start <= 6 and start + 2 == 7 > 6)
    latest = max(s for s in range(5, 10) if s + 2 + 3 <= 10)
    check("17.2.2", 1, latest == min(9, 10 - 2 - 3) == 5)
    check("17.2.2", 2, latest - max(5, 6) == -1)
    r1 = (0, 1, 3, 2, 4, 5, 0)
    check("17.3.1", 1, reverse(r1, 2, 3) == direct)
    delta = abs(1 - 2) + abs(3 - 4) - abs(1 - 3) - abs(2 - 4)
    check("17.3.1", 2, evaluate(direct)[0] - evaluate(r1)[0] == delta == -2)
    r2 = (0, 2, 4, 1, 3, 5, 0)
    check("17.3.2", 1, evaluate(r2) == (16, 4) and evaluate(reverse(r2, 2, 4)) == (14, 8))

    def length(route):
        cost = {(0, 1): 3, (0, 2): 3, (1, 4): 4}
        return sum(cost.get(tuple(sorted(e)), 2) for e in zip(route, route[1:]))

    ring = (0, 1, 2, 3, 4, 0)
    check("17.3.2", 2, min(length(reverse(ring, i, j)) for i, j in combinations(range(1, 5), 2))
          == length(ring) == 11 > length((0, 3, 1, 2, 4, 0)) == 10)
    pairs = sum(1 for _ in combinations(range(100), 2))
    check("17.3.2", 3, pairs == 4950 and 100 * pairs == 495000)
    bad = (0, 1, 2, 2, 4, 5, 0)
    check("17.lab", 1, bad[0] == bad[-1] == 0 and [bad.count(i) for i in range(1, 6)] == [1, 2, 0, 1, 1])

    # 18 从实际利润重算缺货和积压损失，再枚举整数订量。
    def profit(q, d, p=10, c=1, v=0):
        return p * min(q, d) + v * max(0, q - d) - c * q

    def mean(xs):
        xs = list(xs)
        return Q(sum(xs), len(xs))

    demand = [2, 2, 2, 2, 7]

    def loss(q, p=10):
        return mean(profit(d, d, p) - profit(q, d, p) for d in demand)

    def cdf(q):
        return mean(d <= q for d in demand)

    def minimizers(fn):
        values = [fn(q) for q in range(max(demand) + 2)]
        return [q for q, v in enumerate(values) if v == min(values)]

    check("18.1.1", 1, profit(5, 3, 10, 3, 1) == 17)
    check("18.1.1", 2, [profit(1, 1) - profit(q, 1) for q in (0, 2)] == [9, 1])
    check("18.1.1", 3, (profit(7, 7), profit(2, 7), profit(7, 7) - profit(2, 7)) == (63, 18, 45))
    check("18.1.2", 1, min(2, 2) == min(7, 2) == 2 and 7 - 2 == 5)
    actual = [2, 3, 7]
    sales = [min(5, d) for d in actual]
    check("18.1.2", 2, sales == [2, 3, 5] and mean(v for v in sales if v < 5) == 2.5 < mean(actual) == 4)
    check("18.2.1", 1, Q(9, 9 + 1) == Q(18, 18 + 2) == Q("0.9")
          and minimizers(loss) == minimizers(lambda q: 2 * loss(q)))
    check("18.2.1", 2, loss(3) - loss(2) == -1 and all(
        loss(q + 1) - loss(q) == 10 * cdf(q) - 9 for q in range(9)))
    alpha = Q(9, 10)
    check("18.2.1", 3, cdf(6) == Q(4, 5) < alpha and cdf(7) == 1
          and min(q for q in range(8) if cdf(q) >= alpha) == min(minimizers(loss)) == 7)
    weights = [(0, 1), (2, 7), (7, 2)]
    check("18.2.2", 1, [Q(sum(w for d, w in weights if d <= q), 10) for q in (-1, 0, 2)]
          == [0, Q(1, 10), Q(4, 5)])
    check("18.2.2", 2, [q for q in range(9) if cdf(q - 1) <= alpha <= cdf(q)]
          == minimizers(loss) == [7])
    check("18.2.2", 3, minimizers(lambda q: loss(q, 5)) == list(range(2, 8))
          and all(loss(q, 5) == 4 for q in range(2, 8)) and loss(8, 5) > 4)

    def mae(q):
        return mean(abs(d - q) for d in demand)

    check("18.3.1", 1, minimizers(mae) == [2] and minimizers(loss) == [7]
          and mean(demand) == 3 and minimizers(lambda q: mean((d - q)**2 for d in demand)) == [3])
    check("18.3.1", 2, [(mae(q), loss(q)) for q in (2, 7)] == [(1, 9), (4, 4)])
    check("18.3.2", 1, [Q(profit(5, 5) - profit(q, 5), 10) for q in (3, 7)]
          == [Q("1.8"), Q("0.2")])
    check("18.3.2", 2, mean(profit(d, d) - profit(7, d) for d in (2, 7)) == Q(5, 2))

    # 19 枚举两天所有来电路径。策略只依赖当天日期和余票，不能读取明天的来电。
    calls = list(product((0, 1), repeat=2))
    policies = list(product((0, 1), repeat=4))

    def revenue(k, path, actions):
        result = 0
        for day, (call, price) in enumerate(zip(path, (70, 100))):
            if call and k > 0 and actions[2 * day + k - 1]:
                result += price
                k -= 1
        return result

    def future(k):
        return max(mean(revenue(k, path, a) for path in calls) for a in policies)

    last = [mean(100 * min(k, call) for call in (0, 1)) for k in range(3)]
    table = [future(k) for k in range(3)]
    check("19.1.1", 1, [r is not None and r > last[1] for r in (70, 40, None)] == [True, False, False])
    histories = {cash: [cash + 100 * x for x in (0, 1)] for cash in (80, 120)}
    check("19.1.1", 2, all([v - cash for v in payoffs] == [0, 100]
          for cash, payoffs in histories.items()) and 100 * Q(1, 5) < 60 < 100 * Q(9, 10))
    sell, keep = (60, 60), (0, 100)
    check("19.1.2", 1, mean(keep) == 50 and mean(sell) - mean(keep) == 10)
    check("19.1.2", 2, mean(map(max, sell, keep)) == 80 > max(mean(sell), mean(keep)) == 60)
    check("19.2.1", 1, last[0] == table[0] == 0 and last[1] == 50)
    check("19.2.1", 2, max(last[2], 70 + last[1]) == 120 > last[2] == 50)
    check("19.2.1", 3, table[1] == mean([last[1], max(last[1], 70 + last[0])]) == 60)
    check("19.2.2", 1, last == [0, 50, 50] and [last[k] - last[k-1] for k in (1, 2)] == [50, 0])
    check("19.2.2", 2, last[2] - last[1] == 0 < 20 < last[2] / 2 == 25)
    check("19.3.1", 1, table[2] == mean([120, 50]) == 85)
    check("19.3.1", 2, table[1] == 60 and table[2] - table[1] == 25)
    rows = [[0] * 101 for _ in range(2)]
    check("19.3.2", 1, sum(1 for _ in product(range(30), range(1, 101))) == 3000
          and sum(map(len, rows)) == 202)
    check("19.3.2", 2, [40 + table[k-1] >= table[k] for k in (1, 2)] == [False, True])
    check("19.3.2", 3, table[2] - table[0] == 25 + 60 == 85 > 70)

    # 20 固定订量后先逐情景补足缺口。分段仿射成本可按端点及交点核验。
    demands = (4, 10)
    grid = range(15)

    def bill(q, d):
        return 2 * q + 5 * max(0, d - q)

    def expected(q, p=Q(1, 5)):
        return (1 - p) * bill(q, 4) + p * bill(q, 10)

    def worst(q):
        return max(bill(q, d) for d in range(4, 11))

    # 逐情景独立选量，相比同一签约量可取得更低的成本。
    independent = [min((bill(q, d), q) for q in grid) for d in demands]
    ev = dot((Q(4, 5), Q(1, 5)), [v for v, _ in independent])
    opt, q0 = min((expected(q), q) for q in grid)
    check("20.1.1", 1, [q for _, q in independent] == [4, 10] and ev < opt and q0 == 4)
    check("20.1.1", 2, [min(y for y in grid if 4 + y >= d) for d in demands] == [0, 6])
    check("20.1.2", 1, independent == [(8, 4), (20, 10)] and opt == 14 and ev == Q("10.4")
          and opt - ev == Q("3.6"))
    check("20.1.2", 2, ev + 4 == Q("14.4") > opt)
    check("20.2.1", 1, [max(0, d - 5) for d in demands] == [0, 5] and 10 - 5 - 4 == 1)
    check("20.2.1", 2, expected(4) == 14 == 8 + Q(1, 5) * 5 * 6)
    check("20.2.1", 3, min(q for q in grid if all(q + 3 >= d for d in demands)) == 7
          and 6 + 3 == 9 < max(demands))
    check("20.2.2", 1, all([expected(q+1, p) - expected(q, p) for p in (Q(1, 5), Q(3, 5), Q(2, 5))]
                             == [1, -1, 0] for q in range(4, 10)))
    avg_d = dot((Q(4, 5), Q(1, 5)), demands)
    check("20.2.2", 2, avg_d == Q("5.2") and expected(avg_d) == Q("15.2")
          and expected(avg_d) - opt == Q("1.2") and opt - ev == Q("3.6"))
    check("20.3.1", 1, (worst(4), worst(8)) == (38, 26))
    check("20.3.1", 2, [bill(8, d) for d in (4, 8, 10)] == [16, 16, 26]
          and all(worst(q) == bill(q, 10) for q in grid))
    check("20.3.1", 3, [worst(q) for q in (9, 10, 11)] == [23, 20, 22]
          and min((worst(q), q) for q in grid) == (20, 10)
          and all(worst(q) == max(2*q, 50-3*q) for q in grid))
    feasible = [q for q in grid if worst(q) <= 26]
    check("20.3.2", 1, feasible == list(range(8, 14)) and expected(10) == 20
          and min((expected(q), q) for q in feasible) == (18, 8)
          and all(expected(q) < expected(q+1) for q in feasible[:-1]))
    check("20.3.2", 2, min(map(worst, grid)) == 20 > 19 and 2 * max(demands) == 20)
