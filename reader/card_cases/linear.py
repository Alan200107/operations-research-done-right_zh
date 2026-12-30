def verify(check):
    from fractions import Fraction as F
    from itertools import combinations, permutations, product
    from math import factorial

    # 1　按工单顺序枚举互异空位，保留零费用与空解的区别。
    def plans(cost):
        return {p: sum(cost[i][j] for i, j in enumerate(p))
                for p in permutations(range(len(cost[0])), len(cost))
                if all(cost[i][j] is not None for i, j in enumerate(p))}

    def cells(plan, slots=2):
        return tuple(tuple(int(j == k) for k in range(slots)) for j in plan)

    cost = ((1, 2), (2, 100))
    direct, swap = (0, 1), (1, 0)
    check("1.1.1", 1, cells(direct) == ((1, 0), (0, 1)) and cells(swap) == ((0, 1), (1, 0)))
    finish = 9 * 60 + 90
    check("1.1.1", 2, divmod(finish, 60) == (10, 30) and 10 * 60 < finish)
    check("1.1.2", 1, sum(c * bit for row, bits in zip(cost, cells(swap))
                          for c, bit in zip(row, bits)) == 4)
    blocked = ((1, None), (2, None))
    check("1.1.2", 2, not plans(blocked) and plans(((1, None), (2, 10000))) == {direct: 10001})
    rows = ((0, 1, 0), (1, 0, 1))
    check("1.2.1", 1, list(map(sum, rows)) == [1, 2] and max(map(sum, zip(*rows))) == 1)
    counts = [sum(row) for row in ((1,), ())]
    check("1.2.1", 2, counts == [1, 0] and all(n <= 1 for n in counts) and not all(n == 1 for n in counts))
    columns = list(map(sum, zip(*cells(direct, 3))))
    check("1.2.2", 1, columns == [1, 1, 0] and sum(columns) < len(columns))
    check("1.2.2", 2, len(blocked) == len(blocked[0]) and not plans(blocked) and bool(plans(blocked[:1])))
    totals = plans(cost)
    first = min(range(2), key=cost[0].__getitem__)
    check("1.3.1", 1, totals[first, 1-first] == 101 and min(totals.values()) == totals[swap] == 4)
    da, db = (b-a for a, b in cost)
    check("1.3.1", 2, (da, db) == (1, 98) and totals[direct]-totals[swap] == db-da == 97
          and all((a+d <= b+c) == (b-a >= d-c) for a,b,c,d in product(range(4), repeat=4)))
    check("1.3.2", 1, plans(((1, 2), (2, None))) == {swap: 4} and plans(((0, 2), (2, 0)))[direct] == 0)
    check("1.3.2", 2, (factorial(10), factorial(11)) == (3628800, 39916800))

    # 2　正单价下，固定自制工时只需补足余量。沿可行线段核对端点和中点。
    def feasible(x, y, cap=10, demand=12):
        return 0 <= x <= cap and y >= 0 and x+y >= demand

    def bill(x, y, rate=5):
        return 2*x + rate*y

    check("2.1.1", 1, feasible(9.5, 2.5) and 9.5+2.5 == 12)
    hours = (12-10) / F(1, 2)
    check("2.1.1", 2, hours == 4 and min(3*n for n in range(4) if 3*n >= hours) == 6)
    P, Q = (0, 12), (10, 2)
    check("2.1.2", 1, bill(*Q) == 30 and bill(*P)-bill(*Q) == 30)
    check("2.1.2", 2, min(y for y in range(13) if feasible(8,y)) == 4
          and feasible(8,5) and not feasible(8,3) and 12-(8+3) == 1)
    m = tuple((x+y)/2 for x,y in zip(P,Q))
    check("2.2.1", 1, P != Q and m == (5,7) and all(feasible(*p) and bill(*p,2) == 24 for p in (P,m,Q)))
    x,y = Q
    def det(a,b,c,d):
        return a*d-b*c

    check("2.2.1", 2, feasible(x,y) and x == 10 and x+y == 12 and det(1,0,1,1) != 0)
    # 取 x,y 两列为基，用克拉默法则解方程。
    D = det(1,1,1,0)
    basic = (F(det(12,1,10,0), D), F(det(1,12,1,10), D))
    check("2.2.1", 3, basic == (10,2) and min(basic) >= 0 and feasible(*basic))
    segment = [(F(k,10), 12-F(k,10)) for k in range(101)]
    check("2.2.2", 1, {bill(*p,2) for p in segment} == {24} and bill(5,8,2) > 24)
    check("2.2.2", 2, (bill(*P), bill(*Q)) == (60,30) and min(bill(*p) for p in segment) == 30)
    t = F(3,10)
    mix = tuple((1-t)*u+t*v for u,v in zip(P,Q))
    check("2.2.2", 3, mix == (3,9) and feasible(*mix) and bill(*mix,2) == 24)
    check("2.3.1", 1, 10+1 < 12 and all(feasible(0,12+t) and bill(0,12+t,-1) == -12-t
                                         for t in (0,1,10**6)) and bill(0,1,-1) < 0)
    check("2.3.1", 2, feasible(9,3) and bill(9,3) == 33 and feasible(*Q) and bill(*Q) < 33)
    check("2.3.2", 1, all((x+y >= 12) == (-x-y <= -12) for x,y in product(range(14), repeat=2))
          and 0 <= 12 and not feasible(0,0))
    x,y = 9,4
    margins = (x+y-12,10-x)
    check("2.3.2", 2, margins == (1,1) and [60*s for s in margins] == [60,60] and bill(x,y) == 38)

    # 3　单独检查两侧可行性、对偶价差与四个互补乘积。
    def priced(lam, mu):
        return min(lam,mu) >= 0 and lam-mu <= 2 and lam <= 5

    def lower(lam, mu, cap=10, demand=12):
        return demand*lam-cap*mu

    def parts(x,y,lam,mu):
        return (lam*(x+y-12), mu*(10-x), x*(2-lam+mu), y*(5-lam))

    check("3.1.1", 1, all((x <= 10) == (-3*x >= -30) for x in range(13)) and 3*10 == 30)
    check("3.1.1", 2, min(5*(x+y)-3*x for x,y in segment) == 5*12-3*10 == 30
          and all(5*(x+y)-3*x == bill(x,y) for x,y in segment))
    check("3.1.2", 1, priced(4,2) and (4-2,4) == (2,4) and not priced(4,1) and 4-1 == 3)
    check("3.1.2", 2, priced(2,0) and priced(5,3) and lower(2,0) == 24 and lower(5,3) == bill(*Q) == 30)
    check("3.1.2", 3, 1*(-3) == -3 > 2*(-3) == -6 and 1*3 < 2*3)
    A = ((1,1),(-1,0))
    rhs = (12,-10)
    def dot(u,v):
        return sum(a*b for a,b in zip(u,v))

    check("3.2.1", 1, tuple(dot(row,Q) for row in A) == rhs and min(Q) >= 0)
    w = (5,3)
    check("3.2.1", 2, tuple(dot(col,w) for col in zip(*A)) == (2,5) and dot(rhs,w) == 30)
    price = F(1,2)
    check("3.2.1", 3, 2*price == 1 and 3*price == F(3,2) < min(z for z in range(4) if 2*z >= 3) == 2)
    gap = parts(9,3,*w)
    check("3.2.2", 1, gap == (0,3,0,0) and sum(gap) == bill(9,3)-lower(*w) == 3)
    check("3.2.2", 2, feasible(10,0,demand=10) and priced(2,0)
          and bill(10,0) == lower(2,0,demand=10) == 20)
    check("3.2.2", 3, feasible(*Q) and priced(*w) and parts(*Q,*w) == (0,0,0,0)
          and lower(*w) == bill(*Q) == 30)
    check("3.3.1", 1, feasible(9,3) and priced(4,2) and lower(4,2) <= bill(9,3))
    check("3.3.1", 2, bill(15,0) == lower(10,9) == 30 and not feasible(15,0) and not priced(10,9))
    check("3.3.2", 1, feasible(9,3) and priced(*w) and bill(9,3) == 33 and bill(9,3)-lower(*w) == 3)
    check("3.3.2", 2, priced(2,0) and bill(*Q)-lower(2,0) == 6 and lower(*w) == bill(*Q))
    y = F("1.99999999")
    check("3.3.2", 3, round(bill(10,y),2) == 30 and 12-(10+y) == F(1,10**8) and not feasible(10,y))

    # 4　运行费由工时方案算出，逐一对照上下界与合同报价。
    def best(cap):
        return min((bill(x,12-x),x,12-x) for x in (0,cap,12) if feasible(x,12-x,cap))

    def V(cap):
        return best(cap)[0]

    check("4.1.1", 1, best(15) == (24,12,0) and 15-best(15)[1] == 3)
    delta = min(4,10-8)
    check("4.1.1", 2, delta == 2 and bill(8,4) == 36 and bill(8+delta,4-delta) == 30)
    check("4.1.2", 1, best(7)[1:] == (7,5) and best(14)[1:] == (12,0) and 14-best(14)[1] == 2)
    check("4.1.2", 2, [(lower(5,3,b),lower(2,0,b),V(b)) for b in (8,13)] == [(36,24,36),(21,24,24)])
    check("4.2.1", 1, (V(10),V(11)) == (30,27) and V(13)-V(14) == 0 and V(11.5)-V(12.5) == 1.5)
    check("4.2.1", 2, lower(5,3,10) == V(10) and V(10)-V(15) == 6 < 3*(15-10) == 15)
    h = F(1,2)
    check("4.2.2", 1, (V(12-h),V(12),V(12+h)) == (25.5,24,24)
          and ((V(12)-V(12-h))/h,(V(12+h)-V(12))/h) == (-3,0))
    check("4.2.2", 2, all(priced(l,m) and lower(l,m,12) == V(12) == 24 for l,m in ((2,0),(4,2),(5,3)))
          and V(12)-V(13) == 0)
    # 每一段均线性，检查全部折点和端点即可。
    bills = {q: V(10+q)+min(q,1)+4*max(q-1,0) for q in (0,1,2,5)}
    check("4.3.1", 1, bills == {0:30,1:28,2:29,5:41} and min(bills,key=bills.get) == 1)
    tier = {(i,j): V(10+i+j)+6*i+j for i,j in product((0,1), repeat=2)}
    check("4.3.1", 2, tier[0,1] == min(tier.values()) == 28 and tier[1,0] == 33 and tier[1,1] == 31
          and min(v for (i,j),v in tier.items() if not j or i) == tier[0,0] == 30)
    check("4.3.2", 1, V(15)+9 == 33 and V(15)+9-V(10) == 3)
    check("4.3.2", 2, V(10)-V(15) == 6 and F(V(10)-V(15),5) == F(6,5))

    # 5　用有理数核验切线、乘子和方差。收益率用百分点计。
    def square(x):
        return x*x

    check("5.1.1", 1, square((0+4)/2) == 4 < (square(0)+square(4))/2 == 8)
    x = 1 + F(1,10)*(2-1)
    check("5.1.1", 2, square(1-2) == 1 > square(x-2) == F("0.81") > square(2-2) == 0)
    check("5.1.1", 3, square(2)+2*2*(3-2) == 8 < square(3) == 9)
    half = F(1,2)
    def variance(b):
        return (1-b)**2 + 4*b*b

    def objective(b):
        return half*variance(b)

    def mean(b):
        return 2*(1-b) + 6*b

    check("5.1.2", 1, (objective(1)-2*objective(half)+objective(0))/half**2 == 5)
    check("5.1.2", 2, 12*0**2 == 0 and all(4*x**3 < 4*y**3 and ((x+y)/2)**4 < (x**4+y**4)/2
          for x,y in combinations(range(-4,5),2)))
    # 四个等可能结果，收益分别在均值两侧偏离 1 和 2。
    sample = [half*(a+b) for a,b in product((1,3),(4,8))]
    v = sum((r-sum(sample)/4)**2 for r in sample)/4
    check("5.1.2", 3, v == variance(half) == F("1.25") and v/2 == F("0.625"))
    domain = [F(k,4) for k in range(-8,17)]
    check("5.2.1", 1, all(x*x+2*(1-x) == (x-1)**2+1 for x in domain)
          and min(x*x for x in domain if x >= 1) == 1)
    x,lam = 2,4
    check("5.2.1", 2, 2-x <= 0 and lam >= 0 and 2*x-lam == 0 and lam*(2-x) == 0)
    check("5.2.1", 3, all((x-3)**2+4*(x-1) == (x-1)**2+4 for x in domain)
          and min((x-3)**2 for x in domain if x <= 1) == 4)
    a,b = F(2,5),F(3,5)
    check("5.2.2", 1, a+b == 1 and min(a,b) > 0 and 2*a+6*b == F("4.4") > 4)
    x,lam = 1,2
    check("5.2.2", 2, 1-2 < 0 and 2*x-lam == 0 and lam-lam**2/4 == x*x == 1)
    zeros = [x for x in domain if x*x <= 0]
    check("5.2.2", 3, zeros == [0] and 2*zeros[0] == 0 and 1+(-1) == 0)
    check("5.3.1", 1, mean(half) == 4 and objective(half) == F("0.625") < objective(1) == 2)
    weights = [F(k,100) for k in range(101)]
    check("5.3.1", 2, min(b for b in weights if mean(b) >= 5) == F(3,4)
          and mean(F(3,5)) == F("4.4") and 5-mean(F(3,5)) == F("0.6"))
    # 配方给出连续最小点，收益线性，门槛超过两个端点的收益即不可行。
    check("5.3.1", 3, all(objective(b) == F(2,5)+F(5,2)*(b-F(1,5))**2 for b in weights)
          and min(weights,key=objective) == F(1,5) and mean(F(1,5)) >= 2
          and [b for b in weights if mean(b) >= 6] == [1] and max(map(mean,weights)) < F("6.1"))
    a,b = half,half
    lam = (4*b-a)/4
    nu = 2*lam-a
    check("5.3.2", 1, mean(b) == 4 and lam == (5*b-1)/4 == F("0.375") and nu == F(1,4)
          and a-2*lam+nu == 4*b-6*lam+nu == 0)
    h = F(1,100)
    check("5.3.2", 2, 2*lam*h == F("0.0075") and variance(b+h/4)-variance(b) == F("0.00753125")
          and (variance(b+h/4)-variance(b-h/4))/(2*h) == 2*lam)
    def rank_one(v,b,rho=0):
        w = (1-b,b)
        return half*(dot(v,w)**2+rho*dot(w,w))

    flat, tilted = (1,1),(1,2)
    allowed = [b for b in weights if mean(b) >= 4]
    check("5.lab", 1, (min(allowed),max(allowed)) == (half,1) and dot(flat,(-1,1))**2 == 0
          and {rank_one(flat,b) for b in allowed} == {half})
    check("5.lab", 2, dot(tilted,(-1,1))**2 == 1
          and min((rank_one(tilted,b),b) for b in allowed) == (F(9,8),half)
          and [rank_one(flat,b,F(1,5)) for b in (half,1)] == [F("0.55"),F("0.60")])
    check("5.lab", 3, 2*rank_one(flat,half) == 2*rank_one(flat,1) == 1 and mean(half) == 4 < mean(1) == 6)

    # 6　把 Hall 余量与所有允许的排列逐一对比。
    def slacks(graph):
        return [len(set().union(*(graph[i] for i in group)))-n
                for n in range(len(graph)+1) for group in combinations(range(len(graph)),n)]

    def matching(graph,slots):
        return [p for p in permutations(slots,len(graph)) if all(j in row for j,row in zip(p,graph))]

    matched = {"甲":"A","乙":"B"}
    check("6.1.1", 1, len(set(matched.values())) == len(matched) and set("ABC")-set(matched.values()) == {"C"})
    original = {("甲","A")}
    path = {("乙","A"),("甲","A"),("甲","B")}
    after = original ^ path
    check("6.1.1", 2, len(after) == len(original)+1 and after == {("乙","A"),("甲","B")})
    rows = ("AB","BC")
    check("6.1.2", 1, sum(map(len,rows)) == 4 and set().union(*rows) == set("ABC"))
    graph = ("AB","A")
    check("6.1.2", 2, slacks(graph) == [0,1,0,0] and matching(graph,"AB") == [("B","A")])
    group = ("AB",)*4
    check("6.1.2", 3, min(slacks(group)) == -2 and bool(matching(group[:2],"AB"))
          and not matching(group[:3],"ABC"))
    check("6.2.1", 1, cost[0][1]-1 == 1 and 1+2 == 3 > cost[0][1])
    prices = (2,5)
    check("6.2.1", 2, all(2+v <= c for v,c in zip((0,3),prices))
          and 2+sum((0,3)) == 5 > min(prices) == 2)
    u = tuple(map(min,cost))
    residuals = tuple(tuple(c-p for c in row) for row,p in zip(cost,u))
    v = tuple(map(min,zip(*residuals)))
    check("6.2.2", 1, u == (1,2) and residuals == ((0,1),(0,98)) and v == (0,1)
          and sum(u) == 3 and sum(u)+sum(v) == 4)
    check("6.2.2", 2, all(u[i]+v[j] <= cost[i][j] for i,j in product(range(2),repeat=2))
          and all(u[i]+v[j] == cost[i][j] == 2 for i,j in enumerate(swap))
          and sum(u)+sum(v) == totals[swap] == 4)
    short, repaired = ("A","A","BC"),("AB","A","BC")
    check("6.3.1", 1, min(slacks(short[:2])) == -1 and min(slacks(repaired[:2])) == 0
          and matching(repaired,"ABC") == [("B","A","C")])
    other = ("AB","A","C","C")
    check("6.3.1", 2, min(slacks(other[:2])) == 0 and min(slacks(other[2:])) == -1
          and not matching(other,"ABCD"))
    check("6.3.2", 1, len(slacks(other))-1 == 15 and len(list(permutations("ABCD"))) == 24)
    options = ["".join(p) for n in range(4) for p in combinations("ABC",n)]
    check("6.3.2", 2, len(slacks(short))-1 == 7 and min(slacks(short)) == -1
          and len(list(permutations("ABC"))) == 6 and not matching(short,"ABC")
          and all((min(slacks(g)) == 0) == bool(matching(g,"ABC")) for g in product(options, repeat=3)))
