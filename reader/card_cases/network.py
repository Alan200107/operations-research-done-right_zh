def verify(check):
    from collections import Counter
    from fractions import Fraction as F
    from itertools import combinations, permutations, product
    from math import ceil, floor, isfinite

    # 7　按原边重建可加、可撤的残量。割容量始终在原图上算。
    def residual(arcs):
        return {(i, j): r for a, b, u, f in arcs
                for i, j, r in ((a, b, u-f), (b, a, f)) if r > 0}

    def cut(arcs):
        reach = {'s'}
        edges = residual(arcs)
        while True:
            extra = {j for i, j in edges if i in reach} - reach
            if not extra:
                return reach, sum(u for i, j, u, f in arcs if i in reach and j not in reach)
            reach.update(extra)

    check('7.1.1', 1, max(0, 7+4-10) == 1)
    incoming = sum((4, 6))
    check('7.1.1', 2, incoming == 10 and 15-incoming == 5)
    check('7.1.1', 3, 12-2 == 10 and 12 == 2+10)
    check('7.1.2', 1, max(b for b in range(11) if 7+b <= 10) == 3)
    allowed = {'甲A', '甲B', '乙A'}
    assignments = [p for p in permutations('AB') if '甲'+p[0] in allowed and '乙'+p[1] in allowed]
    check('7.1.2', 2, assignments == [('B', 'A')])
    check('7.2.1', 1, residual([('w','d',8,5)]) == {('w','d'): 3, ('d','w'): 5})
    old = {'s甲', '甲A', 'At'}
    route = 's乙A甲Bt'
    edges = allowed | {'s甲', 's乙', 'At', 'Bt'}
    r = residual([(a, b, 1, int(a+b in old)) for a, b in edges])
    path = list(zip(route, route[1:]))
    new = old ^ {a+b if a+b in edges else b+a for a, b in path}
    check('7.2.1', 2, min(r[e] for e in path) == 1 and new == {'s甲','s乙','甲B','乙A','At','Bt'})
    # 两条出站线各接若干单位容量支路，每步增广 1，达到次数上界。
    units = [min(c-i, 1) for c in (3, 5) for i in range(c)]
    check('7.2.1', 3, len(units) == sum(units) == 8)
    check('7.2.2', 1, max(a+b-c for a,b,c in product(range(5),range(7),range(9))) == 10)
    saturated = [('s','a',4,4), ('s','b',5,5), ('a','t',4,4), ('b','t',5,5)]
    check('7.2.2', 2, cut(saturated) == ({'s'},9) and sum(f for i,j,u,f in saturated if j=='t') == 9)

    def line(a, b):
        f = max(i for i in range(a+1) if i <= b)
        return f, cut([('s','m',a,f), ('m','t',b,f)])

    check('7.3.1', 1, line(12,9) == (9, ({'s','m'},9)))
    check('7.3.1', 2, line(10,10) == (10, ({'s'},10)) and line(14,10) == (10, ({'s','m'},10)))
    gains = [line(10+d,14-d)[0]-10 for d in range(5)]
    check('7.3.2', 1, gains == [0,1,2,1,0])
    check('7.3.2', 2, min(d for d in range(4) if line(13,11+d)[0] >= 13) == 2)

    # 8　两仓两店，枚举容量表，按实际占用方向生成带费用的残量边。
    def reduced(edges, pi):
        return [c+pi[i]-pi[j] for i,j,c in edges]

    check('8.1.1', 1, reduced([(0,1,2)], (0,2)) == [0])
    paths = [[(0,1,1),(1,2,5)], [(0,2,9)]]
    check('8.1.1', 2, [sum(reduced(p,(0,8,4))) for p in paths] == [2,5]
          and sum(reduced(paths[0]+[(2,0,3)],(0,8,4))) == 9)
    added = max(q for q in range(11) if 7+q <= 10)
    check('8.1.2', 1, added == 3 and 2*(7+added)-2*7 == 6)
    paid = 2*100
    check('8.1.2', 2, residual([('w','d',2,2)]) == {('d','w'):2}
          and [paid-refund for refund in (100,0)] == [100,200])

    def balances(row):
        a,b,c,d = row
        return a+b, c+d, -a-c, -b-d

    def dot(a, b):
        return sum(x*y for x,y in zip(a,b))

    prices = (1,2,2,100)
    tables = list(product((0,1), repeat=4))
    bills = {x: dot(prices,x) for x in tables if balances(x) == (1,1,-1,-1)}
    diag, cross = (1,0,0,1), (0,1,1,0)
    check('8.2.1', 1, bills == {diag:101, cross:4})
    check('8.2.1', 2, (7-2, 0-5) == (5,-5))
    delivered = max(a+b for a,b in product(range(4),range(3)) if a+b <= 4)
    check('8.2.1', 3, delivered == 4 and 5-delivered == 1)
    check('8.2.2', 1, sum((3,-5)) == -2 and min(3*q+5*(1-q) for q in (0,1)) == 3)
    delta = tuple(b-a for a,b in zip(diag,cross))
    check('8.2.2', 2, delta == (-1,1,1,-1) and balances(delta) == (0,0,0,0))
    lanes = [(0,2), (0,3), (1,2), (1,3)]
    def changes(x):
        return [(j,i,-c) if used else (i,j,c) for (i,j),c,used in zip(lanes, prices, x)]

    cycle = changes(diag)
    check('8.3.1', 1, sum(c for i,j,c in cycle) == bills[cross]-bills[diag] == -97
          and bills[cross] == 4 and all(abs(q)==1 for q in delta))
    check('8.3.1', 2, len(tables) == 16 and len(bills) == 2)
    check('8.3.2', 1, reduced(changes(cross), (0,-1,1,2)) == [0,0,0,97] and min(bills.values()) == 4)
    dirs = [(0,1,3),(1,0,-3)]
    check('8.3.2', 2, len(residual([(0,1,10,4)])) == 2
          and [p for p in range(-5,10) if min(reduced(dirs, (1,p))) >= 0] == [4])
    # 新源到每个节点的零费用边等价于初始距离全零。
    def distances(edges, n):
        d = [0]*n
        for _ in range(n-1):
            for i,j,c in edges:
                d[j] = min(d[j], d[i]+c)
        return d

    edge = [(0,1,-2)]
    d = distances(edge,2)
    check('8.3.2', 3, d == [0,-2] and reduced(edge,d) == [0]
          and distances(changes(cross),4) == [-2,-3,-1,0])

    # 9　双随机矩阵按行展开。取两个排列的凸组合，直接按四格费用计价。
    h = F(1,2)
    X = (F(7,10), F(3,10), F(3,10), F(7,10))
    check('9.1.1', 1, min(X) >= 0 and balances(X) == (1,1,-1,-1))
    alpha = min(q for q,d in zip(X,diag) if d)
    check('9.1.1', 2, alpha == F(7,10) and tuple((x-alpha*d)/(1-alpha) for x,d in zip(X,diag)) == cross)
    fees = (1,4,4,1)
    mixed = tuple((a+b)*h for a,b in zip(diag,cross))
    check('9.1.2', 1, [dot(fees,x) for x in (diag,cross,mixed)] == [2,8,5])
    check('9.1.2', 2, mixed == (h,)*4 and all(dot((1,)*4,x)==2 for x in (diag,cross,mixed)))

    def det(B):
        if not B:
            return 1
        return sum((-1)**j * c * det([row[:j]+row[j+1:] for row in B[1:]])
                   for j,c in enumerate(B[0]))

    check('9.2.1', 1, det([(1,1),(1,-1)]) == -2)
    signed = [(1,1,0,0),(0,0,1,1),(-1,0,-1,0),(0,-1,0,-1)]
    minors = {det([[signed[i][j] for j in cols] for i in rows])
              for n in range(1,5) for rows in combinations(range(4),n) for cols in combinations(range(4),n)}
    check('9.2.1', 2, minors == {-1,0,1} and det([r[:3] for r in signed[:3]]) == -1 and det(signed) == 0)
    # 对 -x <= 0, x <= b 两行，分别令其紧，核对右端是否为整数。
    endpoints = [[F(rhs,a) for a,rhs in [(-1,0),(1,b)]] for b in (3,F(5,2))]
    check('9.2.2', 1, [all(x==floor(x) for x in pair) for pair in endpoints] == [True, False]
          and endpoints[1][-1]==F(5,2))
    B = [(1,1),(0,1)]
    check('9.2.2', 2, det(B) == 1 and det([(5,1),(2,1)]) == 3 and [dot(row,(3,2)) for row in B] == [5,2])

    def fixture(k):
        # 行列和固定，t 的两端为 0 与 min(1,k/2)，线性成本取端点即可。
        lp = min((dot(fees,(t,1-t,1-t,t)), t) for t in (0,min(1,F(k,2))))
        ip = min((dot(fees,x), x[0]) for x in bills if x[0]+x[3] <= k)
        return lp, ip

    (a,t), (b,s) = fixture(1)
    (c,u), (d,v) = fixture(2)
    check('9.3.1', 1, t == h and mixed[0]+mixed[3] == 1 < diag[0]+diag[3] == 2)
    check('9.3.1', 2, det([(1,1,0),(0,1,1),(1,0,1)]) == 2 and u == v == 1 and c == d == 2)
    check('9.3.2', 1, b-a == 3 and (a,b) == (5,8))
    check('9.3.2', 2, (a-c,b-a,d-c) == (3,3,0) and b-d == (a-c)+(b-a)-(d-c) == 6)
    check('9.3.2', 3, (t,s,a,b) == (h,0,5,8) and 8-6*t == a and 8-6*s == b)

    # 10–11　固定 z 后先满足 12 小时订单，优先使用低价自有工时。
    # 连续松弛的最低成本是分段线性的，只需比 z 的端点和工时达到上限的折点。
    def job(x,y,z):
        return 2*x+5*y+24*z

    def valid(x,y,z,M=100,cap=12):
        return 0 <= x <= min(10,M*z) and 0 <= y <= cap and x+y >= 12 and z in (0,1)

    def solve(M, switches):
        plans = []
        for z in switches:
            x = min(10,M*z)
            plans.append((job(x,12-x,z), x, 12-x, z))
        return min(plans)

    def relax(M):
        return solve(M,(0,1,min(1,F(10,M))))

    off, on = (solve(100,[z]) for z in (0,1))
    check('10.1.1', 1, valid(3.5,8.5,1) and not valid(3.5,8.5,h))
    check('10.1.1', 2, (off,on) == ((60,0,12,0),(54,10,2,1)))
    check('10.1.2', 1, job(3+3,0,1) == 36)
    check('10.1.2', 2, job(8,4,1) == off[0] and job(7,5,1)-off[0] == 3)
    check('10.1.2', 3, job(10,2,1) == 54 and off[0]-job(10,2,1) == 6)
    check('10.2.1', 1, min(10,F(27,3)) == 9 and valid(9,3,1,9))
    check('10.2.1', 2, max(x-6 for x in range(11)) == 4 and [6+4*z for z in (0,1)] == [6,10])
    check('10.2.2', 1, valid(0,12,1,10) and not valid(h,12-h,0,10))
    check('10.2.2', 2, valid(1.5,10.5,1,10) and not 2*1 <= 1.5 <= 10*1)
    tight, weak = relax(10), relax(100)
    check('10.3.1', 1, tight[0] > weak[0] and tight[3] == 1 and weak[3] == F(1,10)
          and solve(10,(0,1)) == solve(100,(0,1)))
    point = tuple((a+b)*h for a,b in zip((0,0),(8,1)))
    check('10.3.1', 2, point == (4,h) and 0 <= point[0] <= 10*point[1] and point[1] not in (0,1))
    check('10.3.2', 1, weak[1:] == (10,2,F(1,10)) and not valid(*weak[1:]) and valid(10,2,1))
    check('10.3.2', 2, (weak[0],tight[0]) == (F('32.4'),54))
    check('10.3.2', 3, relax(6)[0] == 60 > on[0] == 54 and valid(*on[1:]) and not valid(*on[1:],M=6))

    root, x, y, z = weak
    check('11.1.1', 1, (x,y,z)==(10,2,F(1,10)) and 0<z<1 and x<=100*z and x+y>=12)
    check('11.1.1', 2, not valid(x,y,round(z)) and valid(*off[1:]) and off[2]==12)
    r = F('3.7')
    branches = lambda n: (n <= floor(r), n >= ceil(r))
    check('11.1.2', 1, not any(branches(r)) and all(sum(branches(n)) == 1 for n in range(-5,10))
          and (floor(r),ceil(r)) == (3,4) and branches(5)[1])
    best = min(off[0],on[0])
    check('11.1.2', 2, (root,off[0],on[0],best)==(F('32.4'),60,54,54))
    check('11.2.1', 1, off[0] == 60 > best and valid(*on[1:]) and on[0] == 54)
    check('11.2.1', 2, [min([on[0], *nodes]) for nodes in ([root,root],[root],[52],[])] == [root,root,52,54])
    check('11.2.2', 1, 0+8 < 12 and not valid(*off[1:],cap=8) and off[0] > on[0])
    check('11.2.2', 2, valid(*on[1:]) and on[0] == 5*12-3*10+24 == 54 and min(off,on) == on)
    gap = on[0]-root
    check('11.3.1', 1, gap == F('21.6') and 0 <= on[0]-best <= on[0]-52 == 2)
    check('11.3.1', 2, gap/54 == F(40,100) and round(100*((54+100)-(root+100))/(54+100)) == 14)
    check('11.3.2', 1, valid(0,12,0) and not valid(11,1,1))
    check('11.3.2', 2, valid(*on[1:]) and 52 <= best and on[0]-52 == 2 <= 3)

    # 12　枚举装法。用原始方案和等值的对偶价格核实 LP，不依赖求解器。
    triples = list(product((0,1), repeat=3))
    light = [x for x in triples if 2*sum(x)<=3]
    check('12.1.1', 1, max(map(sum,light)) == 1 and
          all((sum(x)+sum(y))*h <= 1 for x,y in product(light,repeat=2)))
    split = (1,h,0)
    check('12.1.1', 2, all(sum(x)<=1 for x in light) and sum(split)>1 and 2*sum(split)==3)
    bound = floor(F(3,2))
    check('12.1.2', 1, bound == max(map(sum,light)) == 1 and 2*sum(split)<=3 and sum(split)>bound)
    loads = [x for x in tables if dot(x,(4,4,3,2)) <= 9]
    check('12.1.2', 2, sum((4,4,3)) == 11 and max(sum(x[:3]) for x in loads) == 2
          and (1,0,1,1) in loads and max(map(sum,loads))==3)

    cols = [x for x in triples if 0 < 2*sum(x)<=4]
    singles = [x for x in cols if sum(x)==1]
    pairs = [x for x in cols if sum(x)==2]
    p12, p13 = (1,1,0), (1,0,1)

    def covers(plan, step=1):
        return all(sum(row)*step==1 for row in zip(*plan))

    def vans(options):
        return min((k for k in range(1,4) for plan in combinations(options,k) if covers(plan)), default=None)

    def dual(options, pi):
        return max(dot(p,pi) for p in options)

    check('12.2.1', 1, len(cols)==6 and covers([p12,(0,0,1)]) and vans(cols)==2)
    check('12.2.1', 2, covers(singles) and dual(singles,(1,1,1))==1
          and len(singles)==3 > vans(cols)==2)
    check('12.2.2', 1, 1-dot(p12,(1,1,1)) == -1 and vans(singles+[p12]) == 2)
    start = singles+[p12]
    pi, alt = (h,h,1), (0,1,1)
    check('12.2.2', 2, dual(start,pi)==1 and 1-dot(p13,pi)==-h and dual(start+[p13],alt)==1
          and sum(alt)==sum(pi)==vans(start)==vans(start+[p13])==2)
    halves = (h,h,h)
    check('12.3.1', 1, all(sum(p)==1 for p in combinations(halves,2))
          and 2*sum(halves)==3 and sum(halves)>max(map(sum,light))==1)
    check('12.3.1', 2, dual(cols,pi)==dot(p13,pi)==F(3,2) and p13 not in start)
    lower = sum(halves)
    check('12.3.1', 3, dual(cols,halves)==1 and covers(pairs,h) and len(pairs)*h==lower==F(3,2))
    check('12.3.2', 1, ceil(lower)==vans(cols)==2)
    check('12.3.2', 2, vans(pairs) is None and covers(pairs,h) and vans(pairs+singles[:1])==2)

    # 13　按原表独立复核导出行。计数前保留重复记录，并测试一次性迭代器。
    measured = F('100.000003')
    eps = F('0.000001') + F('0.00000001')*max(abs(measured),100)
    check('13.1.1', 1, measured-100 == F('0.000003') > eps and round(eps,7) == F('0.000002'))
    x = F('0.9999999')
    check('13.1.1', 2, isfinite(x) and min(abs(x-z) for z in (0,1))<=F('0.000001')
          and x*10**7==9999999 and round(x)*10**7-9999999==1)
    required = '甲乙丙'
    eligible = {'甲A','丙B','丙C'}
    check('13.1.2', 1, {j for j in required if not any(a==j for a,m in eligible)} == {'乙'})
    counts = Counter('甲甲')
    check('13.1.2', 2, sum(counts.values())==len('甲乙') and [counts[j] for j in '甲乙']==[2,0])
    eligible.add('乙A')
    neighbors = {m for j,m in eligible if j in '甲乙'}
    check('13.2.1', 1, 2-len(neighbors)==1 and
          not any(all(j+m in eligible for j,m in zip(required,p)) for p in permutations('ABC')))

    raw = {'甲A':(1,1),'甲B':(4,0),'乙A':(4,0),'乙B':(1,1)}
    check('13.2.1', 2, len({m for j,m in ('甲A','乙B')})==2 and sum(raw[e][1] for e in ('甲A','乙B'))==2>1)
    machines = range(3)  # 现场最多两台，电费上限即使完全删去也无解。
    check('13.2.2', 1, max(machines)<3 and not any(n>=3 for n in machines))
    # 五个实数不等式的可行性只须检查两个矛盾组。其余子集在 0、1 中均有见证。
    def possible(rows):
        for x,y,z in triples:
            tests = (x<=0, x>=1, y>=1, z>=1, y+z<=1)
            if all(tests[i] for i in rows):
                return True
        return False

    conflict = set(range(5))
    for i in range(5):
        if not possible(conflict-{i}):
            conflict.remove(i)
    check('13.2.2', 2, conflict=={2,3,4} and not possible(conflict)
          and all(possible(conflict-{i}) for i in conflict) and not possible({0,1}))
    check('13.2.2', 3, min(s for s in range(3) if 2<=1+s)==1)

    def inspect(rows, k, allowed, costs=raw):
        rows = [j+m for j,m in rows]
        allowed = set(allowed)
        if Counter(j for j,m in rows)!=Counter('甲乙') or Counter(m for j,m in rows)!=Counter('AB'):
            return None
        if any(e not in allowed for e in rows) or sum(costs[e][1] for e in rows)>k:
            return None
        return sum(costs[e][0] for e in rows)

    swap = ['甲B','乙A']
    limited = set(raw)-{'乙A'}
    check('13.3.1', 1, raw['乙A'][0]==4 and inspect(swap,1,limited) is None
          and inspect(['甲A','乙B'],1,limited) is None)
    check('13.3.1', 2, inspect(swap,1,raw)==8 != 5)

    def optimum(order, prices, k):
        costs = [inspect(zip(order,p), k, prices, prices) for p in permutations('AB')]
        return min(c for c in costs if c is not None)

    renamed = {j+{'A':'B','B':'A'}[m]:row for (j,m),row in raw.items()}
    check('13.3.2', 1, all(optimum(order,prices,1)==8 for order in ('甲乙','乙甲') for prices in (raw,renamed)))
    check('13.3.2', 2, [optimum('甲乙',raw,k) for k in (1,2)]==[8,2])
    exhausted = zip('甲乙','BA')
    seen = Counter(j for j,m in exhausted)
    check('13.lab', 1, seen==Counter('甲乙') and sum(raw[j+m][0] for j,m in exhausted)==0
          and inspect(zip('甲乙','BA'),1,iter(raw))==8 and inspect(iter(swap),1,iter(limited)) is None)
    check('13.lab', 2, raw[swap[0]][0]==4 and all(inspect(iter(rows),1,raw) is None for rows in
          (swap[:1],swap+swap[:1],['甲B','甲B'],['甲B','乙B'],['甲B','丙A'])))
