# 运筹优化 · 全书思维导图

[打开横向交互导图](https://alan200107.github.io/operations-research-done-right_zh/#map) · [返回全书目录](README.md)

点击三角或标题逐层展开。再展开一条知识点，就能就地查看核心公式、直观理解和应用例子。点击「阅读本节」可核对原文。

<details open>
<summary><strong>运筹优化</strong></summary>

<details>
<summary><strong>第 01 篇　数学规划与连续优化</strong></summary>

<blockquote>

<details>
<summary>第 01 章　从业务问题到数学模型</summary>

[在线阅读](https://alan200107.github.io/operations-research-done-right_zh/#ch01) · [仓库原文](chapters/01.md)

<blockquote>

<details>
<summary>1.1　二元决策变量与指派费用</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch01-s3)

<details>
<summary>1.1.1　工单与机台空位的二元变量</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch01-s4)


<details>
<summary>工单 i 分给空位 j 时 xᵢⱼ＝1，否则为 0</summary>

**核心公式**　$`x_{ij}\in\{0,1\}`$

**直观理解**　每行代表一张工单 i，每列代表一个空位 j。选中格子记 1，未选记 0。

**应用例子**　行对应甲、乙，列对应 A、B。甲用 A、乙用 B 时，两行是 (1, 0)、(0, 1)。改派甲 B、乙 A 后，两行变为 (0, 1)、(1, 0)。

</details>

<details>
<summary>独立时段可拆成空位，跨时段加工需改用排程模型</summary>

**核心公式**　$`e_i=s_i+p_i`$

**直观理解**　连续加工时，开工时刻 s 加上加工时长 p 就是完工时刻 e。每单都能在一个时段内完成、各时段互不牵连，才可按独立空位分配。

**应用例子**　机台按整点划分小时段。一单从 9 点加工 1.5 小时，到 10 点半才结束，不能把 10 点的空位再给另一单。

</details>

</details>

<details>
<summary>1.1.2　允许组合与禁配处理</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch01-s5)


<details>
<summary>令 cᵢⱼ 为指派费用，在允许集合 E 上最小化 ∑ cᵢⱼxᵢⱼ</summary>

**核心公式**　$`\min\sum_{(i,j)\in E}c_{ij}x_{ij}`$

**直观理解**　E 只列合格组合。二元变量 x 选中哪一格，就计入那一格的报价 c。空白要先分清禁用、缺价和免费。

**应用例子**　甲用 B 报价 2 元，乙用 A 也报 2 元。选这两格总价 4 元，没选的乙 B 即便报价 100 元也不收费。

</details>

<details>
<summary>禁配应删变量或令其为零，虚构高价仍允许选中</summary>

**核心公式**　$`(i,j)\notin E\Rightarrow x_{ij}=0`$

**直观理解**　禁配限制能否选择，报价只影响选择的代价。费用再高，若没有别的方案，模型仍会选它。

**应用例子**　两单都只准用 A，每台限一单。若给乙 B 填入 1 万元而仍允许选择，模型会买下这项违规服务。

</details>

</details>

</details>

<details>
<summary>1.2　交付要求与空位容量</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch01-s6)

<details>
<summary>1.2.1　逐单约束交付次数</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch01-s7)


<details>
<summary>按原始订单逐行要求 ∑ⱼ xᵢⱼ＝1</summary>

**核心公式**　$`\sum_{j:(i,j)\in E}x_{ij}=1`$

**直观理解**　按原始工单表逐行核对二元选择量。行和小于 1 表示漏做，大于 1 表示重复加工。

**应用例子**　三台机下，甲的选择 (0, 1, 0) 合格。乙的 (1, 0, 1) 表示同一单交了两次，即使每台机都只接一单也应拒绝。

</details>

<details>
<summary>无合格空位时得到 0＝1，改用 ≤1 会放过漏单</summary>

**核心公式**　$`\sum_{j\in\varnothing}x_{ij}=0`$

**直观理解**　没有合格机台时，该工单的交付次数固定为零。仍要为它建行，让模型暴露冲突。

**应用例子**　甲可用 A，乙无资格边。若只约束行和至多为 1，交甲漏乙就能通过。强制各交一次会立即发现乙无法安排。

</details>

</details>

<details>
<summary>1.2.2　每个空位至多接一单</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch01-s8)


<details>
<summary>每列 ∑ᵢ xᵢⱼ≤1，允许备用空位闲置</summary>

**核心公式**　$`\sum_{i:(i,j)\in E}x_{ij}\le1`$

**直观理解**　列和统计空位 j 上有几张工单。备用空位可以没人用，多个工单却不能同时占它。

**应用例子**　两单分别去 A、B，备用机 C 闲置，列和为 1、1、0。若强制每列为 1，就要求加工三次，与两单各做一次矛盾，模型无解。

</details>

<details>
<summary>工单数不超过空位数是必要条件，资格冲突仍可导致无解</summary>

**核心公式**　$`|I|=\sum_{(i,j)\in E}x_{ij}\le |J|`$

**直观理解**　每张工单独占一个空位，所以工单数不能超过空位数。两者相等时，任何可行分配都得用满所有空位。

**应用例子**　两单两机总量刚好，但甲乙都只准上 A。B 再空也接不了其中任何一单，实际最多交一单。

</details>

</details>

</details>

<details>
<summary>1.3　顺序贪心与全局最优</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch01-s9)

<details>
<summary>1.3.1　局部最低价的贪心反例</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch01-s10)


<details>
<summary>甲先挑最低价会使总价达 101 元，交换后仅需 4 元</summary>

**核心公式**　$`\min(a+d,b+c)`$

**直观理解**　两行报价分别为 (a, b) 和 (c, d)。两单两机全都合格时，比较两条对角线的总价即可。

**应用例子**　报价为 (1, 2) 和 (2, 100) 元。甲抢 A 后总价 1＋100＝101 元，交换后只需 2＋2＝4 元。

</details>

<details>
<summary>两单两机均可配时，优先把 A 给「B 价减 A 价」更大的工单</summary>

**核心公式**　$`\Delta_i=c_{iB}-c_{iA}`$

**直观理解**　把 A 给工单 i，就免去改派 B 的价差 Δ。每台限一单时，差额较大者优先用 A。差额相同则两种分配同价。

**应用例子**　甲改用 B 多花 2−1＝1 元，乙改用 B 多花 100−2＝98 元。把 A 留给乙，净省 98−1＝97 元。

</details>

</details>

<details>
<summary>1.3.2　Python 排列枚举</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch01-s11)


<details>
<summary>依工单顺序枚举互异空位，排除禁配后比较总价</summary>

**核心公式**　$`\min_{\pi}\sum_i c_{i,\pi(i)}`$

**直观理解**　π 按工单顺序给出互不重复的空位。先剔除含禁配的排列，再在剩余排列中找最低价。

**应用例子**　甲用 A、B 分别花 1、2 元，乙用 A 花 2 元，禁用 B。排列 (A, B) 淘汰，剩下的 (B, A) 成本为 4 元。

</details>

<details>
<summary>十单十机最多检查 10! 种排列，适合核对小例</summary>

**核心公式**　$`n!=n(n-1)\cdots1`$

**直观理解**　n 单配 n 台机，第一单有 n 种选法，此后每一步少一个空位。各多一单一机，会把排列数再乘 n＋1。

**应用例子**　全都合格时，10 单有 3 628 800 个排列。增至 11 单就有 39 916 800 个，用穷举核对小例更合适。

</details>

</details>

</details>

<details>
<summary>练习与面试</summary>

- [先做判断 · 重复占用、免费取消与贪心顺序](https://alan200107.github.io/operations-research-done-right_zh/#ch01-s2)
- [动手实验 · 枚举核对禁配、零费用与无解](https://alan200107.github.io/operations-research-done-right_zh/#ch01-s12)
- [课后自测 · 备用空位、取消限额与漏单检查](https://alan200107.github.io/operations-research-done-right_zh/#ch01-s13)
- [面试追问 · 算例价差与车间实际节省](https://alan200107.github.io/operations-research-done-right_zh/#ch01-s14)

</details>

</blockquote>

</details>

<details>
<summary>第 02 章　线性规划的几何与求解</summary>

[在线阅读](https://alan200107.github.io/operations-research-done-right_zh/#ch02) · [仓库原文](chapters/02.md)

<blockquote>

<details>
<summary>2.1　工时分配的线性规划（LP）</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch02-s3)

<details>
<summary>2.1.1　工时的可分性与产出单位</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch02-s4)


<details>
<summary>任务可拆分时，自有工时 x 与外包工时 y 可取非负实数</summary>

**核心公式**　$`(x,y)\in\mathbb R_{\ge0}^2`$

**直观理解**　任务能按任意比例拆分，x、y 就可以有小数。若还按实际工时计费，就能直接用各自的小时单价乘工时。

**应用例子**　两家效率相同，订单需 12 小时。自制 9.5 小时加外包 2.5 小时恰好完成，无需把两项各自向上取整。

</details>

<details>
<summary>外包效率减半时需求改为 x＋0.5y≥12，整班采购须用整数班次</summary>

**核心公式**　$`x+\tfrac12 y\ge12`$

**直观理解**　把自制一小时的产出当作一个单位。若外包效率减半，外包 y 小时只抵半数标准工时。

**应用例子**　自制 10 小时后，还需外包 4 小时。若外包按 3 小时一班整购，至少买 2 班，付 6 小时的钱。

</details>

</details>

<details>
<summary>2.1.2　成本目标与可行域</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch02-s5)


<details>
<summary>外包小时单价为 r，最小化 2x＋ry</summary>

**核心公式**　$`\min_{x,y}(2x+ry)`$

**直观理解**　等效工时中，自制单价为 2 元，外包单价为 r 元。两者都为正时，超产多花钱，先用便宜的工时满足需求。

**应用例子**　自制上限 10 小时，需求 12 小时。外包单价 5 元时，自制 10 小时加外包 2 小时共花 30 元，比全外包省 30 元。

</details>

<details>
<summary>等效率时要求 x＋y≥12、0≤x≤10、y≥0</summary>

**核心公式**　$`0\le x\le10,\quad y\ge12-x`$

**直观理解**　自制 x 小时后，外包量 y 至少补足余下的需求。允许超产时，高于这条边界的点也可行。

**应用例子**　自制 8 小时，最低外包量为 4 小时。外包 5 小时仍可交货，外包 3 小时则短缺 1 小时。

</details>

</details>

</details>

<details>
<summary>2.2　多面体极点与最优面</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch02-s6)

<details>
<summary>2.2.1　极点判据与基本可行解</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch02-s7)


<details>
<summary>极点不能写成两个不同可行点的中点</summary>

**核心公式**　$`z=\tfrac{u+v}{2}\Rightarrow u=v`$

**直观理解**　先确认 z 可行。若任意两个以 z 为中点的可行点 u、v 都只能重合，z 就是极点。

**应用例子**　需求 12 小时，自制上限 10，两种单价均为 2 元。(5, 7) 是可行点 (0, 12) 与 (10, 2) 的中点。它以 24 元达到了最低成本，仍非极点。

</details>

<details>
<summary>多面体的可行点是极点，当且仅当活跃约束法向量张成全空间</summary>

**核心公式**　$`\mathrm{rank}(A_I)=n`$

**直观理解**　在 n 维空间，把可行点处取等号的约束组成集合 I，法向量按行排成矩阵。秩为 n 时，没有能正反两向移动的非零方向。

**应用例子**　工时 (10, 2) 同时满足 x＝10 和 x＋y＝12。法向量 (1, 0) 与 (1, 1) 线性无关，锁定了这个极点。

</details>

<details>
<summary>单纯形法的标准形中，非基变量置零，基变量非负即得基本可行解</summary>

**核心公式**　$`z_B=B^{-1}b\ge0,\quad z_N=0`$

**直观理解**　在标准形 Az＝b、z ≥ 0 中，若 A 行满秩，可选取与行数相同的线性无关列组成基矩阵 B。其余变量置零，再检查基变量的符号。

**应用例子**　在 x＋y−s＝12、x＋u＝10 中令超产 s 和闲置 u 为零，解得自制 10 小时、外包 2 小时。

</details>

</details>

<details>
<summary>2.2.2　最优极点与最优面</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch02-s8)


<details>
<summary>使线性目标达到最小值的全部可行点组成最优面</summary>

**核心公式**　$`F=\{z\in P:c^\top z=p^*\}`$

**直观理解**　设线性成本在多面体 P 上取到最小值 p⁎。把所有成本恰为 p⁎ 的可行点收集起来，就得到最优面 F，可能是一个点、一条边，甚至整个 P。

**应用例子**　若自制和外包都每小时 2 元，需求 12 小时，所有满足 x＋y＝12、0 ≤ x ≤ 10 的分配都只花 24 元。

</details>

<details>
<summary>非空有界多面体上的线性目标至少有一个最优极点</summary>

**核心公式**　$`\min_{z\in P}c^\top z=\min_{v\in V}c^\top v`$

**直观理解**　非空有界多面体 P 的每一点都可由极点集 V 加权平均得到。线性成本的平均值不会低于最便宜的极点。

**应用例子**　总工时固定为 12，自制最多 10 小时，自制和外包每小时分别花 2、5 元。端点 (0, 12)、(10, 2) 各花 60、30 元，线段上没有更低价。

</details>

<details>
<summary>自制和外包单价同为 2 元时，两个最优端点的任意凸组合都最优</summary>

**核心公式**　$`z_t=(1-t)P+tQ,\quad 0\le t\le1`$

**直观理解**　两个可行端点 P、Q 若同为最优，沿线段混合时，工时约束保持可行，线性成本也始终相同。

**应用例子**　取 P＝(0, 12)、Q＝(10, 2)，令 t＝0.3 得 (3, 9)。两种工时都按 2 元计费，混合后仍花 24 元。

</details>

</details>

</details>

<details>
<summary>2.3　求解状态与独立验算</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch02-s9)

<details>
<summary>2.3.1　不可行、目标无界与超时</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch02-s10)


<details>
<summary>允许超产时，外包上限过低可导致不可行，负单价且外包不限量可使成本无下界</summary>

**核心公式**　$`f(0,12+t)=-12-t,\quad t\ge0`$

**直观理解**　不可行意味着没有任何合格方案。若已有可行方案且能沿某方向无限降费，才是最小化目标无界。

**应用例子**　需求 12，自制最多 10，外包最多 1 就交不齐。改为外包不限量且每小时计 −1 元，全部外包后再多买 t 小时，账面成本还会继续降。

</details>

<details>
<summary>超时只说明触发了时限，还要检查是否有可行解</summary>

**核心公式**　$`p^*\le c^\top\hat z`$

**直观理解**　超时返回的候选方案必须先通过原始约束检查，其成本才是最低成本的上界。没有候选也不能断言无解。

**应用例子**　限时只找到自制 9、外包 3 小时的合格方案，按 2 元和 5 元计共 33 元。能承诺花费不超 33 元，但还没证实它最便宜。

</details>

</details>

<details>
<summary>2.3.2　linprog 的约束方向与残差</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch02-s11)


<details>
<summary>需求下限须改写为 −x−y≤−12</summary>

**核心公式**　$`x+y\ge12\iff -x-y\le-12`$

**直观理解**　求解接口接收上界时，把需求式两边同乘负一，系数与右端一起变号，不等号也要反向。

**应用例子**　用零工时试录入。正确的约束要求 0 ≤ −12，零工时无法通过。若误写为 x＋y ≤ 12，就会放过零交付。

</details>

<details>
<summary>按原订单复算交货余量、闲置容量和费用，容差随单位调整</summary>

**核心公式**　$`s=x+y-12,\quad u=10-x`$

**直观理解**　从原始订单计算交货余量 s 和闲置工时 u，连同 x、y 检查是否在容差内非负。换算单位时，余量与绝对容差一起换算。

**应用例子**　自制 9、外包 4 小时，需求 12，自制上限 10。交货余量和闲置各 1 小时，即各 60 分钟。按每小时 2、5 元计，总价 38 元。

</details>

</details>

</details>

<details>
<summary>练习与面试</summary>

- [先做判断 · 可行域无界、凸组合与活跃约束](https://alan200107.github.io/operations-research-done-right_zh/#ch02-s2)
- [动手实验 · 外包单价对最优工时和求解状态的影响](https://alan200107.github.io/operations-research-done-right_zh/#ch02-s12)
- [课后自测 · 需求变化、无极点的可行域与约束写反](https://alan200107.github.io/operations-research-done-right_zh/#ch02-s13)
- [面试追问 · 成本相同时怎样选择次级目标](https://alan200107.github.io/operations-research-done-right_zh/#ch02-s14)

</details>

</blockquote>

</details>

<details>
<summary>第 03 章　对偶理论与最优性证书</summary>

[在线阅读](https://alan200107.github.io/operations-research-done-right_zh/#ch03) · [仓库原文](chapters/03.md)

<blockquote>

<details>
<summary>3.1　从原始约束构造对偶下界</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch03-s3)

<details>
<summary>3.1.1　同向不等式的非负加权</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch03-s4)


<details>
<summary>将容量上限改写为 −x≥−10，与需求 x＋y≥12 同向</summary>

**核心公式**　$`x\le10\iff -x\ge-10`$

**直观理解**　容量给自制工时 x 设上限。把它改写为下界形式，就能与需求约束用非负权重相加。

**应用例子**　最多自制 10 小时，每小时比外包省 3 元。把 −x ≥ −10 乘 3 得 −3x ≥ −30，总共最多抵扣 30 元。

</details>

<details>
<summary>需求乘 5、容量乘 3 再相加，得到成本下界 2x＋5y≥30</summary>

**核心公式**　$`2x+5y=5(x+y)-3x`$

**直观理解**　先按全外包价格算全部工时，再扣掉自制工时的折价。总量有下限，能扣的折价有上限。

**应用例子**　订单至少 12 小时，外包每小时 5 元。即使 10 小时自制都省足 3 元，仍至少要花 5×12−3×10＝30 元。

</details>

</details>

<details>
<summary>3.1.2　弱对偶与下界最大化</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch03-s5)


<details>
<summary>需求和容量权重 λ、μ 非负，满足 λ−μ≤2、λ≤5</summary>

**核心公式**　$`\lambda-\mu\le2,\quad\lambda\le5`$

**直观理解**　自制和外包工时均非负。给需求行 (1, 1) 和容量行 (−1, 0) 加权时，两列系数分别不得超过单价 2、5。

**应用例子**　取 λ＝4、μ＝2，自制列系数 2，外包列系数 4，都合格。若仅将 μ 降至 1，自制列就升至 3，超过单价 2。

</details>

<details>
<summary>可行权重给出成本下界 12λ−10μ，对偶问题最大化这个下界</summary>

**核心公式**　$`\max(12\lambda-10\mu)`$

**直观理解**　需求和容量权重 λ、μ 非负，且 λ−μ ≤ 2、λ ≤ 5。加权右端不会超过任一可行方案的成本，下界越高，能排除的低报价越多。

**应用例子**　需求 12、自制上限 10。权重 (2, 0) 只能保证至少花 24 元，换成 (5, 3) 能把保底成本提高到 30 元。

</details>

<details>
<summary>原变量可自由取值时，对应的对偶约束须取等号</summary>

**核心公式**　$`(A^\top w)_j=c_j`$

**直观理解**　变量 j 可正可负时，若用行权重 w 得出的第 j 列系数与单价不等，选一个符号就能颠倒比较。相等才能兼顾两种方向。

**应用例子**　净调拨量可为负。若按系数 1 估价，实际系数为 2，调拨量取 −3 时估价 −3 高于实际 −6，无法充当下界。

</details>

</details>

</details>

<details>
<summary>3.2　强对偶与互补松弛</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch03-s6)

<details>
<summary>3.2.1　线性规划强对偶的前提</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch03-s7)


<details>
<summary>原问题最小化 cᵀz，满足 Az≥b、z≥0</summary>

**核心公式**　$`\min_{z\ge0,\ Az\ge b}c^\top z`$

**直观理解**　z 列出各项资源用量，c 是单位成本。每行系数把用量换成可核对的数量，再与右端 b 比较。

**应用例子**　以自制和外包工时为两列，需求行 (1, 1) 的右端为 12，容量行 (−1, 0) 的右端为 −10。工时 (10, 2) 同时取等。

</details>

<details>
<summary>对偶最大化 bᵀw，满足 Aᵀw≤c、w≥0</summary>

**核心公式**　$`\max_{w\ge0,\ A^\top w\le c}b^\top w`$

**直观理解**　原问题最小化成本，要求 Az ≥ b、z ≥ 0。给每行一个非负权重，每列检验加权系数不超过单价，才可用加权右端作下界。

**应用例子**　需求与容量两行分别乘 5、3，得到工时系数 (2, 5)，恰与单价一致。右端合计 12×5−10×3＝30 元。

</details>

<details>
<summary>有限维 LP 可行且最优值有限时，双方取到同一最优值。整数限制可能造成差距</summary>

**核心公式**　$`p^*_{\mathrm{LP}}=d^*_{\mathrm{LP}}`$

**直观理解**　线性规划的最佳对偶下界能达到有限的最低成本。要求变量取整数后，连续松弛的对偶仍给下界，未必再能取到整数最优值。

**应用例子**　每班产 2 件，至少要 3 件。最少班数的连续解为 1.5。每件权重最多为 1/2，给出同样的下界 1.5。按整班排则至少需 2 班。

</details>

</details>

<details>
<summary>3.2.2　从对偶间隙推导互补松弛</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch03-s8)


<details>
<summary>两侧可行时，价差是变量与对应松弛量的非负乘积之和</summary>

**核心公式**　$`U-L=w^\top s+z^\top r`$

**直观理解**　两侧可行时，成本 U 减下界 L，恰为行权重 w 乘原约束余量 s 与用量 z 乘对偶列余量 r 的总和。各项都非负。

**应用例子**　需求 12、自制上限 10。自制 9、外包 3，按单价 2、5 计花 33 元。权重 (5, 3) 给出下界 30 元，唯一正项为闲置 1 小时乘容量权重 3。

</details>

<details>
<summary>原始和对偶都最优时，正乘子对应的约束必取等号，取等号却未必有正乘子</summary>

**核心公式**　$`\mu(10-x)=0`$

**直观理解**　最优时，容量权重 μ 和闲置工时不可能同时为正。即使没有闲置，扩容也未必还能省钱。

**应用例子**　需求和自制上限同为 10，自制单价 2、外包单价 5。自制满 10 小时，取权重 (2, 0) 也能证实 20 元最优，容量权重仍为零。

</details>

<details>
<summary>两侧可行且所有互补乘积为零，足以证明双方最优</summary>

**核心公式**　$`w^\top s=z^\top r=0`$

**直观理解**　原约束余量为 s，对偶列余量为 r。查过可行性后，若正权重 w 对应的行、正用量 z 对应的列均取等号，价差便为零。

**应用例子**　需求 12、自制上限 10。自制 10、外包 2 都为正，令外包列 λ＝5、自制列 λ−μ＝2，得 μ＝3。两行也取等，故 30 元最优。

</details>

</details>

</details>

<details>
<summary>3.3　最优性证书与误差界</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch03-s9)

<details>
<summary>3.3.1　原始可行性与对偶可行性</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch03-s10)


<details>
<summary>工时查非负、需求和容量，价格查非负及每一列的系数限制</summary>

**核心公式**　$`Az\ge b,\quad A^\top w\le c`$

**直观理解**　工时 z 与权重 w 均须非负。先逐行核对需求与容量，再逐列检查加权系数有无超过实际单价。

**应用例子**　自制 9、外包 3 合计 12，未超自制上限 10。权重 (4, 2) 给出的列系数是 2 和 4，不超过单价 2 和 5，两侧均通过。

</details>

<details>
<summary>任一侧不可行时，金额相等也无法证明最优</summary>

**核心公式**　$`c^\top z=b^\top w`$

**直观理解**　同值是证书的一步。若工时不可能执行，或某列权重违反限制，算出的金额就不能夹住最优值。

**应用例子**　自制 15 小时按单价 2 算得 30 元，却超过 10 小时的自制上限。需求 12 时，权重 (10, 9) 算得 12×10−10×9＝30，外包列 10 却超单价 5。

</details>

</details>

<details>
<summary>3.3.2　同值证优与剩余价差</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch03-s11)


<details>
<summary>通过可行性检查后，对偶下界 L≤最低成本≤方案成本 U</summary>

**核心公式**　$`L\le p^*\le U`$

**直观理解**　可行报价给出成本底线 L，可执行方案给出成本上限 U。真正最低成本只能落在两者之间。

**应用例子**　需求 12、自制上限 10。自制 9、外包 3，按单价 2、5 计花 33 元。权重 (5, 3) 证得下界 30 元，继续优化最多还能省 3 元。

</details>

<details>
<summary>两侧可行时，U＝L 即证最优。正的价差 U−L 仅给出多花金额的上界</summary>

**核心公式**　$`0\le U-p^*\le U-L`$

**直观理解**　用可行成本 U 减去下界 L，得到成本还能下降多少的上界。有时方案已经最优，只是手中的下界太松。

**应用例子**　需求 12，自制上限 10。自制 10、外包 2 按单价 2、5 计花 30 元。权重 (2, 0) 给出下界 24 元，换成 (5, 3) 即证优。

</details>

<details>
<summary>验证具体同值证书只需弱对偶，浮点近似相等须报告残差</summary>

**核心公式**　$`L=U\Rightarrow p^*=U`$

**直观理解**　只要精确核实两侧可行，弱对偶就能用同值证明最优。浮点舍入可能掩盖微量缺口。

**应用例子**　自制 10、外包 1.99999999 小时，按单价 2、5 计，费用四舍五入为 30.00 元。离 12 小时还差 10⁻⁸ 小时，不能据此声称精确可行。

</details>

</details>

</details>

<details>
<summary>练习与面试</summary>

- [先做判断 · 上下界与活跃约束的价格](https://alan200107.github.io/operations-research-done-right_zh/#ch03-s2)
- [动手实验 · 用精确分数核验工时与对偶价格](https://alan200107.github.io/operations-research-done-right_zh/#ch03-s12)
- [课后自测 · 需求变化、同价方案与漏检对偶约束](https://alan200107.github.io/operations-research-done-right_zh/#ch03-s13)
- [面试追问 · 跨求解器复核最优性证书](https://alan200107.github.io/operations-research-done-right_zh/#ch03-s14)

</details>

</blockquote>

</details>

<details>
<summary>第 04 章　影子价格与敏感性分析</summary>

[在线阅读](https://alan200107.github.io/operations-research-done-right_zh/#ch04) · [仓库原文](chapters/04.md)

<blockquote>

<details>
<summary>4.1　容量扰动与最优值函数</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch04-s3)

<details>
<summary>4.1.1　只改变容量约束的右端项</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch04-s4)


<details>
<summary>自有工时 x 的上限为 b≥0，增容不要求用满</summary>

**核心公式**　$`0\le x\le b`$

**直观理解**　容量 b 只规定最多可用多少自制工时 x。提高上限后，原有安排仍然可选，多出的机时允许闲置。

**应用例子**　订单需 12 小时，自制每小时 2 元，外包每小时 5 元。即使可开机 15 小时，也只需自制 12 小时，余下 3 小时闲置。

</details>

<details>
<summary>工时可分且等效时，最大替换量取决于外包量和空闲机时</summary>

**核心公式**　$`\delta=\min(y,b-x)`$

**直观理解**　外包量 y 与空闲机时 b−x 中较小者就是最大替换量 δ。自制和外包单价为 2、5 元时，每换回一小时就省 3 元，交货量不变。

**应用例子**　自制上限 10，原自制 8、外包 4。最多可换回 2 小时，按每小时 5 元改为 2 元，成本从 36 降到 30 元。

</details>

</details>

<details>
<summary>4.1.2　最低运行成本的分段表达</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch04-s5)


<details>
<summary>需求为 12 小时时，最优自有工时为 min(b,12)</summary>

**核心公式**　$`x^*(b)=\min(b,12)`$

**直观理解**　自制和外包单价分别为 2、5 元。工时可分且等效，自制更便宜，超产又要多花钱，所以在容量 b 和需求中取较小值。

**应用例子**　自有容量为 7 小时时，自制 7、外包 5。容量升到 14 小时时，自制 12、外包 0，闲置 2 小时。

</details>

<details>
<summary>最低运行成本 V(b)＝max(60−3b,24)</summary>

**核心公式**　$`V(b)=\max(60-3b,24)`$

**直观理解**　需求 12 小时，自制每小时 2 元，外包 5 元。全外包花 60 元，自制最多抵扣 3b 元。即使全按自制算也要 24 元，两个下界取高者恰可达。

**应用例子**　容量 8 小时时，两条下界为 36、24 元，最低花 36 元。容量 13 小时时，下界为 21、24 元，最低花 24 元。

</details>

</details>

</details>

<details>
<summary>4.2　影子价格与适用范围</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch04-s6)

<details>
<summary>4.2.1　边际节省与扩容收益上界</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch04-s7)


<details>
<summary>同一线性段内，每增一小时节省额为成本斜率的相反数</summary>

**核心公式**　$`V(b)-V(b+1)=-V'(b)`$

**直观理解**　设 V 是容量 b 下的最低运行费。若 V 在 b 处可导，且从 b 到 b＋1 都在同一线性段，增加一小时的价值就等于这一段的降幅。

**应用例子**　需求 12，自制和外包单价为 2、5 元。容量从 10 升到 11 小时，成本从 30 降到 27 元，影子价格为每小时 3 元。从 13 升到 14 则没有节省。

</details>

<details>
<summary>只增容 Δ 时，原最优容量乘子 μ 给出节省上界 μΔ</summary>

**核心公式**　$`V(b)-V(b+\Delta)\le\mu\Delta`$

**直观理解**　只放宽容量上限 b，原最优对偶价格仍可行。用原价格算出的新成本下界比原最低成本少 μΔ，因此实际节省不会超过 μΔ。

**应用例子**　需求 12 小时，从 10 增购至 15 小时。原乘子为 3，节省上界为 15 元。实际只能替代 2 小时外包，每小时省 3 元，共省 6 元。

</details>

</details>

<details>
<summary>4.2.2　折点的单侧导数与多重乘子</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch04-s8)


<details>
<summary>容量为 12 时成本左导数为 −3，右导数为 0</summary>

**核心公式**　$`V'_-(12)=-3,\quad V'_+(12)=0`$

**直观理解**　需求 12 小时，自制每小时 2 元，外包 5 元。容量恰够时，减少机时要重新外包，增加机时却找不到可替代的订单。

**应用例子**　容量 12 小时，成本 24 元。少半小时升至 25.5 元，多半小时仍为 24 元，无法用同一斜率描述两边。

</details>

<details>
<summary>需求与容量同为 12 时，最优容量乘子可取 [0, 3] 内任意值</summary>

**核心公式**　$`\lambda=2+\mu,\quad 0\le\mu\le3`$

**直观理解**　需求权重 λ 与容量权重 μ 都非负。只要两者之差等于自制单价 2，且 λ 不超过外包单价 5，就能给出同一个最优下界。

**应用例子**　权重 (2, 0)、(4, 2)、(5, 3) 都给出 24 元。即使软件返回容量乘子 2，也不能据此认定增购一小时会省 2 元。

</details>

</details>

</details>

<details>
<summary>4.3　扩容计费与采购决策</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch04-s9)

<details>
<summary>4.3.1　分段线性加班费与档位顺序</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch04-s10)


<details>
<summary>同效工时分档计费，后档更贵时最优解会先用便宜档</summary>

**核心公式**　$`F(q)=\min(q,1)+4\max(q-1,0)`$

**直观理解**　额外买 q 小时容量，最多买 5 小时，可按比例计费。首小时加收 1 元，超出部分每小时加收 4 元。两档同效，先用便宜档最省。

**应用例子**　需求 12，已有容量 10，每替代一小时外包省 3 元。买 1 小时净省 2 元，买 2 小时净省 6−5＝1 元。再买只有开销，故买 1 小时。

</details>

<details>
<summary>若后档打折，仅分档设置上限可能允许跳档购买</summary>

**核心公式**　$`q_2>0\Rightarrow q_1=1`$

**直观理解**　两档各限 1 小时，购买量分别为 q₁、q₂。合同要求首档用完才可买第二档。若第二档更便宜，模型还须明确限制购买顺序。

**应用例子**　原成本 30 元，每小时扩容省 3 元，首档收 6 元，次档 1 元。跳档模型单买次档，误报 28 元。按合同买一小时总成本为 33 元，两小时为 31 元，应不买。

</details>

</details>

<details>
<summary>4.3.2　整批扩容的增量成本</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch04-s11)


<details>
<summary>总成本增量等于扩容费减去运行费节省额</summary>

**核心公式**　$`\Delta C=K+V(b+q)-V(b)`$

**直观理解**　整批购买 q 小时要付固定报价 K。把买后的总账减去买前的运行费，差额为负才真正省钱。

**应用例子**　容量从 10 买到 15 小时，运行费从 30 降到 24 元。若整包报价 9 元，买后共花 33 元，反而多花 3 元。

</details>

<details>
<summary>容量从 10 增至 15 小时只能替代 2 小时外包，共省 6 元</summary>

**核心公式**　$`K_{\max}=V(10)-V(15)`$

**直观理解**　最高可接受总价等于实际能省下的运行费。均摊报价时要把买下但用不到的机时也算进去。

**应用例子**　需求 12 小时，只能替换 2 小时外包，每小时省 3 元。整包 5 小时最多值 6 元，平均每小时最多付 1.2 元。

</details>

</details>

</details>

<details>
<summary>练习与面试</summary>

- [先做判断 · 扩容、满载与订单量对成本的影响](https://alan200107.github.io/operations-research-done-right_zh/#ch04-s2)
- [动手实验 · 跨折点的成本变化与采购报价](https://alan200107.github.io/operations-research-done-right_zh/#ch04-s12)
- [课后自测 · 需求变化、折点报价与跳档错误](https://alan200107.github.io/operations-research-done-right_zh/#ch04-s13)
- [面试追问 · 影子价格与扩容合同的复核](https://alan200107.github.io/operations-research-done-right_zh/#ch04-s14)

</details>

</blockquote>

</details>

<details>
<summary>第 05 章　凸优化、KKT 条件与二次规划</summary>

[在线阅读](https://alan200107.github.io/operations-research-done-right_zh/#ch05) · [仓库原文](chapters/05.md)

<blockquote>

<details>
<summary>5.1　凸性判据与全局最优性</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch05-s3)

<details>
<summary>5.1.1　线段、切平面与凸性</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch05-s4)


<details>
<summary>凸集包含任意两点间的线段，凸函数在该线段上不高于两端函数值的连线</summary>

**核心公式**　$`f(z_t)\le(1-t)f(x)+tf(y)`$

**直观理解**　混合比例 t 取 0 到 1。给方案 x、y 的权重分别是 1−t 和 t，所得方案记作 zₜ。凸集保证混合仍可行，凸目标保证代价不超过加权平均。

**应用例子**　产量可在 0 到 4 间任选，成本为产量的平方。把 0 和 4 各取一半得到 2，成本为 4，低于两端成本的平均数 8。

</details>

<details>
<summary>凸集上凸函数的局部极小点必为全局极小点，严格凸时至多有一个</summary>

**核心公式**　$`f(y)<f(x)\Rightarrow f(z_t)<f(x)`$

**直观理解**　若 y 比 x 好，从 x 向 y 走任意比例 0＜t≤1 到 zₜ 都能改善。严格凸还排除了两个不同最优点，但不保证最优点存在。

**应用例子**　在 [0, 4] 内最小化 (x−2)²。从 1 往 2 走十分之一，成本由 1 降至 0.81。唯一最优点为 2。

</details>

<details>
<summary>开凸域上的可微函数凸，当且仅当每个切平面都给出全局下界</summary>

**核心公式**　$`f(y)\ge f(x)+\nabla f(x)^\top(y-x)`$

**直观理解**　在 x 处用当前斜率外推成本。可微凸函数的实际值始终不低于这个线性估计，可用它建立全局下界。

**应用例子**　成本为产量的平方。在产量 2 处，成本 4、斜率 4。外推到产量 3 得下界 8，实际成本为 9。

</details>

</details>

<details>
<summary>5.1.2　Hessian 与组合方差</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch05-s5)


<details>
<summary>开凸域上二阶连续可微函数凸，当且仅当 Hessian 处处半正定</summary>

**核心公式**　$`d^\top\nabla^2 f(x)d\ge0`$

**直观理解**　取任意方向 d 沿直线走，二阶导数都非负，说明每条截线的斜率都不下降。在开凸域内须逐点成立。

**应用例子**　两项资产的目标为 (a²＋4b²)/2。把 A 换成 B 的方向是 (−1, 1)，沿线曲率为 1＋4＝5，风险曲线向上弯。

</details>

<details>
<summary>开凸域上 Hessian 处处正定可推出严格凸。x⁴ 在零点二阶导为零，仍严格凸</summary>

**核心公式**　$`f(x)=x^4,\quad f''(x)=12x^2`$

**直观理解**　二阶导数处处为正足以保证严格凸。若只在孤立点为零，仍可检查一阶导数是否严格递增。

**应用例子**　偏差罚款取偏差的四次方。零偏差处曲率为零，但斜率 4x³ 在整条实线上严格递增，所以罚款函数仍严格凸。

</details>

<details>
<summary>组合目标 wᵀΣw/2 的 Hessian 为 Σ，因 dᵀΣd 是方差，故 Σ 半正定</summary>

**核心公式**　$`d^\top\Sigma d=\mathrm{Var}(d^\top R)`$

**直观理解**　随机收益向量 R 具有有限二阶矩，协方差矩阵记为 Σ。任意方向 d 上的曲率等于线性组合收益的方差，不会为负。

**应用例子**　两项资产不相关，方差为 1 和 4。各取一半后，组合方差为 0.5²×1＋0.5²×4＝1.25，目标值为 0.625。

</details>

</details>

</details>

<details>
<summary>5.2　拉格朗日对偶与 KKT 条件</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch05-s6)

<details>
<summary>5.2.1　对偶下界与 KKT 四项条件</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch05-s7)


<details>
<summary>最小化时，对 ≤ 0 约束取非负乘子，等式乘子自由。拉格朗日函数下确界给出下界</summary>

**核心公式**　$`q(\lambda,\nu)=\inf_x L(x,\lambda,\nu)`$

**直观理解**　在目标上加约束的加权和得到 L。可行点处，不等式项因权重 λ 非负而非正，等式项对任意权重 ν 都为零。再对 x 取下确界得到 q。

**应用例子**　最小化 x² 且 x ≥ 1。给 1−x 配乘子 2，得到 x²＋2(1−x)＝(x−1)²＋1，故任何可行成本至少为 1。

</details>

<details>
<summary>KKT 条件包括原始可行、对偶可行、驻点和互补松弛</summary>

**核心公式**　$`\nabla_x L=0,\quad\lambda_i g_i=0`$

**直观理解**　最小化时，先查原约束和各不等式 gᵢ ≤ 0 的乘子 λᵢ ≥ 0。再查拉格朗日函数对原变量的梯度为零，且每个有余量的不等式乘子为零。

**应用例子**　最小化 x² 且 2−x ≤ 0。取 x＝2、乘子 4，满足约束和符号要求，梯度 2×2−4＝0，互补乘积 4×0＝0。

</details>

<details>
<summary>目标与不等式约束凸且可微、等式仿射时，满足 KKT 条件即可证优</summary>

**核心公式**　$`q(\lambda,\nu)=L(x,\lambda,\nu)=f(x)`$

**直观理解**　最小化时，原始可行且乘子符号正确。拉格朗日函数 L 为凸函数，驻点使它达到下确界 q，互补松弛使 q 等于目标值。

**应用例子**　最小化 (x−3)²，要求 x ≤ 1。乘子 4 使拉格朗日函数化为 (x−1)²＋4，在可行点 1 达到下界 4。

</details>

</details>

<details>
<summary>5.2.2　Slater 条件与乘子存在性</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch05-s8)


<details>
<summary>严格可行点满足全部等式，且使每个不等式都严格成立</summary>

**核心公式**　$`A\bar x=c,\quad g_i(\bar x)<0`$

**直观理解**　等式要精确满足，同时给每条不等式都留出余量。只需找到一个这样的点，无须先求最优解。

**应用例子**　两项期望收益为 2 和 6，门槛 4。取权重 (0.4, 0.6)，两项都为正、和为 1，组合期望收益 4.4 严格超过门槛。

</details>

<details>
<summary>凸可微问题满足 Slater 条件且取到有限最优值时，强对偶成立，最优点有乘子</summary>

**核心公式**　$`p^*=d^*=\max_{\lambda\ge0,\nu}q`$

**直观理解**　目标和不等式函数在全空间凸且可微，等式为仿射。若有严格可行点并取到有限最小值，总有乘子使对偶下界 q 达到该值，乘子未必唯一。

**应用例子**　最小化 x² 且 x ≥ 1，取 x＝2 可知严格可行。最优点 x＝1 配乘子 2 后，对偶下界和原目标都是 1。

</details>

<details>
<summary>最小化 x 且 x²≤0，唯一可行点虽最优却无满足驻点条件的乘子</summary>

**核心公式**　$`1+2\lambda x=0`$

**直观理解**　约束 x² ≤ 0 在唯一可行点的梯度恰为零，无论乘子多大，都无法抵消线性目标的斜率 1。

**应用例子**　最小化 x 时，若把同一可行集改写成等式 x＝0，就能取等式乘子 −1，使驻点式 1−1＝0。

</details>

</details>

</details>

<details>
<summary>5.3　均值与方差的组合优化</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch05-s9)

<details>
<summary>5.3.1　均值–方差模型与凸二次规划（QP）</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch05-s10)


<details>
<summary>在期望收益 μᵀw≥r、权重非负且和为 1 下最小化 wᵀΣw/2</summary>

**核心公式**　$`\min_w\ \tfrac12w^\top\Sigma w`$

**直观理解**　在权重非负、和为 1 且期望收益达标的组合中，找方差最小的一个。取一半方便求导，不改变最优权重。

**应用例子**　两项资产期望收益 2、6，方差 1、4，互不相关。门槛为 4 时各投一半达标，目标为 0.625，低于全投 B 的 2。

</details>

<details>
<summary>禁止卖空且全额投资时，收益门槛给出 B 的最低占比</summary>

**核心公式**　$`\max(0,\tfrac{r-2}{4})\le b\le1`$

**直观理解**　A、B 的期望收益分别为 2、6。B 占 b，A 就占 1−b。组合的期望收益是 2＋4b，它要达到门槛 r，且两项权重均须非负。

**应用例子**　要求期望收益至少 5，就须给 B 至少 75%。若 B 只占 60%，组合期望收益为 4.4，差 0.6 个百分点。

</details>

<details>
<summary>原例协方差正定，门槛 r≤6 时解唯一，超过 6 则不可行</summary>

**核心公式**　$`b^*=\max(0.2,\tfrac{r-2}{4}),\quad r\le6`$

**直观理解**　B 占 b，A 占 1−b，均非负。期望收益为 2＋4b，方差为 (1−b)²＋4b²。取 b＝0.2 方差最小。若门槛高于 2.8 且可行，取可行区间左端。

**应用例子**　门槛 2 时 B 占 20% 唯一最优。门槛 6 时只能全投 B。门槛 6.1 时，即使全投 B 也无法满足。

</details>

</details>

<details>
<summary>5.3.2　收益门槛乘子与边际成本</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch05-s11)


<details>
<summary>当 2.8＜r＜6，最优权重 b＝(r−2)/4，乘子 λ＝(5b−1)/4</summary>

**核心公式**　$`\lambda=\frac{5b-1}{4}`$

**直观理解**　给门槛约束 r−2a−6b ≤ 0 配乘子 λ。沿预算线 a＝1−b，目标 (a²＋4b²)/2 对 b 的导数为 5b−1。两项权重都为正时，驻点要求它等于 4λ。

**应用例子**　门槛为 4 时，B 至少占 (4−2)/4＝0.5。最优时恰取一半，对应的收益约束乘子为 (5×0.5−1)/4＝0.375。

</details>

<details>
<summary>可导处，收益门槛乘子 λ 衡量最小方差的一半对门槛的变化率，最小方差的导数为 2λ</summary>

**核心公式**　$`\frac{d\sigma_*^2}{dr}=2\lambda`$

**直观理解**　沿预算线，目标为方差 ((1−b)²＋4b²) 的一半。门槛 r 在 2.8 与 6 之间时，B 占 (r−2)/4，方差对 r 的导数为 2λ。r＝6 时不能向右外推。

**应用例子**　门槛 4 处，乘子为 0.375。门槛上调 0.01 个百分点，最小方差的一阶增量为 2×0.375×0.01＝0.0075，实际增量为 0.00753125。

</details>

</details>

</details>

<details>
<summary>练习与面试</summary>

- [先做判断 · 局部最优、最小值存在性与门槛价格](https://alan200107.github.io/operations-research-done-right_zh/#ch05-s2)

<details>
<summary>动手实验 · 有效前沿、奇异协方差与唯一性</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch05-s12)


<details>
<summary>协方差半正定（PSD）保证目标凸，唯一性还取决于可行域</summary>

**核心公式**　$`d^\top\Sigma d=(v_2-v_1)^2`$

**直观理解**　秩一协方差为 vvᵀ。取方差的一半为目标，沿预算线方向 d＝(−1, 1) 的曲率为载荷差的平方。若可行集只剩一个点，曲率为零也能唯一。

**应用例子**　两项期望收益 2、6，门槛 4，禁止卖空且全额投资，B 可占 50% 到 100%。若载荷 v＝(1, 1)，换仓曲率为零，所有这些组合的目标都等于 0.5。

</details>

<details>
<summary>协方差奇异时目标也可能沿预算线严格凸，另加 ridge 惩罚会改变目标</summary>

**核心公式**　$`f_\rho(w)=f(w)+\tfrac\rho2\|w\|^2`$

**直观理解**　秩一协方差为 vvᵀ，目标取方差的一半。载荷 (1, 2) 对应的预算线曲率为 1。B 至少占一半时，均分唯一最优，目标为 9/8。

**应用例子**　换成载荷 (1, 1) 后，均分和全投 B 的目标都是 0.5。加 ρ＝0.2 的岭惩罚后分别变为 0.55 和 0.60，均分才成为唯一最优。

</details>

<details>
<summary>有效前沿上的组合无法在不增加风险的同时提高期望收益</summary>

**核心公式**　$`\mu'>\mu\Rightarrow\sigma'>\sigma`$

**直观理解**　设有效组合的期望收益和标准差为 μ、σ。其他可行组合若收益更高，风险必更大。若有同收益而风险更低的组合，原组合也不在前沿上。

**应用例子**　两项期望收益是 2、6，共同波动载荷均为 1。均分和全投 B 的标准差都是 1，期望收益却分别为 4 和 6，所以均分不在有效前沿上。

</details>

</details>

- [课后自测 · 边界乘子、可行方向与最优性误差界](https://alan200107.github.io/operations-research-done-right_zh/#ch05-s13)
- [面试追问 · KKT 检验与样本外收益能否达标](https://alan200107.github.io/operations-research-done-right_zh/#ch05-s14)

</details>

</blockquote>

</details>

</blockquote>

</details>

<details>
<summary><strong>第 02 篇　组合优化与网络结构</strong></summary>

<blockquote>

<details>
<summary>第 06 章　二分匹配与最小费用指派</summary>

[在线阅读](https://alan200107.github.io/operations-research-done-right_zh/#ch06) · [仓库原文](chapters/06.md)

<blockquote>

<details>
<summary>6.1　二分匹配的可行性条件</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch06-s3)

<details>
<summary>6.1.1　资格图、完美匹配与增广路</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch06-s4)


<details>
<summary>匹配选取端点互不重复的资格边，完美匹配须覆盖两侧所有点</summary>

**核心公式**　$`\deg_M(v)\le1`$

**直观理解**　匹配 M 里，每个工单或机台节点 v 至多连一条选中的边。只有两侧每个节点都恰好连一条，才是完美匹配。

**应用例子**　甲用 A、乙用 B、C 闲置。两单都已安排，三台机器却只覆盖两台，因此这是覆盖所有工单的匹配，尚未覆盖两侧。

</details>

<details>
<summary>沿两端未匹配的交替路翻转选边状态，匹配增加一条边</summary>

**核心公式**　$`M'=M\triangle E(P)`$

**直观理解**　增广路 P 上未选边和已选边交替出现。把路径上的边逐一翻转，两个空闲端点都得到匹配，中间节点各换一次搭档，净增一条匹配边。

**应用例子**　甲能用 A、B，乙只会用 A。甲已占 A 时，沿乙 → A → 甲 → B 调换，得到乙 A、甲 B，已排数从 1 增至 2。

</details>

</details>

<details>
<summary>6.1.2　Hall 定理与缺额集合</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch06-s5)


<details>
<summary>N(S) 是工单集合 S 的所有合格机台的并集</summary>

**核心公式**　$`N(S)=\bigcup_{i\in S}N(i)`$

**直观理解**　把集合 S 内各工单的合格机台清单合并并去重。同一台机即使有多张资格证，也只提供一个空位。

**应用例子**　甲能用 A、B，乙能用 B、C。两张清单共有 4 条资格记录，但并集只有 A、B、C 共 3 台。

</details>

<details>
<summary>能覆盖所有工单，当且仅当每个工单子集 S 都满足 |N(S)|≥|S|</summary>

**核心公式**　$`|N(S)|\ge|S|,\quad\forall S\subseteq I`$

**直观理解**　每组工单都要能找到至少同样多的合格机台。只考虑一机一单与资格时，所有子集都通过就保证可排。

**应用例子**　甲能上 A、B，乙只能上 A。两组单元素集合分别有 2、1 台，两单合并有 2 台，均通过。可排甲 B、乙 A。

</details>

<details>
<summary>若有缺额，至少 |S|−|N(S)| 张工单无法安排</summary>

**核心公式**　$`|S|-|N(S)|>0`$

**直观理解**　组内工单数超过可用机台数，差额就是落单数的下界。组内更小的子集也可能有更大缺额。

**应用例子**　4 单各自都能且只能用 A、B，最多同时安排 2 单，至少有 2 单落下。再增加一台未获认证的机器也没有帮助。

</details>

</details>

</details>

<details>
<summary>6.2　最小费用指派的对偶证书</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch06-s6)

<details>
<summary>6.2.1　行价与列价构造费用下界</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch06-s7)


<details>
<summary>每条资格边上行价 uᵢ 与列价 vⱼ 满足 uᵢ＋vⱼ≤cᵢⱼ</summary>

**核心公式**　$`u_i+v_j\le c_{ij}\quad((i,j)\in E)`$

**直观理解**　给工单定行价 u，机台定列价 v。方阵完美匹配中，价格不限符号。每个合格格子的两价之和都不得超过报价，未选格也要查。

**应用例子**　若甲 B 报价 2 元，甲的行价为 1，则 B 的列价至多为 1。把列价抬到 2 会使这一格的合计价变成 3 元。

</details>

<details>
<summary>行列价逐格合格时，总和给出完美匹配的成本下界。若列可闲置，另需列价 vⱼ ≤ 0</summary>

**核心公式**　$`L=\sum_i u_i+\sum_j v_j`$

**直观理解**　每单都安排且每机至多接一单。完美匹配经过每行每列各一次。机台较多时，列价非正才保证补计闲置列不会抬高下界。

**应用例子**　一单可用 A、B，报价 2、5。取行价 2，列价 0、3，逐格虽合格，总和 5 却超过最便宜的 2 元，原因是闲置 B 被加了正价。

</details>

</details>

<details>
<summary>6.2.2　行列约简与同值证书</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch06-s8)


<details>
<summary>方阵例中先扣各行最低价，再取剩余成本的各列最低价</summary>

**核心公式**　$`v_j=\min_{i:(i,j)\in E}(c_{ij}-u_i)`$

**直观理解**　方阵里只看允许集合 E 中的报价。先取行最低价 u，再取各列剩余费用的最低价 v。若有空行或空列，完美匹配已不可能。

**应用例子**　报价两行为 (1, 2)、(2, 100)。扣行价 1、2 后剩 (0, 1)、(0, 98)，再取列价 0、1，总下界从 3 升到 4 元。

</details>

<details>
<summary>行列价满足全部约束，且完美匹配的每条边都取等号，即达下界</summary>

**核心公式**　$`c_{ij}=u_i+v_j,\quad(i,j)\in M`$

**直观理解**　若完美匹配 M 只选费用等于行列价之和的格子，匹配成本恰好等于所有行列价格的总和。

**应用例子**　报价两行为 (1, 2)、(2, 100)，行价 (1, 2)、列价 (0, 1)。甲 B 花 1＋1＝2，乙 A 花 2＋0＝2，合计 4 元达下界。

</details>

</details>

</details>

<details>
<summary>6.3　修复资格缺口与验证排班</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch06-s9)

<details>
<summary>6.3.1　新增资格边如何缩小缺额</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch06-s10)


<details>
<summary>仅靠新增资格边缩小集合 S 的缺额，须把组内工单连到原邻居集合之外</summary>

**核心公式**　$`j\notin N(S),\quad i\in S`$

**直观理解**　要缩小工单组 S 的资格缺额，新增认证须让组内工单 i 能用原先整个组都用不了的机台 j。

**应用例子**　甲乙原来只会用 A，丙可用 B 或 C。给甲增加 B 的认证，甲乙的可用机器从 1 台增至 2 台，可排甲 B、乙 A、丙 C。

</details>

<details>
<summary>修复一组缺额后，还要核查其他工单集合</summary>

**核心公式**　$`\max_{S\subseteq I}(|S|-|N(S)|)=0`$

**直观理解**　N(S) 是工单子集 S 能用的机台并集。空集的差额为零。每机一个空位时，若全体子集的最大差额也为零，才能排除所有资格瓶颈。

**应用例子**　甲乙只会用 A，丙丁只会用 C。新增甲 B 后，甲乙可以拆开，但丙丁仍争一台 C，还需再补资格。

</details>

</details>

<details>
<summary>6.3.2　子集检查与排列枚举互证</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch06-s11)


<details>
<summary>n 单 n 机时，检查 2ⁿ−1 个非空子集或至多 n! 个排列</summary>

**核心公式**　$`N_S=2^n-1,\quad N_\pi=n!`$

**直观理解**　找冲突时每张工单可选或不选，去掉空集。找排法时每台机只能出现一次，因此要考虑排列。

**应用例子**　4 单 4 机有 15 个非空子集和 24 个机台排列。只要查到一个缺额子集，便可提前判断排不满。

</details>

<details>
<summary>两种穷举应对可行性给出相同结论，规模大时改用增广路</summary>

**核心公式**　$`\max_M|M|=n\iff s_{\min}=0`$

**直观理解**　令 n 为工单数，取所有工单子集（含空集）中最小的余量 |N(S)|−|S|。它为零时能覆盖全部 n 单，为负则缺机。大图可用增广路求最大匹配。

**应用例子**　3 单中甲乙只会用 A，丙可用 B、C。7 个非空子集里甲乙这一组少 1 台，逐一检查 6 个排列也找不到完整排法。

</details>

</details>

</details>

<details>
<summary>练习与面试</summary>

- [先做判断 · 资格覆盖、机台总量与闲置空位](https://alan200107.github.io/operations-research-done-right_zh/#ch06-s2)
- [动手实验 · Hall 条件与排班对照](https://alan200107.github.io/operations-research-done-right_zh/#ch06-s12)
- [课后自测 · 最小缺额集合、价格平移与矩形指派验价](https://alan200107.github.io/operations-research-done-right_zh/#ch06-s13)
- [面试追问 · 怎样从贪心排班失败中寻找缺额证据](https://alan200107.github.io/operations-research-done-right_zh/#ch06-s14)

</details>

</blockquote>

</details>

<details>
<summary>第 07 章　最大流与最小割</summary>

[在线阅读](https://alan200107.github.io/operations-research-done-right_zh/#ch07) · [仓库原文](chapters/07.md)

<blockquote>

<details>
<summary>7.1　容量网络与最大流模型</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch07-s3)

<details>
<summary>7.1.1　边容量、流量守恒与目标</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch07-s4)


<details>
<summary>各边流量满足 0≤f≤u，u 为该边容量</summary>

**核心公式**　$`0\le f_e\le u_e`$

**直观理解**　每条有向边 e 只能顺向运输。实际流量 f 和能力上限 u 要使用相同的时间单位。

**应用例子**　输送带每小时能送 10 件，已排 7 件，再排 4 件就会超出上限 1 件。

</details>

<details>
<summary>无损耗、无供需且库存不变时，中转点流入等于流出</summary>

**核心公式**　$`\sum_i f_{iv}=\sum_j f_{vj}`$

**直观理解**　中转点 v 若不生产、不消耗也不积货，进来的货就得全数运走。

**应用例子**　两条线每小时送入 4 件和 6 件，出货应为 10 件。若发出 15 件，需解释另 5 件的来源。

</details>

<details>
<summary>最大化源点净流出量，它等于汇点净流入量</summary>

**核心公式**　$`F^*=\max (F_s^+-F_s^-)`$

**直观理解**　用源点 s 的总流出量减去回流量，再最大化这个差额。中间点流量守恒，抵消后只剩汇点净流入量。

**应用例子**　工厂向中转站发出 12 箱，其中 2 箱返厂。中转站无损耗、不积货，把其余 10 箱全送给客户。

</details>

</details>

<details>
<summary>7.1.2　节点拆分与单位容量匹配网络</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch07-s5)


<details>
<summary>将设备拆为进、出两点，用中间一条容量边限制总处理量</summary>

**核心公式**　$`f_{ab}\le u_v`$

**直观理解**　将设备 v 拆成入口 a 和出口 b。所有进料都经 a 到 b 的唯一内部边，限制这条边的容量就能限制整台设备的总处理量。

**应用例子**　两条进料线各能送 10 件，检测机却只能查 10 件。第一条送了 7 件，第二条最多再送 3 件。

</details>

<details>
<summary>源点、工单、合格机台、汇点依次相连，单位容量整数流对应匹配</summary>

**核心公式**　$`F=\sum_{(i,j)\in E}x_{ij}`$

**直观理解**　E 只含合格组合。每张工单和每台机各限一个单位流，工单 i 到机台 j 的整数流量就是指派变量 xᵢⱼ。

**应用例子**　甲能用 A 或 B，乙只能用 A。让两单位流分别经过甲到 B、乙到 A，正好完成两单。

</details>

</details>

</details>

<details>
<summary>7.2　残量增广与流割对偶</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch07-s6)

<details>
<summary>7.2.1　残量网络与反向撤销</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch07-s7)


<details>
<summary>原边容量 u、流量 f，正向残量为 u−f，反向残量为 f</summary>

**核心公式**　$`r_e^+=u_e-f_e,\quad r_e^-=f_e`$

**直观理解**　正向看还能增加多少，反向看已排了多少可以撤销。两种操作都针对同一条原边。

**应用例子**　仓库到门店有 8 个配送位，已排 5 个。还能加 3 个，也可以撤掉最多 5 个旧安排。

</details>

<details>
<summary>沿简单源汇残量路径按最小残量增广，反向走表示减少原流量</summary>

**核心公式**　$`\Delta=\min_{e\in P} r_e`$

**直观理解**　路径 P 不重复经过节点。各段正残量 r 中最小的一项决定增广量 Δ，走反向边时就从对应原流量里扣除 Δ。

**应用例子**　甲占 A，也能用空闲的 B，乙只可用 A。沿源→乙→A→甲→B→汇增广 1，撤掉甲用 A，改排乙用 A、甲用 B。

</details>

<details>
<summary>有限网络容量为整数时，从零流按路径最小残量增广，有限步可得整数最大流</summary>

**核心公式**　$`N\le\sum_{e\in\delta^+(s)}u_e`$

**直观理解**　每次增广保持整数流，并使流值至少增加 1。增广次数 N 不超过源点 s 的出边容量之和，找不到增广路时即达最大流。

**应用例子**　物流中心只有两条出站线，容量为 3 与 5。即使每次只多送 1 件，最多增广 8 次。

</details>

</details>

<details>
<summary>7.2.2　最大流最小割定理</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch07-s8)


<details>
<summary>任一可行流的流值不超过任一源汇割的容量，割容量只计离开源侧的边</summary>

**核心公式**　$`F\le\sum_{i\in S,j\notin S}u_{ij}`$

**直观理解**　把源和汇分在两侧。源侧 S 的净流出等于流出减流入，至多为所有离开 S 的原边容量之和。

**应用例子**　厂区有两条出口，容量分别为 4、6。即使另有容量 8 的返厂通道，对外净供货仍至多 10 件。

</details>

<details>
<summary>可行流无增广路时，残量网络中源点可达集给出与流值相等的最小割</summary>

**核心公式**　$`F=u(S,\bar S)=F^*`$

**直观理解**　从源沿正残量边走不到汇时，能走到的点组成 S。原图中离开 S 的边都满载，进入 S 的边流量均为零，所以流值达到割容量。

**应用例子**　已送达 9 件，汇点不在可达集 S 内。原图中只有两条边离开 S，容量 4 和 5。割容量也是 9，已证最优。

</details>

</details>

</details>

<details>
<summary>7.3　识别瓶颈与评估扩容</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch07-s9)

<details>
<summary>7.3.1　从残量可达集恢复最小割</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch07-s10)


<details>
<summary>两道工序串联且无旁路时，较小容量既是可实现的流值，也是割给出的上界</summary>

**核心公式**　$`F^*=\min(u_1,u_2)`$

**直观理解**　在无损耗、不积货的两段串联系统中，所有货物都要过两关。两边流量相等，取较小容量恰好可行。

**应用例子**　装配每小时 12 件，质检每小时 9 件。两道都排 9 件可行，质检能力又排除了 10 件。

</details>

<details>
<summary>两段串联容量从 (10, 10) 增至 (14, 10)，最大流的残量可达集扩大，吞吐量不变</summary>

**核心公式**　$`S=\{s,m\},\quad u(S,\bar S)=10`$

**直观理解**　满负荷时从源点 s 查正残量边。原先第一道已满，只能到达 s。扩容后第一道有余量，能到中转点 m，第二道仍挡住去路。

**应用例子**　两道工序原来每小时各做 10 件。只把第一道提高到 14 件，它空出 4 件能力，成品仍只有 10 件。

</details>

</details>

<details>
<summary>7.3.2　多个最小割与扩容条件</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch07-s11)


<details>
<summary>有限网络只增容时，最大流严格上升当且仅当所有原最小割容量均增加</summary>

**核心公式**　$`\forall S\in\mathcal M,\ \Delta u(S)>0`$

**直观理解**　M 表示所有原最小割，Δu 表示割容量增量。任一原最小割不变就仍有旧上界。若它们都增容，其他割又不缩小，有限个新割容量就都高于旧上界。

**应用例子**　两道工序容量均为 10。把 4 件新增能力平均分配，两道上限都变成 12，全线便能多做 2 件。

</details>

<details>
<summary>若要求提升指定幅度，还须核查其他接近瓶颈的割</summary>

**核心公式**　$`\min_S u'(S,\bar S)\ge F^*+d`$

**直观理解**　要比原最大流多送 d 件，扩容后每个割都得容纳目标流量。原来略宽松的割也可能挡住目标。

**应用例子**　两段串联运力为 10 与 11，目标提高到 13。第一段加 3 还不够，第二段也至少要加 2。

</details>

</details>

</details>

<details>
<summary>练习与面试</summary>

- [先做判断 · 满载边、同值流割证书与反向残量](https://alan200107.github.io/operations-research-done-right_zh/#ch07-s2)
- [动手实验 · 外包旁路是否绕开检测瓶颈](https://alan200107.github.io/operations-research-done-right_zh/#ch07-s12)
- [课后自测 · 交叉供货、扩容幅度与割边方向](https://alan200107.github.io/operations-research-done-right_zh/#ch07-s13)
- [面试追问 · 单台设备升级的吞吐证据与成本](https://alan200107.github.io/operations-research-done-right_zh/#ch07-s14)

</details>

</blockquote>

</details>

<details>
<summary>第 08 章　残量网络与最小费用流</summary>

[在线阅读](https://alan200107.github.io/operations-research-done-right_zh/#ch08) · [仓库原文](chapters/08.md)

<blockquote>

<details>
<summary>8.1　调拨网络中的费用与残量</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch08-s3)

<details>
<summary>8.1.1　节点势与约化成本</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch08-s4)


<details>
<summary>约化成本＝边的单位费用＋起点势−终点势</summary>

**核心公式**　$`\bar c_{ij}=c_{ij}+\pi_i-\pi_j`$

**直观理解**　每个地点有一个势 π。把起点势加进运费，再扣除终点势，就得到同一条边的约化成本。

**应用例子**　仓 1 到店 2 的单价是 2 元，仓库势为 0、门店势为 2。约化成本是 2＋0−2＝0 元，实际运费仍是 2 元。

</details>

<details>
<summary>势差沿途相消，同端点路径的费用排序与环总费用不变</summary>

**核心公式**　$`\bar c(P)=c(P)+\pi_s-\pi_t`$

**直观理解**　路径 P 的每个中间点都被加、减一次。起终点相同的路线一起平移，绕回原点时连端点也抵消。

**应用例子**　仓库到同一门店两条路线原价为 6 和 9 元。起点势减终点势为 −4 时，改记为 2 和 5 元，仍差 3 元。

</details>

</details>

<details>
<summary>8.1.2　正向增运与反向撤单</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch08-s5)


<details>
<summary>正向残量＝容量−流量，按原单价增运</summary>

**核心公式**　$`0\le q\le u-f,\quad \Delta C=cq`$

**直观理解**　原边容量 u 减去已排量 f 就是可追加量的上限。增送 q 件要按每件单价 c 付款。

**应用例子**　线路限运 10 件，已排 7 件，单价 2 元。最多可增运 3 件，增加费用 6 元。

</details>

<details>
<summary>原单可全部撤销且全额退款时，反向残量等于已分配流量，单价取原价的相反数</summary>

**核心公式**　$`0\le q\le f,\quad\Delta C=-cq`$

**直观理解**　反向残量取决于可撤销量，反向费用取决于退款额。若每件能全额退回单价 c，撤销 q 件就能抵减 cq 的费用。

**应用例子**　原单 2 件，每件 100 元。撤一件可退 100 元。若已交付且不可退，不能用这条反向边省钱。

</details>

</details>

</details>

<details>
<summary>8.2　最小费用流的可行性与最优性</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch08-s6)

<details>
<summary>8.2.1　容量约束与节点供需平衡</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch08-s7)


<details>
<summary>流量满足 0 ≤ f ≤ 容量，最小化各边单位运费乘流量之和</summary>

**核心公式**　$`\min_{Bf=b,\ 0\le f\le u}c^\top f`$

**直观理解**　Bf 是各点净流出量，必须等于净供给 b。线路运量 f 不超过容量 u，再按单位运费 c 求最低总费用。

**应用例子**　两仓各发一件，两店各收一件。各线路限运一件，两条对角线运费为 1、100 元，两条交叉线各 2 元。对角送花 101 元，交叉送花 4 元。

</details>

<details>
<summary>每个节点的流出量−流入量＝净供给</summary>

**核心公式**　$`\sum_j f_{ij}-\sum_j f_{ji}=b_i`$

**直观理解**　净供给 b 取正表示这个点向外供货，取负表示它留货自用，取零表示纯中转。

**应用例子**　仓库收到 2 箱又发出 7 箱，净供给为 5。门店收到 5 箱且不转发，净供给为 −5。

</details>

<details>
<summary>供需平衡时，存在可行流当且仅当超级源到超级汇的最大流等于总供给</summary>

**核心公式**　$`F_{\max}=\sum_{b_i>0} b_i`$

**直观理解**　从超级源连到各供给点，容量取供给量。各需求点连到超级汇，容量取需求量。新增边能同时满载，删去它们就得到原网络的可行流。

**应用例子**　两仓供给 3 和 2，两店合计需求 5。若连通两侧的桥最多运 4，最大流至多为 4，至少缺 1 个运力单位。

</details>

</details>

<details>
<summary>8.2.2　残量网络的负环判据</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch08-s8)


<details>
<summary>可行流最优当且仅当正残量边中没有负费用有向环</summary>

**核心公式**　$`\forall C,\quad\sum_{e\in C}c_e^r\ge0`$

**直观理解**　C 遍历正残量边上的有向环，沿环改运不改变供需。若环上的调整单价之和为负就能省钱，反过来任何降费方案也必包含这样的调整环。

**应用例子**　同一仓库到同一门店，5 元旧单可全退，3 元新线路还有空位。增运与撤单组成费用 3−5＝−2 元的环。

</details>

<details>
<summary>同一网络和供需下，两份可行流之差可沿残量边分解为带正权重的环</summary>

**核心公式**　$`B(g-f)=0`$

**直观理解**　B 是节点与边的关联矩阵。从 f 改成 g，增加量走正向，减少量走反向。各点净变化为零，沿正的调整量追踪就能逐次拆出闭环。

**应用例子**　把两仓各一件的配送从对角改成交叉。两条原单各减 1、两条新单各加 1，四次调整首尾相接，每店实收不变。

</details>

</details>

</details>

<details>
<summary>8.3　负环消去与最优性证书</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch08-s9)

<details>
<summary>8.3.1　沿负环调整的步长与费用</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch08-s10)


<details>
<summary>沿简单残量负环调整时，最大步长为环上最小残量，费用改变量＝步长×环的单位费用</summary>

**核心公式**　$`\Delta J=\Delta\sum_{e\in C}c_e^r`$

**直观理解**　在负环 C 上等量改运，步长 Δ 不能超过任一段的残量。每改一件，账单变化就是环上的调整单价之和。

**应用例子**　四段残量均为 1，调整单价依次为 2、−100、2、−1 元。换单一轮省 97 元，账单从 101 元降至 4 元。

</details>

<details>
<summary>有限网络中容量和初始可行流均为整数时，沿负环按最小残量改运会有限步终止</summary>

**核心公式**　$`N\le\prod_e(u_e+1)`$

**直观理解**　容量为 u 的边有 u＋1 种整数流量，故可行整数流量表总数 N 有限。按最小残量改运保持整数，每步严格降费就不会重复。

**应用例子**　两仓各供一件，两店各收一件，四条线路各限一件。逐边取 0 或 1 共 16 张表，满足供需的只有对角、交叉两张。

</details>

</details>

<details>
<summary>8.3.2　用节点势验证最优性</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch08-s11)


<details>
<summary>全部正残量边的约化成本非负，即可证明当前可行流最优</summary>

**核心公式**　$`c^r_{ij}+\pi_i-\pi_j\ge0`$

**直观理解**　逐条检查正残量边的调整单价与势差。若都非负，绕一圈时势差消失，任何环都不能降低费用。

**应用例子**　两仓两店每线限一件，对角运费 1、100 元，交叉各 2 元。交叉送两件花 4 元。仓库势 0、−1，门店势 1、2，增运边约化成本为 0、97，撤单边均为 0，已证最优。

</details>

<details>
<summary>势证书通过时，流量为正且未满、可全额撤销的原边约化成本为零</summary>

**核心公式**　$`0<f_e<u_e\ \Rightarrow\ \bar c_e=0`$

**直观理解**　在有效势证书下，能加也能减的线路必须同时满足正反两向约化成本非负，而这两个数又互为相反数。

**应用例子**　线路容量 10，已运 4，单价 3。若起点势为 1，终点势就得是 4，才能让正反两向约化成本都为零。

</details>

<details>
<summary>残量网络无负环时，从新源向所有点连零费用边，取 Bellman–Ford 最短距离为势</summary>

**核心公式**　$`d_j\le d_i+c^r_{ij}`$

**直观理解**　新源使各点都可达。无负环时最短距离 d 满足每条残量边的三角不等式，移项便得到非负约化成本。

**应用例子**　残量网络只有一条费用 −2 的撤单边。新源以零费用接入两点后，边的起点距离为 0，终点距离为 −2，约化成本为 −2＋0−(−2)＝0。

</details>

</details>

</details>

<details>
<summary>练习与面试</summary>

- [先做判断 · 原始运费、反向费用与负环](https://alan200107.github.io/operations-research-done-right_zh/#ch08-s2)
- [动手实验 · 改变报价，重建残量网络并核算换单费用](https://alan200107.github.io/operations-research-done-right_zh/#ch08-s12)
- [课后自测 · 调整上限、负边与全网负环检查](https://alan200107.github.io/operations-research-done-right_zh/#ch08-s13)
- [面试追问 · 独立验收运输计划与节点势证书](https://alan200107.github.io/operations-research-done-right_zh/#ch08-s14)

</details>

</blockquote>

</details>

<details>
<summary>第 09 章　全幺模性与整数间隙</summary>

[在线阅读](https://alan200107.github.io/operations-research-done-right_zh/#ch09) · [仓库原文](chapters/09.md)

<blockquote>

<details>
<summary>9.1　指派多面体与整数极点</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch09-s3)

<details>
<summary>9.1.1　双随机矩阵的置换分解</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch09-s4)


<details>
<summary>双随机矩阵非负，各行和与各列和均为 1</summary>

**核心公式**　$`X\mathbf{1}=X^\top\mathbf{1}=\mathbf{1},\ X\ge0`$

**直观理解**　方阵 X 的每一行分完一张工单，每一列用完一台机器。所有份额非负，但单个格子可以是小数。

**应用例子**　甲对 A、B 的份额是 0.7、0.3，乙是 0.3、0.7。两行两列各自加起来都是 1，这张表满足双随机条件。

</details>

<details>
<summary>双随机矩阵的正数格满足 Hall 条件，可逐次分解为置换矩阵的凸组合</summary>

**核心公式**　$`X=\alpha P+(1-\alpha)Y`$

**直观理解**　任取 r 行，总量 r 至少要占 r 列，故正数格中能选出完美匹配 P。抽走所选格的最小份额 α，若 α 小于 1，将余表除以 1−α 得到 Y，继续分解。

**应用例子**　两单两机时，对角格都是 0.7，其余格都是 0.3。抽出 70% 的对角排法，剩下 30% 恰好全是交叉排法。

</details>

</details>

<details>
<summary>9.1.2　整数极点与分数最优解</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch09-s5)


<details>
<summary>普通方阵指派的极点恰为可行置换矩阵，故有可行解时线性费用必有整数最优解</summary>

**核心公式**　$`v_{\mathrm{LP}}=v_{\mathrm{IP}}`$

**直观理解**　分数表能分解成合法排法，因此不会是极点。置换矩阵每格都在界上，无法再拆成不同排法的平均。线性费用取加权平均，至少一份排法不比平均贵。

**应用例子**　两种合法排法价格为 2 和 8 元。各占一半的表成本为 5 元，直接选 2 元的整数排法更好。

</details>

<details>
<summary>普通指派中，不同最优排法的凸组合在 LP 松弛中也最优，可能出现分数</summary>

**核心公式**　$`c^\top\frac{x+y}{2}=v^*`$

**直观理解**　若 x 和 y 都达到普通指派的最低费用，线性松弛也允许把它们混合。即使极点全为整数，松弛仍可能有分数最优解。

**应用例子**　两单两机每格费用都为 1 元。两种排法都花 2 元，四格各填一半也花 2 元。实际发单可选任一完整排法。

</details>

</details>

</details>

<details>
<summary>9.2　全幺模性（TU）与整数性保证</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch09-s6)

<details>
<summary>9.2.1　全幺模矩阵的子式判据</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch09-s7)


<details>
<summary>TU 要求所有方形子矩阵的行列式都属于 {−1, 0, 1}</summary>

**核心公式**　$`\det B\in\{-1,0,1\}`$

**直观理解**　B 要遍历约束矩阵的所有方形子矩阵。只要有一个子式越界，就能否定全幺模性。

**应用例子**　资源表的两条约束系数为 (1, 1) 和 (1, −1)。每个元素都合格，但二阶行列式为 −2，矩阵不满足 TU。

</details>

<details>
<summary>指派行列和约束的机台行变号后得到有向图关联矩阵，可按列展开归纳证明 TU</summary>

**核心公式**　$`\mathbf{1}^\top B=0\Rightarrow\det B=0`$

**直观理解**　机台行变号后，任取方形子矩阵 B。若每列都保留一个 1 和一个 −1，所有行向量之和为零。否则有全零列，或可沿仅含一个非零元的列展开。

**应用例子**　取甲、乙和变号后的机台 A 三行，选甲 A、甲 B、乙 A 三列。甲 B 列只有甲行取 1，沿此列展开，三阶行列式降为二阶，算得 −1。

</details>

</details>

<details>
<summary>9.2.2　整数右端项与极点证明</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch09-s8)


<details>
<summary>若矩阵为 TU，所有右端项（含变量的有限上下界）均为整数，则所有极点取整数值</summary>

**核心公式**　$`A\ \mathrm{TU},\ b\in\mathbb Z^m\Rightarrow v\in\mathbb Z^n`$

**直观理解**　v 是线性系统 Ax ≤ b 的极点，m 行约束含变量界，共 n 个变量。A 全幺模且 b 各项为整数时，v 的每个坐标都是整数。

**应用例子**　库存量限制为 0 到 3 时端点都是整数。把上限改为 2.5，系数仍是正负 1，右端极点却变成 2.5。

</details>

<details>
<summary>TU 矩阵中满秩活跃约束方阵的行列式为 ±1，配合整数右端可用克拉默法则证明整数性</summary>

**核心公式**　$`x_j^*=\frac{\det B_j(h)}{\det B}`$

**直观理解**　取极点上独立的紧约束 Bx＝h，把 B 的第 j 列换成整数列 h 得到分子中的矩阵。全幺模且 B 可逆，行列式之比必为整数。

**应用例子**　两条紧约束是 x＋y＝5、y＝2。系数行列式为 1，第一列换成 (5, 2) 后为 3，故 x＝3。

</details>

</details>

</details>

<details>
<summary>9.3　共享资源约束与整数间隙</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch09-s9)

<details>
<summary>9.3.1　共享治具截出分数极点</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch09-s10)


<details>
<summary>两格对角分配量均为 t，只有一套治具时 LP 新增约束 2t ≤ 1，新极点为 t＝½</summary>

**核心公式**　$`0\le t\le1,\quad2t\le k`$

**直观理解**　两单两机的行列和迫使两格对角份额同为 t。两单同时开工，只有对角搭配各需一套治具，故总用量 2t 受套数 k 限制。

**应用例子**　只有 1 套治具时，t 最高为 0.5。若一半班次走对角排法，那些班次需要 2 套，平均用量合格也无法执行。

</details>

<details>
<summary>共享治具约束使某个子式的绝对值为 2，失去 TU 保证后，整数间隙仍可能为零</summary>

**核心公式**　$`\left|\det B\right|=2>1`$

**直观理解**　按甲 A、甲 B、乙 B 三列取子矩阵 B。甲的必做行、B 机的容量行、治具行分别为 (1,1,0)、(0,1,1)、(1,0,1)，行列式为 2。

**应用例子**　令 t 为两单两机指派中每个对角格的份额。治具增至两套，约束 2t ≤ 2 不再截短原线段，成本 8−6t 在 t＝1 达到 2，整数间隙为零。

</details>

</details>

<details>
<summary>9.3.2　整数间隙与扩容价值</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch09-s11)


<details>
<summary>最小化且两最优值有限时，绝对整数间隙＝整数最优值−LP 松弛最优值</summary>

**核心公式**　$`g=v_{\mathrm{IP}}-v_{\mathrm{LP}}\ge0`$

**直观理解**　松弛允许更多方案，最低成本不会高于整数最优值。两者相减才量出整单执行多付的代价。

**应用例子**　两单同时做，对角排法花 2 元、需两套治具，交叉排法花 8 元、不用治具。只有一套时，松弛可各取一半花 5 元，整单最低 8 元，间隙 3 元。

</details>

<details>
<summary>扩容实际节省额＝LP 预计节省额＋原间隙−新间隙</summary>

**核心公式**　$`S_{\mathrm{IP}}=S_{\mathrm{LP}}+g_0-g_1`$

**直观理解**　S 表示扩容前成本减扩容后成本，不含扩容费。松弛预测的节省额要加回原来低估的部分 g₀，再扣去扩容后的低估 g₁。

**应用例子**　治具从 1 套增到 2 套，松弛成本从 5 降至 2，间隙从 3 降到 0。实际节省 3＋3−0＝6 元。

</details>

<details>
<summary>一套治具时，松弛可取 t＝½，整数解只能取 0，最低费用分别为 5 和 8</summary>

**核心公式**　$`J(t)=2t+8(1-t)=8-6t`$

**直观理解**　两单同时做，对角排法花 2 元、用两套治具，交叉排法花 8 元、不用治具。对角份额 t 越高越便宜，但整单只允许 t 取 0 或 1。

**应用例子**　一套治具要求 2t ≤ 1。松弛可用 t＝0.5，把成本压到 5 元。整数排程只能选 t＝0，全走交叉排法，花 8 元。

</details>

</details>

</details>

<details>
<summary>练习与面试</summary>

- [先做判断 · 指派最优解的唯一性与整数性](https://alan200107.github.io/operations-research-done-right_zh/#ch09-s2)
- [动手实验 · 枚举治具容量，检验取整后的可行性](https://alan200107.github.io/operations-research-done-right_zh/#ch09-s12)
- [课后自测 · 错峰成本、目标变化与随机排班](https://alan200107.github.io/operations-research-done-right_zh/#ch09-s13)
- [面试追问 · 如何判断分数指派表是否需要整数求解器](https://alan200107.github.io/operations-research-done-right_zh/#ch09-s14)

</details>

</blockquote>

</details>

</blockquote>

</details>

<details>
<summary><strong>第 03 篇　整数规划与求解器工程</strong></summary>

<blockquote>

<details>
<summary>第 10 章　混合整数规划与强建模</summary>

[在线阅读](https://alan200107.github.io/operations-research-done-right_zh/#ch10) · [仓库原文](chapters/10.md)

<blockquote>

<details>
<summary>10.1　固定开机费的混合整数线性规划</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch10-s3)

<details>
<summary>10.1.1　二元开关与连续工时</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch10-s4)


<details>
<summary>MILP 用二元变量记录启用状态，用连续变量表示工时</summary>

**核心公式**　$`z\in\{0,1\},\quad x,y\ge0`$

**直观理解**　开关 z 只回答本班是否启用机台。自有工时 x 和外包工时 y 可以按实际加工时间连续计量。

**应用例子**　订单需要 12 小时，开机后自做 3.5 小时，外包 8.5 小时。工时有小数，开机状态仍取 1。

</details>

<details>
<summary>本例固定二元开关后解线性规划，比较两种状态的最低费用</summary>

**核心公式**　$`v^*=\min\{v(0),v(1)\}`$

**直观理解**　仅开关 z 要求取整。固定 z 后，用 v 表示该状态下连续工时的最低成本，两种状态覆盖全部可行方案。

**应用例子**　共需 12 小时，自做每小时 2 元，最多 10 小时，外包每小时 5 元。关机全外包花 60 元，开机做满 10 小时再外包 2 小时，含 24 元启动费花 54 元。

</details>

</details>

<details>
<summary>10.1.2　固定费用与变动费用</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch10-s5)


<details>
<summary>总成本＝自有工时费＋外包工时费＋每班一次的启用费</summary>

**核心公式**　$`J=c_x x+c_y y+Kz`$

**直观理解**　自有工时 x 和外包工时 y 分别按单价计费。二元开关 z 等于 1 时，整班只加一次固定费 K，不随加工时长增加。

**应用例子**　另有一班只做两批，各自制 3 小时，无外包。时价 2 元，启动费 24 元，合计 2×6＋24＝36 元。

</details>

<details>
<summary>本例每小时节省 3，启用费 24，使用 8 小时与全外包打平</summary>

**核心公式**　$`x_0=\frac{K}{c_y-c_x}`$

**直观理解**　自制和外包效率相同，外包单价比自制高时，每替代一小时就省下单价差。累计节省等于开机费 K 的工时 x₀ 是打平点。

**应用例子**　每小时省 5−2＝3 元，启动费 24 元。自做 8 小时刚好打平，若检修后只能做 7 小时，开机就多花 3 元。

</details>

<details>
<summary>自有工时 x、外包工时 y、开关 z 的成本为 2x＋5y＋24z</summary>

**核心公式**　$`J=2x+5y+24z`$

**直观理解**　联动约束已保证关机时自有工时 x 为零。直接按 x 计变动费即可，再乘开关 z 会引入变量乘积。

**应用例子**　需交付 12 小时。自做 10 小时，外包 2 小时，开机费 24 元，总成本 20＋10＋24＝54 元，比全外包少 6 元。

</details>

</details>

</details>

<details>
<summary>10.2　大 M（Big-M）与开机逻辑</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch10-s6)

<details>
<summary>10.2.1　从物理容量推导有效上界</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch10-s7)


<details>
<summary>二元开关 z 控制工时 x 时，M 要覆盖所有合法开机工时，另保留物理容量</summary>

**核心公式**　$`0\le x\le Mz`$

**直观理解**　关机时联动上界为零。开机时 M 至少要容纳机台实际允许的最大工时，且量纲与 x 一致。

**应用例子**　物理上限为 10 小时，若另有 27 千瓦时电量且每小时用电 3 千瓦时，实际最多做 9 小时，此时 M 可取 9。

</details>

<details>
<summary>用开关 z 放宽线性上限时，M 须覆盖解除限制后的最大超出量</summary>

**核心公式**　$`M\ge\sup_{w\in W_1}(a^\top w-b)`$

**直观理解**　将上限 b 写成 b＋Mz。W₁ 是 z＝1 时去掉该行、保留其他限制后允许的方案集。用左端超过 b 的最大可能幅度定 M，若要求非负，再与零取大。

**应用例子**　常规排班限 6 小时，获准加班时最多做 10 小时。写成 x ≤ 6＋4z，开关 z 取 1 就能释放全部 4 小时。

</details>

</details>

<details>
<summary>10.2.2　单向蕴含与最低开机量</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch10-s8)


<details>
<summary>二元开关的联动上界保证正工时必开机，但允许开机后空转</summary>

**核心公式**　$`x>0\Rightarrow z=1`$

**直观理解**　在 0 ≤ x ≤ 10z 下，开关 z 取零会把自有工时 x 压到零。取 1 时只放开工时上限，设备可以处于热备状态。

**应用例子**　机台已预热却没有接单，取 x＝0、z＝1 仍满足联动上界，若有开机费则照付。

</details>

<details>
<summary>合同要求开机至少加工两小时，才加下界 x ≥ 2z</summary>

**核心公式**　$`2z\le x\le10z`$

**直观理解**　最短工时也乘以二元开关 z。这样关机时工时 x 为零，开机后才触发最低加工要求。

**应用例子**　若合同要求开机至少做 2 小时，排 1.5 小时就不合格。若没有最低工时条款，强加此限会错删这份排法。

</details>

</details>

</details>

<details>
<summary>10.3　整数模型等价性与 LP 松弛强度</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch10-s9)

<details>
<summary>10.3.1　大 M 的取值与整数凸包</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch10-s10)


<details>
<summary>在整数可行域相同时，缩小松弛域不会降低最小化问题的下界</summary>

**核心公式**　$`P_1\subseteq P_2\Rightarrow L_1\ge L_2`$

**直观理解**　同一最小化问题的两种松弛 P 都保留全部整数方案。在目标相同时，较小松弛域上的最优值 L 不会更低。

**应用例子**　保留自有工时 x ≤ 10。联动约束 x ≤ Mz 中，M 取 100 时，做满 10 小时只需 z＝0.1。改用 10 后，同样产出必须付全额开机费。

</details>

<details>
<summary>单机工时上限为 10 且允许空转时，0≤x≤10z 和 0≤z≤1 刻画开关两种状态的凸包</summary>

**核心公式**　$`0\le x\le10z,\quad0\le z\le1`$

**直观理解**　单台机的松弛三角形由关机、开机空转和开机满载三个点围成，里面的点都是合法状态的加权平均。

**应用例子**　点 (x,z)＝(4,0.5) 可由关机点 (0,0) 和开机点 (8,1) 各占一半得到。单个班次仍须选择实际开关状态。

</details>

</details>

<details>
<summary>10.3.2　用 milp 对比松弛与整数成本</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch10-s11)


<details>
<summary>保留物理容量，分别求解连续松弛和只限制开关为整数的模型</summary>

**核心公式**　$`0\le x\le\min(10,Mz)`$

**直观理解**　自有工时 x 受物理上限与开关联动限制，外包工时 y 连续。按 (x,y,z) 排列时，milp 的整数标记仅从 [0,0,0] 改为 [0,0,1]，开关 z 的上下界始终为 0 和 1。

**应用例子**　M 取 100 时，工时上限仍是 10。做 10 小时、外包 2 小时，松弛可用 z＝0.1，但整数模型要求 z＝1。

</details>

<details>
<summary>本例 M 从 100 降到 10，松弛下界从 32.4 升到 54</summary>

**核心公式**　$`\min_{0\le x\le10}[60+(24/M-3)x]`$

**直观理解**　需求 12 小时，自制、外包每小时分别 2、5 元，开机费 24 元。自做 x 小时，其余外包。M ≥ 10 时，松弛选 z＝x/M，固定费折成每小时 24/M 元。

**应用例子**　自做 10 小时时，M＝100 得 60＋(0.24−3)×10＝32.4 元。M＝10 得 60＋(2.4−3)×10＝54 元。

</details>

<details>
<summary>M＝6 误删合法方案，得到的 60 不能作为原问题的下界</summary>

**核心公式**　$`L\le J(x)\quad(x\in X)`$

**直观理解**　最小化问题的有效下界 L 不能高于原可行集 X 内任一方案的成本 J。若越过已核验的方案，先查是否误删了合法点。

**应用例子**　需求 12 小时，自制每小时 2 元、上限 10 小时，外包每小时 5 元，开机费 24 元。M＝6 时松弛最低 60 元，原问题自制 10 小时、外包 2 小时只花 54 元。

</details>

</details>

</details>

<details>
<summary>练习与面试</summary>

- [先做判断 · 工时与开关的联动方向及松弛域](https://alan200107.github.io/operations-research-done-right_zh/#ch10-s2)
- [动手实验 · 改变开机费，对比临界点与松弛下界](https://alan200107.github.io/operations-research-done-right_zh/#ch10-s12)
- [课后自测 · 双重资源上限、多机需求与整数变量设置](https://alan200107.github.io/operations-research-done-right_zh/#ch10-s13)
- [面试追问 · 如何审查统一取值的大 M 系数](https://alan200107.github.io/operations-research-done-right_zh/#ch10-s14)

</details>

</blockquote>

</details>

<details>
<summary>第 11 章　分支定界与最优性间隙</summary>

[在线阅读](https://alan200107.github.io/operations-research-done-right_zh/#ch11) · [仓库原文](chapters/11.md)

<blockquote>

<details>
<summary>11.1　从分数解构造整数分支</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch11-s3)

<details>
<summary>11.1.1　选择违反整数要求的变量</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch11-s4)


<details>
<summary>在松弛解中找违反整数要求的开关变量，连续工时允许取小数</summary>

**核心公式**　$`j\in I,\qquad x_j^*\notin\mathbb Z`$

**直观理解**　I 是原模型要求取整数的变量下标集合。查看松弛最优点时，只有这些位置上的小数才违反整数要求。

**应用例子**　自制限 10 小时，联动约束为 x ≤ 100z。订单需 12 小时，松弛方案自做 10 小时、外包 2 小时，开关取 0.1。仅开关违反整数要求，应对它分支。

</details>

<details>
<summary>固定开关后重新优化工时，直接舍入可能违反联动约束</summary>

**核心公式**　$`z=0\Rightarrow (x=0,\ y\ge12)`$

**直观理解**　订单至少要 12 小时。开关 z 影响可用自有工时 x。改开关时还要重新决定外包量 y，否则原有安排可能无法执行。

**应用例子**　松弛解为自做 10 小时、外包 2 小时、开关 0.1。只把开关舍到 0 会违约，关机后须改成全外包 12 小时。

</details>

</details>

<details>
<summary>11.1.2　互斥分支与整数解覆盖</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch11-s5)


<details>
<summary>整数变量 w 的松弛值若为 3.7，分成 w ≤ 3 与 w ≥ 4</summary>

**核心公式**　$`w\le\lfloor r\rfloor\lor w\ge\lceil r\rceil`$

**直观理解**　松弛值 r 不是整数时，用它左右最近的整数划开两边。分支要保留整个区间，不能只试最近的两个点。

**应用例子**　车数松弛值为 3.7，分别求至多 3 辆和至少 4 辆的方案。即使最佳安排要用 5 辆，也仍在右支里。

</details>

<details>
<summary>分支排除当前分数点，同时保留所有整数可能性</summary>

**核心公式**　$`v^*=\min(v_{z=0},v_{z=1})`$

**直观理解**　二元开关只有关、开两种可能。在最小化问题中，若两边各自的最低费用都已确认，取小者就得到全局最低费用。

**应用例子**　需求 12 小时，自制限 10 小时、每小时 2 元，外包每小时 5 元，开机费 24 元。取 M＝100，松弛成本 32.4 元。关机和开机最低分别 60、54 元，故最优为 54 元。

</details>

</details>

</details>

<details>
<summary>11.2　最小化问题的定界与剪枝</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch11-s6)

<details>
<summary>11.2.1　可行上界与全局下界</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch11-s7)


<details>
<summary>最佳已知可行成本是上界 U，节点 LP 最优值给出该节点下界</summary>

**核心公式**　$`\ell_N\le v_N^*,\qquad v^*\le U`$

**直观理解**　节点 N 的松弛下界只限制本分支。任何经核验的可行计划都能给全局最低成本提供上界 U。

**应用例子**　交付 12 小时，关机只能按每小时 5 元全外包，至少花 60 元。开机自做 10 小时，每小时 2 元，启动费 24 元，余下外包，共 54 元。60 只限制关机分支。

</details>

<details>
<summary>全局下界 L 取 U 与所有未排除节点下界中的最小值</summary>

**核心公式**　$`L=\min(\{U\}\cup\{\ell_N\mid N\in O\})`$

**直观理解**　已排除部分都不能优于现有可行成本 U 时，比较 U 与全部未排除节点 N 的有效下界。未排除节点集合 O 为空时，L＝U。

**应用例子**　已有 54 元方案，关机分支已排除。开机分支继承根下界 32.4 元，全局下界仍为 32.4 元。若该分支下界改进至 52 元，全局下界即升至 52 元。

</details>

</details>

<details>
<summary>11.2.2　不可行、界支配与整数剪枝</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch11-s8)


<details>
<summary>只求一个最优解时，松弛已证不可行或节点下界 ≥ U 即可剪枝</summary>

**核心公式**　$`P_N=\varnothing\ \lor\ \ell_N\ge U`$

**直观理解**　节点松弛域 P 为空就没有整数解。若节点下界已不低于现有成本 U，最多打平，只求一个最优解时可略过。

**应用例子**　需求 12 小时且外包最多 8 小时，关机分支无解。若取消上限，关机全外包按每小时 5 元计至少花 60 元，仍比已有的 54 元贵。

</details>

<details>
<summary>只求一个最优解时，节点 LP 最优点经核对满足原约束和整数要求，即可更新上界并结束该节点</summary>

**核心公式**　$`U\gets\min(U,c^\top x_N^*)`$

**直观理解**　节点松弛最优解若能按原规则执行，它的实际成本就达到了该节点的下界。更新已有可行成本 U 后可停止探索本节点，其他节点仍要检查。

**应用例子**　已有 60 元方案。开机节点最优点自做 10 小时、外包 2 小时，开关取 1。成本 2×10＋5×2＋24＝54 元，恰达该节点下界，更新全局上界。

</details>

</details>

</details>

<details>
<summary>11.3　最优性间隙与终止状态</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch11-s9)

<details>
<summary>11.3.1　绝对间隙与相对间隙</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch11-s10)


<details>
<summary>上下界有限时，绝对间隙 U−L 是当前方案可能多花的金额上限</summary>

**核心公式**　$`0\le U-v^*\le U-L`$

**直观理解**　实际多花的钱是当前可行成本 U 减去未知最优值。用已知有效下界 L 替代最优值，就得到保守上限。

**应用例子**　方案仍花 54 元，下界由 32.4 提高到 52 元。可能多花的钱从至多 21.6 元缩小为至多 2 元。

</details>

<details>
<summary>上下界有限且 U ≠ 0 时，本章用 (U−L)/|U|，平移目标可能改变相对间隙</summary>

**核心公式**　$`g=\frac{U-L}{|U|},\quad U\ne0`$

**直观理解**　相对间隙把潜在节省与当前成本的绝对值相比。给所有方案加同一笔固定费用时，差额不变，分母却可能改变。

**应用例子**　成本 54 元、下界 32.4 元，间隙为 40%。两边都计入 100 元场租后，间隙约 14%，没有多排除任何方案。

</details>

</details>

<details>
<summary>11.3.2　区分超时、有解与已证不可行</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch11-s11)


<details>
<summary>超时未找到可行解不能证明不可行，有候选时仍须复核原始约束</summary>

**核心公式**　$`Y\subseteq X`$

**直观理解**　已核验的可行解集合 Y 可能只占可行集 X 的一小部分。超时没找到解不能证明无解，有候选时仍要复核原始约束。

**应用例子**　订单需 12 小时，外包不限。求解 1 秒未返回排班，仍可全外包交付。若另一次返回自做 11 小时，还要按机台上限 10 小时拒绝。

</details>

<details>
<summary>分别记录停止原因、已核验的可行成本、全局下界和最优性容差</summary>

**核心公式**　$`U-L\le\varepsilon,\quad\varepsilon\ge0`$

**直观理解**　最小化时，若有有限的可行成本 U 和有效全局下界 L，就能核对绝对容差 ε。即使差额达标，也可能还有改善空间。

**应用例子**　时限 5 秒到达时，候选 54 元、下界 52 元，差额为 2 元。若业务允许多花 3 元，可验解后交付，保留超时标记。

</details>

</details>

</details>

<details>
<summary>练习与面试</summary>

- [先做判断 · 剪枝、全局下界与超时判断](https://alan200107.github.io/operations-research-done-right_zh/#ch11-s2)
- [动手实验 · 改变外包上限，逐个求解根节点和子问题](https://alan200107.github.io/operations-research-done-right_zh/#ch11-s12)
- [课后自测 · 更新全局界、负数分支与跨运行验收](https://alan200107.github.io/operations-research-done-right_zh/#ch11-s13)
- [面试追问 · 可行成本不变时如何评价搜索进展](https://alan200107.github.io/operations-research-done-right_zh/#ch11-s14)

</details>

</blockquote>

</details>

<details>
<summary>第 12 章　割平面与列生成</summary>

[在线阅读](https://alan200107.github.io/operations-research-done-right_zh/#ch12) · [仓库原文](chapters/12.md)

<blockquote>

<details>
<summary>12.1　割平面与整数凸包</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch12-s3)

<details>
<summary>12.1.1　有效不等式与分数解分离</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch12-s4)


<details>
<summary>整数可行集非空且有限时，线性目标在该集合及其凸包上的最优值相同</summary>

**核心公式**　$`\max_{x\in X}c^\top x=\max_{x\in H}c^\top x`$

**直观理解**　H 是整数方案集 X 的凸包。线性目标在混合方案上取加权平均，平均值不可能超过最好的一项。

**应用例子**　有三件货，每件重 2 吨，车限重 3 吨。合法整车方案最多装 1 件，把任意两份合法方案各取一半，平均仍至多装 1 件。

</details>

<details>
<summary>割要保留全部整数可行点，同时排除当前松弛点</summary>

**核心公式**　$`a^\top x\le b<a^\top\bar x`$

**直观理解**　切掉分数点时，左侧须对每个整数可行点 x 成立，右侧则要让当前松弛点确实越界。

**应用例子**　三件货各 2 吨，限重 3 吨，所有整件方案都满足总件数 ≤ 1。松弛解装了 1 件加半件，正好被这条割排除。

</details>

</details>

<details>
<summary>12.1.2　聚合取整与背包覆盖割</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch12-s5)


<details>
<summary>对 ≤ 型约束作非负组合，若左端在整数可行解上恒为整数，可将右端向下取整</summary>

**核心公式**　$`a^\top x\le\lfloor b\rfloor`$

**直观理解**　将约束按非负权重相加，得到左端不超过 b。若左端在整件方案上必为整数，右端就能向下取整。

**应用例子**　三件货各 2 吨，车限重 3 吨。容量行除以 2 得总件数 ≤ 1.5。若货物不可拆分，就能收紧为至多 1 件。

</details>

<details>
<summary>正重量 0–1 背包中，货物集合 C 的总重若超限，C 中最多选 |C|−1 件</summary>

**核心公式**　$`\sum_{i\in C}x_i\le |C|-1`$

**直观理解**　若一组货 C 的总重已经超限，整件装载时至少得留下一件。其余货物重量为正，无法抵消超重。

**应用例子**　车限重 9 吨，四件货重 4、4、3、2 吨。前三件合计 11 吨，其中最多选 2 件。若取一件 4 吨的和 3、2 吨的两件，整车仍能装 3 件。

</details>

</details>

</details>

<details>
<summary>12.2　列生成与受限主问题</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch12-s6)

<details>
<summary>12.2.1　装载模式与派车模型</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch12-s7)


<details>
<summary>每列对应一种合法装法，最小化总车数并要求每件货恰好运走一次</summary>

**核心公式**　$`\sum_{p\ni i} y_p=1\quad(\forall i)`$

**直观理解**　模式 p 是一辆车能装下的非空货物集合，y 是使用次数。每件货恰好出现一次。实际派车用非负整数次数，线性松弛允许非负小数。

**应用例子**　每件重 2 吨，车限重 4 吨。第一车装货 1 和 2，第二车只装货 3，三件都恰好运一次，共派 2 辆。

</details>

<details>
<summary>受限 LP 最优值不低于完整 LP 最优值，未必是原整数问题的下界</summary>

**核心公式**　$`v_{\mathrm{RMP}}\ge v_{\mathrm{LP}}`$

**直观理解**　受限主问题 RMP 只列出部分装法。对最小化问题，漏掉合装机会可能把费用抬高，甚至超过可执行整数方案。

**应用例子**　三件货每车能装两件。只列单件模式时，松弛也要 3 辆，实际上合装两件再单运一件只需 2 辆，3 不能当下界。

</details>

</details>

<details>
<summary>12.2.2　对偶价格与模式约化成本</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch12-s8)


<details>
<summary>每车成本为 1 时，模式约化成本＝1−车内各件货的对偶价格之和</summary>

**核心公式**　$`\bar c_p=1-\sum_{i\in p}\pi_i`$

**直观理解**　每件货恰好运一次，对应一条等式，对偶价格 π 可正可负。模式 p 的货物价格和若超过一车成本 1，就发现了负约化成本的列。

**应用例子**　当前只能单运，货 1 和货 2 的价格各为 1。若可合装一车，模式约化成本为 1−1−1＝−1，值得加入再求解。

</details>

<details>
<summary>负约化成本说明当前对偶价格不满足该列的约束，退化时加列未必降低最优成本</summary>

**核心公式**　$`\bar c_p<0\iff\sum_{i\in p}\pi_i>1`$

**直观理解**　一车成本为 1，负约化成本说明旧价格通不过新列检查。若存在另一组同值的可行价格，加列后受限 LP 的最低成本仍可不变。

**应用例子**　已有三列单件和合装 1、2 的列，价格 (0.5,0.5,1)。加合装 1、3 的列，约化成本 −0.5。改用 (0,1,1) 仍能证下界 2，旧方案也花 2，故松弛值未降。

</details>

</details>

</details>

<details>
<summary>12.3　分离、定价与最优性证明</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch12-s9)

<details>
<summary>12.3.1　分离找割，背包定价找列</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch12-s10)


<details>
<summary>分离寻找被当前点违反的有效不等式，只查一类割可能遗漏其他割</summary>

**核心公式**　$`a^\top\bar x-b>0`$

**直观理解**　分离要找一条当前点违反的有效上界。只检查两件能否同装，可能漏掉对总件数更强的限制。

**应用例子**　三件各 2 吨，限重 3 吨。各装半件时每对之和都是 1，所有两两限制均通过，总量 1.5 却违反总件数上界 1。

</details>

<details>
<summary>用受限主问题的最优对偶价格，在容量限制下最大化装车货物的价格和</summary>

**核心公式**　$`V=\max_{p\in\mathcal P}\sum_{i\in p}\pi_i`$

**直观理解**　每车成本为 1 时，对所有合乎载重的整件模式 P 做背包定价，选价格和最大的一组。也可让空集参加比较，它的价值为零，不会触发加列。

**应用例子**　三件货各重 2 吨，限重 4 吨。受限列为单件和合装 1、2，最优对偶价格为 (0.5,0.5,1)。合装 1、3 得 1.5，高于车费 1，可加这列。

</details>

<details>
<summary>车费为 1，若受限主问题的最优对偶价格在每种模式内的总和都不超过 1，则完整 LP 已最优</summary>

**核心公式**　$`V\le1\Rightarrow\min_p\bar c_p\ge0`$

**直观理解**　V 是所有装法中最大的价格和。若 V 不超过车费 1，受限最优价格就适用于全部列。给受限最优方案的其他列补零，所得可行解与该对偶同值，足以证优。

**应用例子**　三件货每车至多装两件。各件价格取 0.5，任意一车价值至多 1。三种双件模式各用半次，费用和价格总和同为 1.5。

</details>

</details>

<details>
<summary>12.3.2　完整松弛与整数最优性</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch12-s11)


<details>
<summary>车数必为整数时，可将完整 LP 最优值向上取整得到派车数下界</summary>

**核心公式**　$`v_{\mathrm{IP}}\ge\lceil v_{\mathrm{LP}}\rceil`$

**直观理解**　完整松弛给出下界，实际车数只能取整数。向上取整后仍是下界，若有同值装车计划就能证明整数最优。

**应用例子**　三件货每车最多装两件，完整松弛最低需 1.5 辆车，实际至少派 2 辆。用一辆运两件、另一辆运一件，恰好达到下界。

</details>

<details>
<summary>完整 LP 已证最优，仍可能缺少拼出整数最优方案的列</summary>

**核心公式**　$`v_{\mathrm{IP}}\le v_{\mathrm{IP}}^{R}`$

**直观理解**　只用已有列 R 求整数解会限制选择，若无解，右端按正无穷计。若尚未达到可证优的下界，可能需要在分支节点继续定价。

**应用例子**　三件货各运一次，每车最多两件。只列三种双件模式，各用半次就达完整 LP 下界 1.5。只用这些模式，每辆必装两件，整数辆车只能运偶数件。补一列单件模式即可用两车运完。

</details>

</details>

</details>

<details>
<summary>练习与面试</summary>

- [先做判断 · 整数凸包、互斥约束与已生成列](https://alan200107.github.io/operations-research-done-right_zh/#ch12-s2)
- [动手实验 · 改变载重，枚举全部模式并比较派车数](https://alan200107.github.io/operations-research-done-right_zh/#ch12-s12)
- [课后自测 · 极小覆盖、加列后的成本与定价超时](https://alan200107.github.io/operations-research-done-right_zh/#ch12-s13)
- [面试追问 · 已生成列能否支持全局最优的整数方案](https://alan200107.github.io/operations-research-done-right_zh/#ch12-s14)

</details>

</blockquote>

</details>

<details>
<summary>第 13 章　不可行诊断与独立验解</summary>

[在线阅读](https://alan200107.github.io/operations-research-done-right_zh/#ch13) · [仓库原文](chapters/13.md)

<blockquote>

<details>
<summary>13.1　原始数据、单位与模型索引</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch13-s3)

<details>
<summary>13.1.1　数值容差与整数还原</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch13-s4)


<details>
<summary>统一单位和时间原点，按约定的绝对和相对容差检验连续约束</summary>

**核心公式**　$`v\le\varepsilon_a+\varepsilon_r S`$

**直观理解**　示例规则对上限取超出量与零的较大值为 v，等式取绝对残差。v 与绝对容差同单位，S 取两侧绝对值的较大者，相对容差无量纲。

**应用例子**　限重 100 千克，实测多 0.000003 千克。绝对容差 0.000001 千克、相对容差 10⁻⁸，合计约 0.000002 千克，仍应拒绝。

</details>

<details>
<summary>先检查数值有限且接近合法整数，再取整并复核全部原始约束</summary>

**核心公式**　$`\min_{k\in D}|x-k|\le\varepsilon`$

**直观理解**　先排除非有限值，再看解 x 距离允许的整数集合 D 有多近。即使通过，恢复整数后也须重查资源用量。

**应用例子**　开关读数 0.9999999，取整容差为 0.000001。满开要耗一千万单位资源，取整前恰好用满 9999999 的预算，取整后超出 1。

</details>

</details>

<details>
<summary>13.1.2　工单主键与逐行计数</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch13-s5)


<details>
<summary>按主表生成必做工单，保留没有合格机台的工单并报告冲突</summary>

**核心公式**　$`\sum_{m\in E_j}x_{jm}=1`$

**直观理解**　逐条读取必做工单 j，再查它的合格机台集合 E。即使集合为空，这项交付要求也必须保留。

**应用例子**　主表有甲、乙、丙，资格表没有乙。乙的左端为空和 0，要求 0＝1，暴露了无机可派的工单。

</details>

<details>
<summary>结果按编号逐行计数，提前去重会掩盖重单</summary>

**核心公式**　$`n_j=\mathbf{1}\{j\in J\}`$

**直观理解**　对主表 J 和导出表涉及的所有编号，数它在结果中出现的行数 n。必做单恰好一次，未知编号必须为零。

**应用例子**　主表有甲、乙两单，输出却是甲、甲。总行数还是 2，逐单计数得到甲 2 次、乙 0 次，可同时发现重单和漏单。

</details>

</details>

</details>

<details>
<summary>13.2　冲突证明与不可行诊断</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch13-s6)

<details>
<summary>13.2.1　用 Hall 条件定位资格冲突</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch13-s7)


<details>
<summary>每台机至多接一单时，若某组工单可用的不同机台比工单少，就无法全配</summary>

**核心公式**　$`|S|-|N(S)|>0`$

**直观理解**　工单子集 S 只能使用其合格机台的并集 N(S)。每台至多接一单，机台数少于单量时，至少有一张单无法指派。

**应用例子**　甲、乙都只能用 A，丙可用 B 或 C。总量是三单三机，但甲乙两单合计只有一个位置，至少缺一个。

</details>

<details>
<summary>即便匹配成功，仍须检查治具和工时等额外条件</summary>

**核心公式**　$`\sum_{(i,m)\in M}a_{im}\le k`$

**直观理解**　匹配 M 只解决资格和机台分配。若各单同时开工，还要将各搭配的治具用量 a 加总，与套数 k 比较。

**应用例子**　甲用 A、乙用 B，两台机都合格且不重复。若两单同时各需一套治具，现场只有一套，仍无法按此方案开工。

</details>

</details>

<details>
<summary>13.2.2　删行法与不可约不可行子系统（IIS）</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch13-s8)


<details>
<summary>固定变量域，删行后仍证实不可行才永久移除该行，超时未决则保留</summary>

**核心公式**　$`X(F\setminus\{r\})=\varnothing`$

**直观理解**　固定变量域，从已证无解的约束集 F 试删第 r 行。若剩余约束的可行集 X 仍被证实为空，才剔除这一行。若还存在未决行，不能宣称已得到 IIS。

**应用例子**　同一时段要求至少开 3 台机，现场却最多 2 台。删去电费上限后仍有 3 ≤ 2 的矛盾，故定位冲突时可剔除电费行。

</details>

<details>
<summary>IIS 本身无解，删去其中任一行即可行，但行数未必最少</summary>

**核心公式**　$`X(I\setminus\{r\})\ne\varnothing\quad(r\in I)`$

**直观理解**　不可约冲突 I 本身无解，但每行都不可少。它只保证自身不能再缩减，其他地方可能有更短的矛盾。

**应用例子**　实变量满足 x≤0、x≥1、y≥1、z≥1、y＋z≤1。按顺序试删，关于 x 的两行都能删掉。余下三行删任一条就可行，原来前两行却是更短的冲突。

</details>

<details>
<summary>仅放宽一项容量可恢复可行性时，最小非负松弛量给出容量缺额</summary>

**核心公式**　$`\min s,\quad a^\top x\le b+s,\quad s\ge0`$

**直观理解**　固定其他条件，用非负变量 s 记录还缺的容量。能让问题重新可行的最小增量，就是这一资源的缺口。

**应用例子**　两张必做单只能使用 A，现有名额 1。要满足 2 ≤ 1＋s，至少增加 1 个名额。能否增开还需现场确认。

</details>

</details>

</details>

<details>
<summary>13.3　独立验解与回归测试</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch13-s9)

<details>
<summary>13.3.1　用原始规则复核方案与成本</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch13-s10)


<details>
<summary>从原表验证编号、资格、容量和治具用量，避免复用建模时的筛选逻辑</summary>

**核心公式**　$`\sum_{e\in R}a_e\le k`$

**直观理解**　先核对工单和机台编号、各自出现次数，再到原始资格表中查导出表 R 的每条记录 e。按行累加治具用量 a，与容量 k 比较。

**应用例子**　乙用 A 有 4 元报价，却已撤销资格，必须拒绝。若改用甲配 A、乙配 B，二者各需一套治具，只有一套时也不能通过。

</details>

<details>
<summary>方案可行后再逐行重算费用，与报告值核对</summary>

**核心公式**　$`J_{\mathrm{report}}=\sum_{e\in R}c_e`$

**直观理解**　所有约束通过后，逐条从原始费率表查费用 c 并求和。只比较同一批记录、同一计价规则下的金额。

**应用例子**　合格排法为甲用 B、乙用 A，各 4 元。重算总价 8 元，若报告为 5 元，应查是否误填了松弛下界。

</details>

</details>

<details>
<summary>13.3.2　小例穷举与置换测试</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch13-s11)


<details>
<summary>用穷举建立基准，一致重命名或调整行序应保持最优值</summary>

**核心公式**　$`v^*(\pi D)=v^*(D)`$

**直观理解**　在数据 D 中一致地重命名工单或机器，每个方案都有等价排法。用小例穷举比对两边最低费用，可发现索引错误。

**应用例子**　两单同时做，对角排法花 2 元、要两套治具，交叉排法花 8 元、不用治具。仅有一套时最低费用为 8 元，把机台 A、B 在所有表中对调后仍应为 8 元。

</details>

<details>
<summary>费用不变时放宽容量，最小成本不会上升，比较前须确认两次均已证优</summary>

**核心公式**　$`k'\ge k\Rightarrow v^*(k')\le v^*(k)`$

**直观理解**　其他规则和费用不变时，增加可用套数 k 不会使原方案失效。比较两次已证最优的成本，才能据此判断程序是否有误。

**应用例子**　两单同时做，交叉排法花 8 元、不用治具，对角排法花 2 元、要两套治具。治具从一套增至两套，最低加工成本从 8 元降至 2 元。

</details>

</details>

</details>

<details>
<summary>练习与面试</summary>

- [先做判断 · 漏写约束、资格瓶颈与冲突规模](https://alan200107.github.io/operations-research-done-right_zh/#ch13-s2)

<details>
<summary>动手实验 · 注入漏单、重单、禁配和治具超用错误</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch13-s12)


<details>
<summary>多轮检查前先保存输入行，避免迭代器耗尽后漏查</summary>

**核心公式**　$`R_1=R_2=\cdots=R`$

**直观理解**　不同检查应看见同一份含重复行的记录 R。先把一次性迭代器存成列表，再分别计数、查资格、算费用。若资格表也是迭代器，也要先保存。

**应用例子**　把甲用 B、乙用 A 两行通过 zip 传入，每行 4 元。首轮计数后若迭代器耗尽，次轮会误算为零元。保存列表后能算出 8 元。

</details>

<details>
<summary>先核对每个工单的出现次数，只给通过检查的方案计价</summary>

**核心公式**　$`\forall j\in J,\ n_j=1,\quad N=|J|`$

**直观理解**　原表的每张工单应出现一次，导出总行数 N 也须匹配。随后验机台、资格和共享资源，任一项失败就不计价。

**应用例子**　故意删去乙，只剩甲用 B 一行，乙的次数变为 0。检查器应报告漏单，不能把甲的 4 元当作整批费用。

</details>

</details>

- [课后自测 · 计价舍入、冲突筛选与资格漏查](https://alan200107.github.io/operations-research-done-right_zh/#ch13-s13)
- [面试追问 · 如何核对可行分配表与不可行报告](https://alan200107.github.io/operations-research-done-right_zh/#ch13-s14)

</details>

</blockquote>

</details>

<details>
<summary>第 14 章　商业求解器与模型性能分析</summary>

[在线阅读](https://alan200107.github.io/operations-research-done-right_zh/#ch14) · [仓库原文](chapters/14.md)

<blockquote>

<details>
<summary>14.1　生产线启用的四种等价建模方式</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch14-s3)

<details>
<summary>14.1.1　枚举开机组合验证最小成本</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch14-s4)


<details>
<summary>恰好交付 12 吨，目标为各线固定费与变动费之和最小</summary>

**核心公式**　$`\min\sum_i(c_ix_i+f_iz_i)`$

**直观理解**　x 是产量，z 是开机取 1 的开关。交足订单后，按吨付单价 c，开机另付一次固定费 f。

**应用例子**　12 吨交给 A 做 8 吨、B 做 4 吨。两线单价为 1、2 元，开机费为 18、14 元，共花 8＋8＋18＋14＝48 元。

</details>

<details>
<summary>固定开机组合后按单位费用从低到高生产，比较所有可行组合的成本</summary>

**核心公式**　$`\Delta C=(c_i-c_j)\delta`$

**直观理解**　开机组合已定时，把较贵的 j 线上 δ 吨转给有余量的便宜线 i，固定费不变。各组合都这样分配后再比总价。

**应用例子**　A、B 每吨分别收 1、2 元，A 最多做 8 吨。把分配从 (6,6) 改成 (8,4)，转移 2 吨，省下 2 元。

</details>

</details>

<details>
<summary>14.1.2　大 M、覆盖割与指示约束</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch14-s5)


<details>
<summary>保留物理容量后，可用足够大的 M 或指示约束表达停机即零产量</summary>

**核心公式**　$`0\le x\le u,\quad z=0\Rightarrow x=0`$

**直观理解**　二元开关 z 关闭时产量 x 必为零。若用 x≤Mz 联动，取 M≥容量 u 就不会额外限制开机产量。

**应用例子**　A 线容量 8 吨。加上 x≤100z 或 x≤8z 都能让关机产量归零，开机时最多做 8 吨。若漏掉容量上限，前者却允许做 12 吨。

</details>

<details>
<summary>本例任一条线都无法独立交货，故可添加至少开两条线的覆盖割</summary>

**核心公式**　$`\sum_i z_i\ge2`$

**直观理解**　把所有单线方案逐一排除，便能要求至少开两条线。订单一变，就要重新验证这条割。

**应用例子**　订单 12 吨，A、B、C 单线最多做 8、7、6 吨，至少开两条。订单降至 8 吨后，A 单独生产就够了。

</details>

</details>

</details>

<details>
<summary>14.2　显式松弛、根节点界与最终界</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch14-s6)

<details>
<summary>14.2.1　用等效单价复算连续松弛</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch14-s7)


<details>
<summary>仅用大 M 联动且固定费为正时，等效单价＝单位费＋固定费/M</summary>

**核心公式**　$`c_{\mathrm{eff}}=c+\frac{f}{M}`$

**直观理解**　仅有 x≤Mz 和 0≤z≤1 限制开关 z。产量 x 固定且固定费 f 为正时，最优 z 取 x/M，每吨在单价 c 外只分摊 f/M。

**应用例子**　A 每吨 1 元、开机费 18 元。M 取 100 时每吨相当于 1.18 元，收紧到实际容量 8 后变为 3.25 元。

</details>

<details>
<summary>本例宽松版、紧约束版与加覆盖割版的下界依次为 18、42、333/7</summary>

**核心公式**　$`18<42<\frac{333}{7}<48`$

**直观理解**　第三版中开关之和至少为 2。固定费系数最低为 13 元，A、B 还各多 5、1 元。用紧联动代入，固定费下界为 26 加 A 每吨 5/8 和 B 每吨 1/7 元。

**应用例子**　三版最优产量均为 (8,4,0)，变动费 16 元，固定费分别为 2、26、221/7 元。第三版开关取 (1,4/7,3/7)，距整数最优 48 元差 3/7 元。

</details>

<details>
<summary>直接删除指示约束会丢失启用逻辑，不能据此比较模型松弛强度</summary>

**核心公式**　$`x>0\Rightarrow z=1`$

**直观理解**　只有开机才能生产。若直接删除指示约束，再把开关放宽为连续数，模型甚至允许产出时完全不付开机费。

**应用例子**　A、B 各产 8、4 吨，变动费共 16 元。删掉联动后两个开关都可取 0，凭空少算开机费 18＋14＝32 元。

</details>

</details>

<details>
<summary>14.2.2　Gurobi 的 MIP 日志</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch14-s8)


<details>
<summary>预处理可收紧系数，日志中的根节点界可能高于手写松弛的下界</summary>

**核心公式**　$`z\in\{0,1\},\ x\le\min(Mz,u)\Rightarrow x\le uz`$

**直观理解**　二元开关 z 关闭时非负产量 x 为零，开启时 x 至多为容量 u。预处理可据此收紧系数，日志里的根节点界也可能提高。

**应用例子**　A 的物理上限为 8，联动系数 100 可缩到 8。教材中手写松弛下界为 18 元，日志根节点为 42 元，单凭数值无法确定用了哪种化简。

</details>

<details>
<summary>最小化时 Incumbent 是可行上界，BestBd 是全局下界</summary>

**核心公式**　$`L\le C^\star\le U`$

**直观理解**　最小化时，BestBd 是下界 L，Incumbent 是已知可行成本 U。两者之差限制了还能省多少。

**应用例子**　日志中候选从 61 元降到 48 元，下界仍为 42 元。最优成本夹在 42 与 48 之间，相对间隙为 6÷48＝12.5%。

</details>

</details>

</details>

<details>
<summary>14.3　求解状态、数值验收与冲突排查</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch14-s9)

<details>
<summary>14.3.1　限时返回与原始残差检查</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch14-s10)


<details>
<summary>OPTIMAL 表示容差内最优，超时后有候选解才可读取其数值</summary>

**核心公式**　$`0\le U-C^\star\le U-L`$

**直观理解**　最小化时已知可行成本 U 和有效下界 L，就能限制最优性误差。OPTIMAL 按容差判定，超时可能尚未找到可行解。

**应用例子**　若超时前找到成本 48 元的可行方案，下界为 42 元，就只能保证最多多付 6 元。客户最多接受多付 5 元时，仅凭这份日志还不能发单。

</details>

<details>
<summary>Gurobi 用 SolCount &gt; 0 判断是否有候选解</summary>

**核心公式**　$`\mathrm{SolCount}>0`$

**直观理解**　Gurobi 的 SolCount 记录已有解的数量。限时返回后先查它，再决定能否读取变量值与目标值。

**应用例子**　同样只跑 1 秒，若记录 2 个解，可提取最佳候选复查。若为 0，成本栏留空并转用已验证的备用计划。

</details>

<details>
<summary>开关取整后按实际容量复查产量、交付总量和成本，防止大 M 放大误差</summary>

**核心公式**　$`x_i\le u_i\hat z_i`$

**直观理解**　把接近整数的开关取整，用实际容量 u 复查产量 x，再按原订单重算总量和费用。

**应用例子**　M＝10⁸、z＝10⁻⁷ 时，联动上限是 10 吨，能放过 8 吨产量。把开关取整为 0，实际允许产量为零，应拒绝该方案。

</details>

</details>

<details>
<summary>14.3.2　用 IIS 追查产能冲突</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch14-s11)


<details>
<summary>已证不可行后用 computeIIS 定位订单等式与产能上界的冲突</summary>

**核心公式**　$`D>\sum_i u_i`$

**直观理解**　订单量 D 超过各线容量 u 之和。证实无解后，用 IIS 找出内部少任一项就不再矛盾的一组限制。

**应用例子**　订单 22 吨，三线最多做 8＋7＋6＝21 吨。仅看订单等式与三个容量上界，去掉 A 的上界就能按 9、7、6 吨交付。

</details>

<details>
<summary>局部冲突消除后仍须同步更新变量界和联动系数，再求解整个模型</summary>

**核心公式**　$`x_i\le\min(u_i,M_iz_i)`$

**直观理解**　变量上界 u 和开关联动系数 M 都能限制产量。修改容量后应从同一份数据更新两处，并重解整个模型。

**应用例子**　为完成 22 吨订单，把 A 上限从 8 提到 9，但保留 x≤8z，另两线合计最多 13 吨，总量仍卡在 21 吨。

</details>

</details>

</details>

<details>
<summary>练习与面试</summary>

- [先做判断 · 整数域等价、指示约束与预处理](https://alan200107.github.io/operations-research-done-right_zh/#ch14-s2)
- [动手实验 · 对比松弛值、根节点界、最终界与节点数](https://alan200107.github.io/operations-research-done-right_zh/#ch14-s12)
- [课后自测 · 订单变化、超时发单与开关取整误差](https://alan200107.github.io/operations-research-done-right_zh/#ch14-s13)
- [面试追问 · 推广覆盖割前如何验证有效性与求解性能](https://alan200107.github.io/operations-research-done-right_zh/#ch14-s14)

</details>

</blockquote>

</details>

</blockquote>

</details>

<details>
<summary><strong>第 04 篇　排程与路径优化</strong></summary>

<blockquote>

<details>
<summary>第 15 章　排程理论与目标选择</summary>

[在线阅读](https://alan200107.github.io/operations-research-done-right_zh/#ch15) · [仓库原文](chapters/15.md)

<blockquote>

<details>
<summary>15.1　单机排程的时间指标</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch15-s3)

<details>
<summary>15.1.1　完工时刻、逗留时间与延迟</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch15-s4)


<details>
<summary>逗留时间＝完工时刻−到达时刻</summary>

**核心公式**　$`C_j-r_j=(s_j-r_j)+p_j`$

**直观理解**　工单从到达时刻 r 等到开工时刻 s，再加工 p 个时间单位，到完工时刻 C 为止。排队与加工时长之和就是逗留时间。

**应用例子**　维修单 9 点到店，11 点开工，14 点完成。顾客共等了 5 小时，其中排队 2 小时、加工 3 小时。

</details>

<details>
<summary>延迟＝完工时刻−交期，提前完工时为负</summary>

**核心公式**　$`L_j=C_j-d_j`$

**直观理解**　把交期 d 当成零点看完工时刻 C。延迟 L 为负表示提前，为正表示晚交。

**应用例子**　甲在时刻 1 完工，交期为 10，延迟为 −9。乙在时刻 5 完工，交期为 4，延迟为 1。

</details>

<details>
<summary>同一批工单的到达时刻固定，总逗留时间与总完工时间相差常数</summary>

**核心公式**　$`\sum_j(C_j-r_j)=\sum_j C_j-\sum_j r_j`$

**直观理解**　到达时刻 r 固定，所有排法都从总完工时间中减去同一个常数。两项目标给出相同的优劣顺序。

**应用例子**　两单在 0、2 到达。一张排程的完工时刻之和为 9，另一张为 11，总逗留时间就分别为 7、9，差距仍是 2。

</details>

</details>

<details>
<summary>15.1.2　拖期与按时率</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch15-s5)


<details>
<summary>拖期＝max(0, 延迟)，最大拖期＝max(0, 最大延迟)</summary>

**核心公式**　$`T_{\max}=\max(0,L_{\max})`$

**直观理解**　拖期只计算晚交部分。若所有工单都提前完成，各单延迟均为负，最大拖期仍为零。

**应用例子**　两张订单的延迟为 −3 天和 −1 天，最大延迟为 −1 天，最大拖期为 0。若第二单改成晚交 2 天，最大拖期就变成 2 天。

</details>

<details>
<summary>总拖期相同，按时完成的工单比例仍可能不同</summary>

**核心公式**　$`R=\frac{|\{j:C_j\le d_j\}|}{n}`$

**直观理解**　按时率 R 数的是 n 单中有几单没迟交。总拖期相同，迟交天数集中在哪些订单上会影响比例。

**应用例子**　共 4 单，一单晚 3 天、其余按时，按时率为 75%。若三单各晚 1 天、另一单按时，总拖期仍为 3 天，按时率只剩 25%。

</details>

</details>

</details>

<details>
<summary>15.2　单机排序的相邻交换证明</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch15-s6)

<details>
<summary>15.2.1　最短工时优先 SPT</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch15-s7)


<details>
<summary>单机无换型、不可抢占，独立工单同时就绪且工时固定</summary>

**核心公式**　$`r_j=0,\quad C_j=s_j+p_j`$

**直观理解**　独立工单全在时刻 0 就绪。单机不能抢占、无需换型，固定工时 p 加开工时刻 s 就是完工时刻 C。消除空闲不会推迟完工。

**应用例子**　两单都在 0 就绪，工时 1 和 4。先闲置 2 格再按短、长顺序做，完工时刻为 3、7。去掉空闲变成 1、5，两单都提前。

</details>

<details>
<summary>工单都已就绪且无换型时，交换相邻的长、短单可缩短总完工时间</summary>

**核心公式**　$`\Delta\sum C=p_j-p_i<0`$

**直观理解**　两单独立、工时固定、单机连续加工。交换长单 i 和短单 j 后，两单全部做完的时刻不变，首个完工时刻提前两者的工时差。Δ 表示换后减换前。

**应用例子**　长单用 4 格，短单用 1 格。从时刻 0 连续加工，长单优先的完工时刻之和为 4＋5＝9，短单优先为 1＋5＝6。

</details>

<details>
<summary>消去全部工时逆序对，得到使总完工时间最小的排列</summary>

**核心公式**　$`\sum_j C_j=\sum_{k=1}^n(n-k+1)p_{(k)}`$

**直观理解**　独立工单同时就绪，单机无换型，从 0 连续加工。第 k 位的固定工时影响它和后面所有工单的完工时刻，越短的越应排前。

**应用例子**　三单工时为 1、2、4。按最短工时优先，总完工时间为 3×1＋2×2＋4＝11。反序则为 3×4＋2×2＋1＝17。

</details>

</details>

<details>
<summary>15.2.2　最早交期优先 EDD</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch15-s8)


<details>
<summary>独立工单同时就绪、工时固定、单机无换型且不可抢占，EDD 最小化最大延迟</summary>

**核心公式**　$`\min_\sigma\max_j(C_j-d_j)`$

**直观理解**　按交期 d 从早到晚连续加工。把最坏的交期偏差压到最低，允许多种顺序并列最优。

**应用例子**　甲工时 1、交期 10，乙工时 4、交期 4。从 0 开工，先做乙，两单都能按时。先做甲，乙就要晚 1 格。

</details>

<details>
<summary>交换交期逆序的相邻工单，最大延迟不会增加</summary>

**核心公式**　$`\max(L'_i,L'_j)\le F-d_j`$

**直观理解**　两单独立、同时就绪，单机无换型且工时固定。i 比 j 晚到期，连续做完 i、j 时刻为 F，两单中 j 延迟最大。交换后 j 提前，i 在 F 完工。

**应用例子**　两单工时均为 3，交期分别为 8 和 5。从 0 连续做，先排交期 8 的单，最大延迟为 1。交换后，两单的延迟都是 −2。

</details>

<details>
<summary>最大延迟最小的顺序未必使按时率最高</summary>

**核心公式**　$`R=1-\frac{\#\{j:L_j>0\}}{n}`$

**直观理解**　最大延迟只看交期偏差最大的一单，按时率 R 却让每单各占一票。允许一个长单更晚，有时能让多个短单按时。

**应用例子**　一单工时 5、交期 5，三单工时各 1、交期 6。全在 0 就绪，长单先做时最大延迟为 2、按时率 50%，短单先做则为 3 和 75%。

</details>

</details>

</details>

<details>
<summary>15.3　到达时刻与主动空闲</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch15-s9)

<details>
<summary>15.3.1　分批到达时的固定顺序排程</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch15-s10)


<details>
<summary>最早开工时刻＝max(前单完工时刻, 本单到达时刻)</summary>

**核心公式**　$`s_j=\max(C_{\mathrm{prev}},r_j)`$

**直观理解**　单机无换型、无停机，顺序给定时，必须等前一单完成、当前单到达才能开工。首单把前单完工时刻取为机器可用时刻。

**应用例子**　前单在时刻 4 做完，下一单到 6 才到达，加工需 3 格。最早时刻 6 开工，时刻 9 完成，中间不得不等 2 格。

</details>

<details>
<summary>若提前交付也受罚，尽早开工可能吃亏</summary>

**核心公式**　$`P=a\max(0,d-C)`$

**直观理解**　若比交期 d 每早完工一格收 a 元仓储费，提前完成会增加成本，此时要把等待也纳入决策。

**应用例子**　一张工单交期为 8，工时为 2，仓储费每格 3 元。时刻 0 开工需付 18 元，若无其他冲突，等到时刻 6 开工可免仓储费。

</details>

</details>

<details>
<summary>15.3.2　已知急单到达时刻时的等待决策</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch15-s11)


<details>
<summary>提前留出机台可能降低最大延迟</summary>

**核心公式**　$`L_{\max}=\max_j(C_j-d_j)`$

**直观理解**　不能中断加工时，先做普通单可能堵住即将到达的急单。已知急单到达时刻，才可据此安排主动空闲。

**应用例子**　甲在 0 到达，工时 1、交期 10。乙在 0.5 到达，工时 4、交期 4。先做甲最大延迟为 1，空等半格先做乙则降至 0.5。

</details>

<details>
<summary>各工单的到达时刻、工时与交期给出最大延迟的下界</summary>

**核心公式**　$`L_{\max}\ge\max_j(r_j+p_j-d_j)`$

**直观理解**　每单最快也要在到达时刻 r 后再用 p 格加工。扣掉交期 d 就有延迟下界，某张排程达到该界便证明最优。

**应用例子**　急单在 0.5 到达，工时 4 格，交期 4，最早也要晚 0.5 格。若它到达就开工、其余工单均按时，这张排程的最大延迟 0.5 已是最优。

</details>

</details>

</details>

<details>
<summary>练习与面试</summary>

- [先做判断 · 完工跨度、提前交付与主动等待](https://alan200107.github.io/operations-research-done-right_zh/#ch15-s2)
- [动手实验 · 急单到达时刻对排序的影响](https://alan200107.github.io/operations-research-done-right_zh/#ch15-s12)
- [课后自测 · 排序规则、工单权重与就绪队列](https://alan200107.github.io/operations-research-done-right_zh/#ch15-s13)
- [面试追问 · 优先控制最大延迟的双目标排序](https://alan200107.github.io/operations-research-done-right_zh/#ch15-s14)

</details>

</blockquote>

</details>

<details>
<summary>第 16 章　约束规划与 CP-SAT</summary>

[在线阅读](https://alan200107.github.io/operations-research-done-right_zh/#ch16) · [仓库原文](chapters/16.md)

<blockquote>

<details>
<summary>16.1　工序的时间与前序约束</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch16-s3)

<details>
<summary>16.1.1　固定机台与整数时间区间</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch16-s4)


<details>
<summary>完工时刻＝开工时刻＋固定工时</summary>

**核心公式**　$`e_o=s_o+p_o,\quad I_o=[s_o,e_o)`$

**直观理解**　工序连续占用机台 p 格，从开始时刻 s 算起，结束时刻 e 已经可以交给下一道工序。

**应用例子**　A2 在时刻 2 开工，加工 2 格，只占用第 2、3 格。时刻 4 完工，同一机台可在时刻 4 接单。

</details>

<details>
<summary>工时、释放时刻、交期和停机区间须用同一时间单位</summary>

**核心公式**　$`n=\frac{t}{\Delta t}`$

**直观理解**　选能整除各时长与相对时刻的每格时长 Δt，把实际时间 t 换成整数格数 n。不能把无法整除的工时直接舍去尾数。

**应用例子**　加工需 45 分钟，交期在开班后 2 小时。改用 15 分钟一格，工时是 3 格，交期是时刻 8，原来 1 小时的停机也要改成 4 格。

</details>

</details>

<details>
<summary>16.1.2　前序约束与排程时域</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch16-s5)


<details>
<summary>开工不能早于当前时刻、释放时刻及所有前序完工时刻</summary>

**核心公式**　$`s_o\ge\max(t,r_o),\quad s_o\ge e_u\ (u\prec o)`$

**直观理解**　工序要等到当前时刻 t、释放时刻 r 和所有前序完工时刻 e 中的最晚时刻。即使到了这一步，也须等所有必需资源可用。

**应用例子**　时刻 2 收到急单，D1 在 M1 加工 1 格，D2 随后使用 M2。即使 M2 从时刻 2 就闲着，D2 最早也要到 3 才能开工。

</details>

<details>
<summary>按加权总拖期计罚时，本例可用全部释放并复机的时刻加总工时作时域上界</summary>

**核心公式**　$`H=t_0+\sum_o p_o`$

**直观理解**　设 t₀ 起工序均已释放，机台持续可用。固定最优表的资源顺序，尽早开工不会加重拖期，结束不晚于 t₀ 加最长依赖链的工时。

**应用例子**　M2 在时刻 6 恢复，三道待排工序早已释放，工时 2、3、2。取时域上界 6＋2＋3＋2＝13，足以保留一个最优拖期方案。

</details>

</details>

</details>

<details>
<summary>16.2　CP-SAT 资源约束与目标</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch16-s6)

<details>
<summary>16.2.1　机台互斥与 NoOverlap</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch16-s7)


<details>
<summary>同一机台上的任意两道工序必须有一道先完成，另一道才开工</summary>

**核心公式**　$`e_u\le s_v\ \lor\ e_v\le s_u`$

**直观理解**　两道工序共用一台机时，必须有一道的结束时刻 e 不晚于另一道的开始时刻 s。先后次序由模型选择。

**应用例子**　若同一台机先做 [2,4) 再做 [4,7)，可以首尾相接。把第二道提前到 [3,6)，第 3 格就被重复占用。

</details>

<details>
<summary>把停机作为固定区间加入对应机台</summary>

**核心公式**　$`I_{\mathrm{down}}=[a,a+\ell)`$

**直观理解**　把停机当成不可移动的区间插入对应机台。参数 a 是停机起点，ℓ 是停机时长。

**应用例子**　M2 从时刻 2 停 4 格，固定区间为 [2,6)，时刻 6 可复工。若把长度误填成 6，就多停到时刻 8。

</details>

<details>
<summary>约束传播先排除不可能的顺序，仍有选择时再分支搜索</summary>

**核心公式**　$`s_{\min}+p>a\Rightarrow s\ge b`$

**直观理解**　机台在 [a,b) 停用。工序不可中断，工时 p 为正。若按原开工下界排也赶不及在 a 结束，就只能等到 b 或更晚开工。

**应用例子**　M2 在 [2,6) 停机。重排时刻和 A1 完工时刻都是 2，故 A2 最早也得从 2 起排。工时为 2，赶不及在停机前做完，只能等到 6，完工不早于 8。

</details>

</details>

<details>
<summary>16.2.2　共享治具与加权总拖期</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch16-s8)


<details>
<summary>一道工序同时占机台和治具时，把它的同一区间放入两组互斥约束</summary>

**核心公式**　$`I_o\in\mathcal I_m\cap\mathcal I_g`$

**直观理解**　加工期间需要一套治具时，同一个工序区间 I 同时进入机台 m 和治具 g 的互斥列表，两边必须同步占用。

**应用例子**　A2 在 M2 做 [2,4)，B2 在 M3 做 [3,6)。机台不同，但两者都要同一套治具，时刻 3 到 4 仍有冲突。

</details>

<details>
<summary>每张工单按末道工序的拖期乘权重，求和后最小化</summary>

**核心公式**　$`\min\sum_jw_j\max(0,C_j-d_j)`$

**直观理解**　每张工单只看末道完工时刻 C。超过交期 d 的每格乘以权重 w，按工单累加。

**应用例子**　A 交期 6、权重 3，B 交期 5、权重 1。A 在 4 完工、B 在 7 完工，总罚值为 3×0＋1×2＝2。

</details>

<details>
<summary>交期允许违反，找到可行排程并不保证拖期罚值最小</summary>

**核心公式**　$`J^\star\le J_{\mathrm{feasible}}`$

**直观理解**　交期只用于计罚时，迟交仍可行。任一可行排程只给出最小罚值的上界，还需下界或穷举来证优。

**应用例子**　两单从时刻 2 起共用一套治具。按工时、交期、权重列，A 是 (2,6,3)，B 是 (3,5,1)。连续做 B、A，A 迟 1 格罚 3。改做 A、B，B 迟 2 格只罚 2。

</details>

</details>

</details>

<details>
<summary>16.3　排程的独立可行性检验</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch16-s9)

<details>
<summary>16.3.1　半开区间的相交判据</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch16-s10)


<details>
<summary>两段正时长作业重叠，当且仅当较晚开工时刻早于较早完工时刻</summary>

**核心公式**　$`\max(a,c)<\min(b,d)`$

**直观理解**　区间 [a,b) 与 [c,d) 同时占用的部分，始于较晚的起点，止于较早的终点。两者相等时只交接，没有重叠。

**应用例子**　治具先排 [2,4)，再排 [3,6)。较晚起点为 3，较早终点为 4，因此冲突 1 格。第二道改至时刻 4 开始即可错开。

</details>

<details>
<summary>若清洁只占治具，仅延长治具的占用区间</summary>

**核心公式**　$`e_g=s+p+h,\quad e_m=s+p`$

**直观理解**　工序从 s 加工 p 格，清洁 h 格仅继续占用治具 g。机台 m 可在加工结束时释放，交期也按此时刻核算。

**应用例子**　从 2 加工到 4，再清洁 1 格。机台可在 4 接不需治具的单，下一道需要这套治具的工序最早在 5 开工。

</details>

</details>

<details>
<summary>16.3.2　按资源扫描排程冲突</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch16-s11)


<details>
<summary>先查工序遗漏或重复，再查释放、前序与停机约束</summary>

**核心公式**　$`\#\{i:o_i=o\}=1`$

**直观理解**　按原始清单核对每道待排工序 o 的出现次数，另查多余编号。再查起止时刻是否为整数、释放时刻、前序、工时和停机。

**应用例子**　待排清单为 A2、B2、C2，导出表却是 A2、A2、C2。两张表都是 3 行，逐项计数才会同时查出 A2 重复和 B2 遗漏。

</details>

<details>
<summary>单容量资源按开工排序，若开工早于此前最晚完工则冲突</summary>

**核心公式**　$`s_k<\max_{i<k}e_i\quad(k\ge2)`$

**直观理解**　把单容量资源的正工时区间按起点排序，记住此前最晚的结束时刻。新起点早于这个时刻就有冲突，排好序后扫描一遍即可。

**应用例子**　按顺序读到 [1,8)、[2,3)、[5,6)。即使第二段已经结束，第三段起点 5 仍小于此前最大终点 8，与第一段冲突。

</details>

</details>

</details>

<details>
<summary>练习与面试</summary>

- [先做判断 · 区间相接、治具共享与交期计罚](https://alan200107.github.io/operations-research-done-right_zh/#ch16-s2)
- [动手实验 · 停机与治具冲突的故障注入](https://alan200107.github.io/operations-research-done-right_zh/#ch16-s12)
- [课后自测 · 增配治具、清洁占用与缺失前序](https://alan200107.github.io/operations-research-done-right_zh/#ch16-s13)
- [面试追问 · 用排列穷举核对并行排程最优值](https://alan200107.github.io/operations-research-done-right_zh/#ch16-s14)

</details>

</blockquote>

</details>

<details>
<summary>第 17 章　车辆路径与局部搜索</summary>

[在线阅读](https://alan200107.github.io/operations-research-done-right_zh/#ch17) · [仓库原文](chapters/17.md)

<blockquote>

<details>
<summary>17.1　从单车回路到多车路径</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch17-s3)

<details>
<summary>17.1.1　旅行商问题 TSP 与度约束</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch17-s4)


<details>
<summary>从仓库出发，恰好访问每位客户一次并回仓，最小化总里程</summary>

**核心公式**　$`\min\sum_{i\ne j}c_{ij}x_{ij}`$

**直观理解**　从 i 直接开到 j 时，二元变量 x 取 1，计入里程 c。所有路段必须连成经过每位客户一次的回仓路线。

**应用例子**　仓库在 0，客户在同一直线的 1 至 5 千米处。依次访问再回仓共走 10 千米，恰好达到往返最远客户的下界。

</details>

<details>
<summary>每点一进一出仍允许出现与仓库分离的子环</summary>

**核心公式**　$`\sum_{j\ne i}x_{ij}=\sum_{j\ne i}x_{ji}=1`$

**直观理解**　每点各选一条出边和入边，能保证局部出入次数正确，仍需检查能否从仓库抵达所有客户。

**应用例子**　0→1→2→0 和 3→4→5→3 两圈均满足一进一出。从仓库 0 出发只能送到客户 1、2，另外三位会漏送。

</details>

</details>

<details>
<summary>17.1.2　子环消除与车辆路径问题 VRP</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch17-s5)


<details>
<summary>单车模型要求每个非空客户子集至少有一条弧通往集合外</summary>

**核心公式**　$`\sum_{i\in S,\ j\notin S}x_{ij}\ge1`$

**直观理解**　在每点一进一出的条件下，每个非空客户集合 S 都应有车驶出。若 S 自成一圈，就找不到这条出边。

**应用例子**　路线中出现 3→4→5→3。取 S＝{3,4,5}，离开 S 的边数为 0，违反至少一条的要求，可据此排除这个子环。

</details>

<details>
<summary>多车还须分配客户并逐车核验回仓、载重和访问顺序</summary>

**核心公式**　$`\sum_i q_i y_{ik}\le Q_k`$

**直观理解**　纯送货且不拆单时，客户 i 归车 k 则 y 取 1，否则取 0。逐车累加所负责客户的货量 q，核对容量 Q、访问顺序和回仓。

**应用例子**　两辆车各能装 5 箱，三户要 4、3、2 箱。把前两户分给一车会超载 2 箱。改成一车送 4 箱，另一车送 3＋2 箱，就都装得下。

</details>

</details>

</details>

<details>
<summary>17.2　固定路线的服务时间窗</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch17-s6)

<details>
<summary>17.2.1　正推最早开工与离开时刻</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch17-s7)


<details>
<summary>最早开工＝max(到达时刻, 窗口起点)</summary>

**核心公式**　$`S_j=\max(D_i+\tau_{ij},a_j)`$

**直观理解**　从上站离开的时刻 D 加车程 τ 是到达时刻。若早于本站开窗时刻 a，要等到开窗才能开始服务。

**应用例子**　配送车在第 1 分钟离开前站，行驶 2 分钟抵达，客户从第 5 分钟起收货。车要等 2 分钟，最早第 5 分钟开工。

</details>

<details>
<summary>开工窗口仅限制服务开始时刻，离开时还要加上服务时长</summary>

**核心公式**　$`a_j\le S_j\le b_j,\quad D_j=S_j+p_j`$

**直观理解**　开始时刻 S 必须在开工窗口 [a,b] 内。若服务结束立刻离开，离开时刻 D 等于 S 加服务时长 p，可以晚于 b。

**应用例子**　开工窗口为 [5,6]，服务需 2 分钟。第 5 分钟开始、第 7 分钟离开合规。若合同改为最迟第 6 分钟完成，则晚了 1 分钟。

</details>

</details>

<details>
<summary>17.2.2　倒推最迟开工与等待余量</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch17-s8)


<details>
<summary>最迟开工＝min(本窗上限, 下站最迟开工−本站服务时长−车程)</summary>

**核心公式**　$`B_i=\min(b_i,B_j-p_i-\tau_{ij})`$

**直观理解**　若末站以后没有期限，就从末站窗口上限开始。由下站最迟开工时刻 B 倒扣固定车程 τ 与本站服务时长 p，再与本站窗口上限 b 取较小者。

**应用例子**　本站窗口 [5,9]，下站最迟第 10 分钟开工。若本站服务需 2 分钟、车程 3 分钟，实际最迟要在第 5 分钟开工。

</details>

<details>
<summary>若最早开工晚于最迟开工，该顺序不可行</summary>

**核心公式**　$`w_i=B_i-S_i`$

**直观理解**　车程和服务时长固定、允许等待时，最迟开工时刻 B 减最早开工时刻 S 是等待余量 w。若为负，该顺序无法按时完成。

**应用例子**　本站已开窗，车最早第 6 分钟到达，为赶上下站又须最迟第 5 分钟开工。余量为 −1 分钟，取消所有等待也补不回来。

</details>

</details>

</details>

<details>
<summary>17.3　局部搜索与候选路线验收</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch17-s9)

<details>
<summary>17.3.1　2-opt 反转与里程变化</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch17-s10)


<details>
<summary>切断两条边，将中间客户序列反转后重新连接</summary>

**核心公式**　$`(a,b),(c,d)\to(a,c),(b,d)`$

**直观理解**　切断两处相隔的连接，把 b 到 c 之间的客户访问次序整体反转，再让两端接回原路线。

**应用例子**　原路线为 0→1→3→2→4→5→0。切开 1→3 与 2→4，反转中间的 3、2 后，得到 0→1→2→3→4→5→0。

</details>

<details>
<summary>距离对称时，里程变化＝新接两条边的总长−原两条边的总长</summary>

**核心公式**　$`\Delta=c_{ac}+c_{bd}-c_{ab}-c_{cd}`$

**直观理解**　同一路段正反向等长时，中间各段的费用抵消。只算新接两段减去原来两段，差为负才缩短里程。

**应用例子**　直线路线上把 1→3→2→4 改成 1→2→3→4。新接两段各长 1，原两段各长 2，净变化为 1＋1−2−2＝−2。

</details>

</details>

<details>
<summary>17.3.2　时间窗复查与邻域局部最优</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch17-s11)


<details>
<summary>从改动处往后重查时间窗，可行路线只接受可行且更短的反转</summary>

**核心公式**　$`\Delta<0,\quad a_j\le S^{\prime}_j\le b_j\ \forall j`$

**直观理解**　从可行方案出发，候选要缩短路线，还得从改动处重新推算各站开工时刻，检查是否都在窗口内。

**应用例子**　直线上各点坐标即编号，每分钟走 1 格，时刻 0 出发，服务耗时为零。0241350 改成 0231450，里程从 16 降到 14，客户 4 到达时刻却从 4 变成 8，超过上限 4。

</details>

<details>
<summary>遍历所有反转均无改进，只能证明在该邻域内局部最优</summary>

**核心公式**　$`D(r)\le D(s)\quad\forall s\in N(r)`$

**直观理解**　N(r) 包含对可行路线 r 做一次反转所得的全部可行路线。没有更短的邻居，仍可能有必须多次改线才到达的更短路线。

**应用例子**　对称路网中，边 01、02 长 3，14 长 4，其余长 2。回路 012340 长 11，单次反转都不更短，但 031240 只长 10。

</details>

<details>
<summary>一次扫描有 O(n²) 个候选，逐站验时最坏需 O(n³) 时间</summary>

**核心公式**　$`\binom{n}{2}\,O(n)=O(n^3)`$

**直观理解**　从 n 个客户中选反转段的两个端点，候选数按平方增长。若每次都要检查所有客户的时间窗，还要再乘 n。

**应用例子**　100 位客户有 4,950 对端点。若每个候选都重查 100 站，一轮就要核对 495,000 个站次。

</details>

</details>

</details>

<details>
<summary>练习与面试</summary>

- [先做判断 · 连通性、出发时刻与改线效果](https://alan200107.github.io/operations-research-done-right_zh/#ch17-s2)

<details>
<summary>动手实验 · 改线前后的里程与到达时刻</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch17-s12)


<details>
<summary>核对仓库起终点、客户编号和访问次数，再比较里程和到达时刻</summary>

**核心公式**　$`v_0=v_{n+1}=0,\quad N_i=1`$

**直观理解**　仓库编号为 0。先核对起终点，再检查中间恰好是客户名单，每位客户的访问次数 N 都为 1，最后才计算里程。

**应用例子**　客户编号为 1 至 5。路线 0→1→2→2→4→5→0 虽然回到仓库，也有 5 次客户访问，但重复 2、漏掉 3，应拒绝。

</details>

</details>

- [课后自测 · 子环拼接、等待余量与有向距离](https://alan200107.github.io/operations-research-done-right_zh/#ch17-s13)
- [面试追问 · 时间先后约束能否排除子环](https://alan200107.github.io/operations-research-done-right_zh/#ch17-s14)

</details>

</blockquote>

</details>

</blockquote>

</details>

<details>
<summary><strong>第 05 篇　不确定性与序贯决策</strong></summary>

<blockquote>

<details>
<summary>第 18 章　报童模型与预测损失</summary>

[在线阅读](https://alan200107.github.io/operations-research-done-right_zh/#ch18) · [仓库原文](chapters/18.md)

<blockquote>

<details>
<summary>18.1　单期报童模型的成本与观测</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch18-s3)

<details>
<summary>18.1.1　期望利润与非对称损失</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch18-s4)


<details>
<summary>需求为期望有限的非负整数，售价 &gt; 进价 &gt; 残值，缺货时订单流失</summary>

**核心公式**　$`\pi=p\min(q,D)+v(q-D)^+-cq`$

**直观理解**　订量 q 和需求 D 均为非负整数，需求均值有限。每卖一件收 p，余货每件回收 v，所有订货都要付进价 c。上标加号表示取正部。

**应用例子**　单价 10 元、进价 3 元、残值 1 元。备货 5 件，需求 3 件，卖出 3 件、剩下 2 件，利润为 30＋2−15＝17 元。

</details>

<details>
<summary>单位缺货损失＝售价−进价，单位过量损失＝进价−残值</summary>

**核心公式**　$`c_u=p-c,\quad c_o=c-v`$

**直观理解**　少备一件会损失原可赚到的毛利，多备一件只能回收残值。分别用售价 p、进价 c 和残值 v 计算这两笔损失。

**应用例子**　一份早餐售价 10 元、进价 1 元，卖不掉就报废。缺货每份损失 9 元，积压每份损失 1 元，少备一份代价更高。

</details>

<details>
<summary>相对已知需求时的利润，期望损失最小等价于期望利润最大</summary>

**核心公式**　$`L=(p-c)D-\pi`$

**直观理解**　售价 p 高于进价 c，进价高于残值。若已知需求 D，按需进货能赚到全部毛利。理想利润与实际订量无关，且需求均值有限，故可比较期望。

**应用例子**　需求 7 件，每件售价 10 元、进价 1 元。按需进货可赚 63 元，只备 2 件赚 18 元，机会损失为 45 元。

</details>

</details>

<details>
<summary>18.1.2　售罄造成需求右删失</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch18-s5)


<details>
<summary>销量＝min(需求, 备货量)，售罄时只知道需求下界</summary>

**核心公式**　$`S=\min(D,q)`$

**直观理解**　在无损耗且库存始终可售时，销量 S 取决于需求 D 和备货量 q 中较小者。售罄只说明需求至少达到备货量。

**应用例子**　货架每天只放 2 件。来 2 位顾客和来 7 位顾客都可能记录为卖出 2 件，单凭这个销量无法知道有几位没买到。

</details>

<details>
<summary>备货量固定时，直接删除售罄日会丢掉达到或超过备货量的需求</summary>

**核心公式**　$`S<q\iff D<q`$

**直观理解**　没有损耗或补货时，销量 S 是需求 D 和备货量 q 的较小者。只保留没卖完的日子，就只观察到需求低于 q 的样本。

**应用例子**　每天备 5 件，三天真实需求为 2、3、7，记录销量为 2、3、5。删掉售罄日，剩余均值为 2.5，真实需求均值却是 4。

</details>

</details>

</details>

<details>
<summary>18.2　边际差分与最优订货量</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch18-s6)

<details>
<summary>18.2.1　离散凸性与临界分位数</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch18-s7)


<details>
<summary>单位缺货损失 cᵤ、过量损失 cₒ 均为正，临界比例 α＝cᵤ/(cᵤ＋cₒ)</summary>

**核心公式**　$`\alpha=\frac{c_u}{c_u+c_o}`$

**直观理解**　缺货每件损失 cᵤ，积压每件损失 cₒ，两者均为正。缺货在两种损失中的占比越大，目标分位数越高。

**应用例子**　缺货损失 9 元、积压损失 1 元，目标分位数为 90%。若两种损失都翻倍，仍是 18÷20＝90%，最优订量集合不变。

</details>

<details>
<summary>多订一件的期望损失增量为 (cᵤ＋cₒ) P(需求 ≤ q) − cᵤ，随订量 q 不减</summary>

**核心公式**　$`\Delta G(q)=(c_u+c_o)F(q)-c_u`$

**直观理解**　需求与订量都是整数。多订一件，以概率 F(q) 滞销，否则能补一件缺货。订量 q 增大时，滞销概率和期望损失增量都不减。

**应用例子**　单位缺货损失 9 元、积压损失 1 元。若订 2 件能满足需求的概率为 80%，再订一件的期望损失变化为 10×0.8−9＝−1 元。

</details>

<details>
<summary>最小最优订量是使 P(需求 ≤ q) ≥ α 的最小非负整数 q</summary>

**核心公式**　$`q_*=\min\{q\ge0:F(q)\ge\alpha\}`$

**直观理解**　需求为均值有限的非负整数，缺货与积压的单位损失均为正常数。不限量时，累计概率 F(q) 首次达到或超过临界比例 α，再多订一件就不再省钱。

**应用例子**　五个等概率需求为 2、2、2、2、7。目标为 90% 时，订 6 件只能覆盖 80%，订 7 件才覆盖全部，所以取 7。

</details>

</details>

<details>
<summary>18.2.2　离散分布的并列最优区间</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch18-s8)


<details>
<summary>设 F(q) 为需求不超过 q 的概率，F(−1)＝0</summary>

**核心公式**　$`F(q)=\Pr(D\le q),\quad F(-1)=0`$

**直观理解**　累计概率 F 把所有不超过 q 的需求情景加起来，需求非负保证从 −1 开始时累计概率为零。

**应用例子**　若需求为 0、2、7 件的概率分别为 10%、70%、20%，则 F(−1)＝0，F(0)＝0.1，F(2)＝0.8。

</details>

<details>
<summary>非负整数订量 q 无其他限制时，最优当且仅当 F(q−1) ≤ α ≤ F(q)</summary>

**核心公式**　$`F(q-1)\le\alpha\le F(q)`$

**直观理解**　需求为均值有限的非负整数，两种单位损失均为正常数。F 为累计概率，取 F(−1)＝0。临界比例 α 被两侧概率夹住时，增减一件都不会更省，等号允许并列。

**应用例子**　需求为 2 或 7，概率分别为 80%、20%。临界比例为 90% 时，F(6)＝0.8，F(7)＝1，只有订 7 件最优。

</details>

<details>
<summary>需求仅为 2 或 7 且 P(需求＝2)＝α 时，2 至 7 都最优</summary>

**核心公式**　$`F(q)=\alpha\Rightarrow G(q+1)=G(q)`$

**直观理解**　若累计概率 F 在多个整数点等于临界比例，每多订一件的净期望损失增量都为零，最优区间还包括最后多订的那一件。

**应用例子**　需求 2、7 的概率为 0.8、0.2，缺货每件损失 4 元、积压每件损失 1 元。从订 2 件逐件加到 7 件，每步净增 0 元，期望损失均为 4 元。

</details>

</details>

</details>

<details>
<summary>18.3　预测误差与决策损失</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch18-s9)

<details>
<summary>18.3.1　均值、中位数与分位数的目标</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch18-s10)


<details>
<summary>实数点预测按平方误差选均值，按绝对误差选中位数，按非对称线性损失选分位数</summary>

**核心公式**　$`\Pr(D<q)\le\tfrac12\le\Pr(D\le q)`$

**直观理解**　需求 D 的二阶矩有限时，均值使期望平方误差最小。中位数使期望绝对误差最小。若订货量必须为整数，实数预测未必能直接用。

**应用例子**　需求样本为 2、2、2、2、7。按平均绝对误差选 2，按平方误差选 3，若缺货与积压单位损失比为 9 比 1，则选 7。

</details>

<details>
<summary>五天例中，订 2 件比订 7 件绝对误差更小，期望损失却更大</summary>

**核心公式**　$`G(q)=9E[(D-q)^+]+E[(q-D)^+]`$

**直观理解**　单位缺货损失为 9，积压损失为 1。把短缺和剩余件数分别计价，预测误差小的订量也可能更贵。

**应用例子**　五天需求为 2、2、2、2、7。每天备 2 件，平均绝对误差 1，日均损失 9 元。改备 7 件，误差升至 4，损失却降到 4 元。

</details>

</details>

<details>
<summary>18.3.2　分位数回归与样本外检验</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch18-s11)


<details>
<summary>分位数回归的检查损失对低估和高估分别按 α 和 1−α 计罚</summary>

**核心公式**　$`\rho_\alpha(u)=\alpha u^++(1-\alpha)(-u)^+`$

**直观理解**　令误差 u 等于需求减预测。正误差代表低估，每件罚 α，负误差代表高估，每件罚 1−α。上标加号表示只取正部。

**应用例子**　目标分位数为 90%，实际需求 5 件。预测 3 件时低估 2 件，损失 1.8。预测 7 件时高估 2 件，损失只有 0.2。

</details>

<details>
<summary>用下单前可知的信息估计分位数，再用后续需求评估实际成本</summary>

**核心公式**　$`\bar L=\frac1n\sum_{t=1}^n L(q_t,D_t)`$

**直观理解**　用下单前的信息定出订量 q，再拿后续 n 天实际需求 D 计算平均损失。分组也只能用当时已经知道的特征。

**应用例子**　用上月记录决定每天备 7 件。本月前两天完整需求为 2、7，积压每件损失 1 元。两天都没缺货，日均损失为 (5＋0)÷2＝2.5 元。

</details>

</details>

</details>

<details>
<summary>练习与面试</summary>

- [先做判断 · 预测目标、售罄记录与损失缩放](https://alan200107.github.io/operations-research-done-right_zh/#ch18-s2)
- [动手实验 · 缺货代价变化与整数分位数跳跃](https://alan200107.github.io/operations-research-done-right_zh/#ch18-s12)
- [课后自测 · 缺货补偿、销量删失与整箱订货](https://alan200107.github.io/operations-research-done-right_zh/#ch18-s13)
- [面试追问 · 按天与按件衡量需求满足率](https://alan200107.github.io/operations-research-done-right_zh/#ch18-s14)

</details>

</blockquote>

</details>

<details>
<summary>第 19 章　动态规划与容量机会成本</summary>

[在线阅读](https://alan200107.github.io/operations-research-done-right_zh/#ch19) · [仓库原文](chapters/19.md)

<blockquote>

<details>
<summary>19.1　动态规划（DP）的状态与信息集</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch19-s3)

<details>
<summary>19.1.1　报价前后与状态充分性</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch19-s4)


<details>
<summary>报价前记日期和余票，接单时还须知道当前报价</summary>

**核心公式**　$`(t,k)\longrightarrow(t,k,r)`$

**直观理解**　若来电规律只随日期变化，售票前用日期 t 和余票 k 描述状态。来电后还要看报价 r，决定是否卖一张。

**应用例子**　第 2 天剩 1 张票，保留到明天值 50 元。今天收到 70 元报价就卖，收到 40 元则留票，无人来电时也保留。

</details>

<details>
<summary>合并历史须保证可选动作一致，同一动作的收益与转移条件分布相同</summary>

**核心公式**　$`P(R,S'\mid h,a)=P(R,S'\mid h',a)`$

**直观理解**　合并历史 h 和 h′ 要求可选动作相同。给定动作 a，新增收入 R 和下个状态 S′ 的联合分布也要相同。

**应用例子**　此前收过 80 元或 120 元。若同一天均剩 1 张、未来来电规律相同，可共用余票价值。若团体询价使明日来电率从 20% 升到 90%，就要区分。

</details>

</details>

<details>
<summary>19.1.2　情景树与信息到达顺序</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch19-s5)


<details>
<summary>今天接单时尚不知道明天是否来人，不能按明天的结果选择今天的动作</summary>

**核心公式**　$`V=\max\{60,100p\}`$

**直观理解**　末张票今天卖就拿 60 元。若拒绝，明天以概率 p 卖出 100 元，否则票过期，残值为零。目标是期望收入最大。

**应用例子**　明天来电概率为 50%，保留余票只值 50 元。今天卖可确定收入 60 元，期望多收 10 元。

</details>

<details>
<summary>逐情景先取最大再平均，可能高估可实现的期望收入</summary>

**核心公式**　$`E[\max(X,Y)]\ge\max(E[X],E[Y])`$

**直观理解**　逐个情景挑较高收入，相当于先看到结果再行动。若今天必须决定，能比较的只有两个动作各自的期望收入。

**应用例子**　末张票今天报价 60 元，明天一半概率有人出 100 元。若预知未来，平均可收 80 元。实际今天就得选，最多期望收 60 元。

</details>

</details>

</details>

<details>
<summary>19.2　有限期价值函数与逆向递推</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch19-s6)

<details>
<summary>19.2.1　Bellman 方程与终端条件</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch19-s7)


<details>
<summary>销售期结束且空位无残值，或余票售罄时，未来票款收入为零</summary>

**核心公式**　$`V_{T+1}(k)=V_t(0)=0`$

**直观理解**　V 表示未来还能获得的收入。销售期共 T 天，过期空位无残值，或余票 k 已为零时，都没有后续收入。

**应用例子**　最后一天有 1 张票，以 50% 概率收到 100 元报价。售出或过期后收入都不再增加，今天来电前这张票值 50 元。

</details>

<details>
<summary>收到单张报价 r 且余票 k ≥ 1 时，在接单与拒单的期望收入间取较大值</summary>

**核心公式**　$`\max\{V(k),r+V(k-1)\}`$

**直观理解**　未来来电独立于今天。明天有 k 张的最优期望收入记为 V(k)。拒绝保留 V(k)，接受则拿到票款 r，明天少一张。

**应用例子**　明天最多只有一位买家，留 1 张或 2 张的期望收入都为 50 元。今天还剩 2 张，收到 70 元报价，卖出一张的总期望收入为 120 元。

</details>

<details>
<summary>余票 k ≥ 1 时，报价前的价值为 (1−p)V(k)＋p max{V(k), r＋V(k−1)}</summary>

**核心公式**　$`V_t(k)=V(k)+p\max\{0,r-\Delta\}`$

**直观理解**　今天有 k 张票，来电概率为 p，各日来电独立。明天留 k 张值 V(k)，少留一张损失 Δ。收到高于 Δ 的单张报价 r 才有增益。

**应用例子**　明天留 1 张值 50 元，留 0 张值 0 元。今天有一半概率收到 70 元报价。来电前余票价值为 50＋0.5×(70−50)＝60 元。

</details>

</details>

<details>
<summary>19.2.2　容量机会成本与接单门槛</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch19-s8)


<details>
<summary>机会成本＝明天保留全部余票的价值−少留一张时的价值</summary>

**核心公式**　$`\Delta(k)=V(k)-V(k-1)`$

**直观理解**　卖掉一张票，就放弃了明天多持有一张票带来的收益。要在同一天比较余量相邻的两种情况。

**应用例子**　明天只有一次机会，半数概率卖 100 元。留 0、1、2 张分别值 0、50、50 元。卖末张机会成本为 50 元，卖两张中的一张则为 0 元。

</details>

<details>
<summary>有票时，单张报价达到这一边际价值就接单，不能用每张票的平均价值替代</summary>

**核心公式**　$`r\ge\Delta(k),\quad k\ge1`$

**直观理解**　还剩 k 张，卖出一张损失的未来期望收入为 Δ。单张报价 r 至少补回 Δ 就接，平局约定接受。平均票值会掩盖空余容量。

**应用例子**　留 1 张或 2 张都值 50 元。还剩 2 张时，平均票值为 25 元，卖一张的机会成本却是 0 元。报价 20 元也值得接。

</details>

</details>

</details>

<details>
<summary>19.3　价值表与策略执行</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch19-s9)

<details>
<summary>19.3.1　三天售票的价值表</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch19-s10)


<details>
<summary>按日期倒推每种余量的最大期望收入</summary>

**核心公式**　$`V_2(2)=0.5(70+50)+0.5(50)`$

**直观理解**　从最后一天倒推。无人来电时保留全部余票，来电时比较拒单价值与票款加成交后的剩余价值，取较高者。

**应用例子**　第 3 天留 1 或 2 张都值 50 元。第 2 天剩 2 张，有一半概率收到 70 元报价。来电就卖一张，合计值 120 元，否则值 50 元，平均 85 元。

</details>

<details>
<summary>多留一张票的价值取决于还剩几张，不能直接累加未来各天的期望报价</summary>

**核心公式**　$`\Delta_2(2)=V_2(2)-V_2(1)`$

**直观理解**　保留全部余票的价值包含少留一张也能赚到的收入。先扣掉这部分，才得到卖掉一张损失的未来价值。

**应用例子**　未来两天各有一半概率分别收到 70、100 元的单张报价，来电独立，过期无残值。两张共值 85 元，一张仍值 60 元。今天卖掉两张中的一张只损失 25 元。

</details>

</details>

<details>
<summary>19.3.2　滚动存储与多张票的接单门槛</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch19-s11)


<details>
<summary>按天数 T、容量 K 倒推需 O(TK) 时间，只求期初价值可保留两行</summary>

**核心公式**　$`T_{\mathrm{DP}}=O(TK),\ S_{\mathrm{DP}}=O(K)`$

**直观理解**　T 天、容量 K 的单票模型，每格只需查询下一天的两个值。只求期初价值时，写完一行即可复用旧行。

**应用例子**　销售 30 天，初始容量 100 张。完整倒推需更新 3,000 个正余量格子。把余量 0 也算上，两行共存 202 个值即可。

</details>

<details>
<summary>逐日执行可按日期和余量保存接单门槛</summary>

**核心公式**　$`b_t(k)=V_{t+1}(k)-V_{t+1}(k-1)`$

**直观理解**　保存日期 t、余票 k 对应的接单门槛 b。在线收到报价后，按当天真实余票查表，避免第一天就写死后续动作。

**应用例子**　同一天若余票 1 张，门槛为 60 元，若余票 2 张，门槛为 25 元。收到 40 元报价时，前者应拒绝，后者应接受。

</details>

<details>
<summary>容量足够时，整单票款与售出前后两种余量的未来价值之差比较</summary>

**核心公式**　$`R\ge V(k)-V(k-b),\quad k\ge b`$

**直观理解**　整单买 b 张，先核对库存 k 足够，再比较整单票款 R 与售前售后的价值差。每卖一张，机会成本都可能变化。

**应用例子**　留 2、1、0 张分别值 85、60、0 元。两张一起卖，机会成本为 25＋60＝85 元。整单报价 70 元应拒绝。

</details>

</details>

</details>

<details>
<summary>练习与面试</summary>

- [先做判断 · 未来来电、状态合并与边际价值](https://alan200107.github.io/operations-research-done-right_zh/#ch19-s2)
- [动手实验 · 最后一天来电概率对接单门槛的影响](https://alan200107.github.io/operations-research-done-right_zh/#ch19-s12)
- [课后自测 · 空位残值、团体询价与多张售票](https://alan200107.github.io/operations-research-done-right_zh/#ch19-s13)
- [面试追问 · 多维容量与状态空间增长](https://alan200107.github.io/operations-research-done-right_zh/#ch19-s14)

</details>

</blockquote>

</details>

<details>
<summary>第 20 章　随机规划与鲁棒优化</summary>

[在线阅读](https://alan200107.github.io/operations-research-done-right_zh/#ch20) · [仓库原文](chapters/20.md)

<blockquote>

<details>
<summary>20.1　情景决策与信息价值</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch20-s3)

<details>
<summary>20.1.1　非预见性约束与情景树</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch20-s4)


<details>
<summary>可见历史相同的情景必须共用同一决策</summary>

**核心公式**　$`h_t^i=h_t^j\Rightarrow q_t^i=q_t^j`$

**直观理解**　在时刻 t 做决定时，若情景 i 和 j 的可见历史 h 一样，策略就不能用未来差异选择不同的预订量 q。

**应用例子**　明天需求可能是 4 或 10。今天签约时还不能区分两种情景，所以只能签一个数量，不能按明天的实际需求分别签 4 和 10。

</details>

<details>
<summary>需求揭晓前共用预订量，揭晓后可分情景安排加急量</summary>

**核心公式**　$`q_4=q_{10},\quad y_d=(d-q)^+`$

**直观理解**　预订量 q 在签约时确定，加急量 y 到需求 d 揭晓后才决定。要求全部交付，加急单价为正且供应充足，最省钱的做法是只补正缺口。

**应用例子**　今天统一预订 4 单位。如果明天需求为 4，无须加急。如果需求为 10，再买 6 单位。把两种加急量强行设成一样会限制补救。

</details>

</details>

<details>
<summary>20.1.2　完美信息的期望价值（EVPI）</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch20-s5)


<details>
<summary>完美信息价值＝事先签约的最低期望成本−预知需求时的期望最优成本</summary>

**核心公式**　$`\mathrm{EVPI}=C_0-C_1`$

**直观理解**　预订每单位 2 元，不退费。需求揭晓后可每单位 5 元加急补足。签约前未知需求与预知需求的最低期望成本分别为 C₀ 和 C₁。

**应用例子**　需求 4、10 的概率为 80%、20%，知情时分别花 8、20 元，平均 10.4 元。事先签约最少平均花 14 元，完美信息值 3.6 元。

</details>

<details>
<summary>合同和行动集合不变时，完美信息价值是风险中性买方愿付的信息费上限</summary>

**核心公式**　$`f\le\mathrm{EVPI}`$

**直观理解**　合同和可选行动不变时，任何只提供预测的服务最多达到完美信息的效果。只看期望成本的买方可据此限制信息费 f。

**应用例子**　没有预测时平均成本为 14 元，预知需求时为 10.4 元。若预测服务收费 4 元，即使全猜对，合计 14.4 元也不划算。

</details>

</details>

</details>

<details>
<summary>20.2　两阶段随机规划与补救</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch20-s6)

<details>
<summary>20.2.1　预订与加急的线性规划</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch20-s7)


<details>
<summary>各情景的预订量＋加急量 ≥ 对应需求，变量均非负</summary>

**核心公式**　$`q+y_d\ge d,\quad q,y_d\ge0`$

**直观理解**　预订单 q 和情景 d 下的加急量 y 共同覆盖需求。每一种必须履约的情景都要单独验证，不能只满足平均需求。

**应用例子**　若先订 5 单位，低需求 4 可直接交付，高需求 10 还得补 5。只补 4 时，高需求情景就少交 1 单位。

</details>

<details>
<summary>最小化一次预订费与按情景概率加权的加急费之和</summary>

**核心公式**　$`\min\ 2q+5\sum_d p_d y_d`$

**直观理解**　预订费在需求揭晓前已经确定，只付一次。加急费取决于补货量 y，按各情景概率 p 加权。

**应用例子**　每单位预订 2 元、加急 5 元。先订 4 单位，只有 20% 的日子要再买 6 单位，平均支出为 8＋0.2×5×6＝14 元。

</details>

<details>
<summary>每单位预订费 2 元、加急费 5 元。加急量有上限时须逐情景检查可行性</summary>

**核心公式**　$`q\ge\max_d(d-\bar y)`$

**直观理解**　加急量最多为 ȳ 时，最坏需求也必须能交付。即使高需求很罕见，硬交付要求仍会给预订量 q 设下界。

**应用例子**　最高需求 10 单位，每天最多加急 3 单位。至少得预订 7 单位，若只订 6，最多交付 9 单位。

</details>

</details>

<details>
<summary>20.2.2　期望成本的分段斜率</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch20-s8)


<details>
<summary>预订量位于 (4, 10) 时，期望成本斜率＝2−5×高需求概率</summary>

**核心公式**　$`C'(q)=2-5p,\quad 4<q<10`$

**直观理解**　需求为 4 或 10，产能可分割。在两者之间，每单位预订花 2 元，仅在概率为 p 的高需求情景下省加急费 5 元。计算增量时不能跨过分段端点。

**应用例子**　高需求概率为 20% 时，每多订一单位平均多花 1 元。若升到 60%，反而平均省 1 元。概率为 40% 时，这一段成本持平。

</details>

<details>
<summary>相对最优预订策略，按均值预订多花 1.2 元，预知需求能省 3.6 元</summary>

**核心公式**　$`15.2-14=1.2,\quad14-10.4=3.6`$

**直观理解**　预订每单位 2 元，不退费，加急每单位 5 元，产能可分割。两项差额都以事前最优策略为基准，分别衡量按均值签约的损失与提前获知需求的收益。

**应用例子**　需求 4 和 10 的概率为 80%、20%。按均值订 5.2 单位平均花 15.2 元，最优订 4 单位花 14 元，预知需求只需 10.4 元。

</details>

</details>

</details>

<details>
<summary>20.3　鲁棒优化与最坏预算约束</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch20-s9)

<details>
<summary>20.3.1　区间不确定性与最坏成本</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch20-s10)


<details>
<summary>需求 d 在 [4, 10] 内。选预订量 q ≥ 0，使成本 2q＋5 max(0,d−q) 的最大值最小</summary>

**核心公式**　$`\min_{q\ge0}\max_{4\le d\le10} C(q,d)`$

**直观理解**　先固定预订量 q，再在允许需求 d 中找总成本 C 最高的情况。比较这些最坏成本，选择最能控制支出的预订量。

**应用例子**　预订每单位 2 元，加急 5 元。需求在 4 到 10 之间时，订 4 最坏要花 8＋5×6＝38 元。订 8 最坏只需 16＋5×2＝26 元。

</details>

<details>
<summary>本例成本随需求单调不减，最坏值可在区间上端取得</summary>

**核心公式**　$`C(q,d)=2q+5\max(0,d-q)`$

**直观理解**　预订量 q 固定，多出的需求 d 只会增加加急量或使其不变。没有余量处置费时，区间右端一定能取到最坏成本。

**应用例子**　先订 8 单位。需求为 4 或 8 都花 16 元，需求为 10 则花 26 元。若需求只在 4 至 10 之间，检查 10 就能算出最高支出。

</details>

<details>
<summary>本例预订 10 单位可把最坏成本降至最低，为 20 元</summary>

**核心公式**　$`W(q)=\max(2q,50-3q)`$

**直观理解**　最高需求 10，预订每单位 2 元，加急每单位 5 元。订量增加至 10 前，最坏成本 W 的斜率为 −3，超过 10 后斜率为 2。

**应用例子**　比较预订 9、10、11 单位，最坏支出分别为 23、20、22 元。两段直线在 10 处相交，最低的最坏支出为 20 元。

</details>

</details>

<details>
<summary>20.3.2　最坏支出上限与期望成本权衡</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch20-s11)


<details>
<summary>约束每一种可能需求下的总支出，再按给定概率最小化期望成本</summary>

**核心公式**　$`\min E[C(q,D)],\quad W(q)\le B`$

**直观理解**　预订每单位 2 元，不退费，加急每单位 5 元。先按最坏支出 W 筛掉超过预算 B 的订量，再用需求概率比较其余方案的平均成本。

**应用例子**　预算 26 元，最高需求 10，须订 8 至 13 单位。若需求 4 和 10 的概率为 80%、20%，预算内平均成本随订量递增，订 8 平均花 18 元，订 10 花 20 元，选 8。

</details>

<details>
<summary>若预算低于可达到的最小最坏成本，则无可行方案</summary>

**核心公式**　$`B<\min_{q\ge0}W(q)`$

**直观理解**　预算 B 若连所有方案中最低的最坏支出都覆盖不了，就无法同时满足预算承诺和每种情景的交付要求。

**应用例子**　最高需求 10 单位，预订每单位 2 元，加急更贵。即使提前订足 10 单位也要 20 元。每日预算只有 19 元，就得重谈预算或供货价格。

</details>

</details>

</details>

<details>
<summary>练习与面试</summary>

- [先做判断 · 签约时点、补救选择与情景概率](https://alan200107.github.io/operations-research-done-right_zh/#ch20-s2)
- [动手实验 · 高需求概率与并列最优预订量](https://alan200107.github.io/operations-research-done-right_zh/#ch20-s12)
- [课后自测 · 加急限额、预报定价与情景变量](https://alan200107.github.io/operations-research-done-right_zh/#ch20-s13)
- [面试追问 · 预算承诺的适用范围与检验](https://alan200107.github.io/operations-research-done-right_zh/#ch20-s14)

</details>

</blockquote>

</details>

</blockquote>

</details>

<details>
<summary><strong>第 06 篇　动态优化与系统评估</strong></summary>

<blockquote>

<details>
<summary>第 21 章　离散事件与动态重排</summary>

[在线阅读](https://alan200107.github.io/operations-research-done-right_zh/#ch21) · [仓库原文](chapters/21.md)

<blockquote>

<details>
<summary>21.1　现场事实与策略可见信息</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch21-s3)

<details>
<summary>21.1.1　事件发生时刻与通知时刻</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch21-s4)


<details>
<summary>现场按实际发生时刻推进，策略只能读取已经送达的消息</summary>

**核心公式**　$`\mathcal I_t=\{m:n_m\le t\}`$

**直观理解**　消息 m 记录内容、顺序与送达时刻 nₘ。重放按送达时刻筛选。提前公告的检修计划可见，已经发生但尚未上报的故障不可见。

**应用例子**　设备在时刻 2 故障、5 才通知。重放时刻 3 的决策时，现场应拒绝开工，但策略还看不到故障通知。

</details>

<details>
<summary>初态与可见历史相同，确定性策略应发出相同指令，执行结果仍可能不同</summary>

**核心公式**　$`a_t=\pi(x_0,\mathcal I_t)`$

**直观理解**　确定性策略 π 以初态和截至 t 的可见历史为输入，历史包括先前指令、回执及其顺序。同样的指令在不同现场未必都能执行。

**应用例子**　两厂初态相同，时刻 3 派工前看到的历史也相同。同一策略都向 M2 派单。甲厂已停机但尚未上报，现场拒单，正常的乙厂可开工。

</details>

</details>

<details>
<summary>21.1.2　任务状态与可重排范围</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch21-s5)


<details>
<summary>锁定已完工记录，保留不可中断工序的剩余资源占用</summary>

**核心公式**　$`I_j^{\mathrm{lock}}=[\tau,C_j)`$

**直观理解**　重排时刻 τ 落在已确认开工且不可中断的工序内，即 sⱼ ≤ τ ＜ Cⱼ。要为它保留从现在到完工的占用。

**应用例子**　一道打磨工序从 2 做到 7。时刻 4 重排，余下 3 格仍须锁定机台和治具，另一工序最早在 7 接手。

</details>

<details>
<summary>确认未开工才可重排，已派工未确认时先核实</summary>

**核心公式**　$`R_\tau\subseteq U_\tau`$

**直观理解**　可重排集合 R 只能从已确认未开工的工序 U 中选。没有收到回执，不能推断设备空闲。

**应用例子**　派出 10 单，已知 6 单完工、2 单在制、1 单未开工、1 单状态未知。此刻最多重排 1 单。

</details>

</details>

</details>

<details>
<summary>21.2　离散事件模拟与资源占用</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch21-s6)

<details>
<summary>21.2.1　同刻事件的处理顺序</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch21-s7)


<details>
<summary>时钟跳到下一个可能改变决策或现场状态的时刻</summary>

**核心公式**　$`t'=\min\{u\in E:u>t\}`$

**直观理解**　处理完时刻 t 的全部事件，再选事件表 E 中严格晚于 t 的最早时刻。若再无事件或已到回放终点，就结束本次回放。

**应用例子**　现在是 2，下一次完工在 9，停机通知在 5，撤单截止在 4。时钟先跳到 4，避免错过撤单机会。

</details>

<details>
<summary>本例先结算完工，再处理已到消息，最后从新状态派工</summary>

**核心公式**　$`x^+=(M_t\circ F_t)(x^-)`$

**直观理解**　本例约定先用 F 结算同刻完工，再用 M 处理已送达消息。策略只能读取更新后对它可见的部分。

**应用例子**　时刻 2，B1 释放 M2，同时收到 M2 停机通知。A2 不能占用 M2，但 M3 和治具空闲时 B2 可以开工。

</details>

</details>

<details>
<summary>21.2.2　维护区间与不可中断工序</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch21-s8)


<details>
<summary>工序完工不晚于停机开始，或工序开工不早于复机时刻</summary>

**核心公式**　$`s+p\le a\ \lor\ s\ge b`$

**直观理解**　工序从 s 连续加工 p＞0 个时间单位，不能中断。它必须避开整个停机段 [a,b)，首尾恰好相接不算冲突。

**应用例子**　机床从 5 到 9 保养。耗时 3 格的工序可以在 2 开工并在 5 结束，错过这个时段就要等到 9。

</details>

<details>
<summary>仅检查开工时设备是否可用会漏掉加工途中的冲突</summary>

**核心公式**　$`\max(s,a)<\min(s+p,b)`$

**直观理解**　加工段与停机段都用左闭右开区间。较晚的起点严格早于较早的终点，两段才有正长度的重叠。

**应用例子**　工序从 2 开始、耗时 4 格，维护占 [5,9)。重叠段为 [5,6)，只检查时刻 2 会漏掉这一格。

</details>

</details>

</details>

<details>
<summary>21.3　新旧排程的衔接与验解</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch21-s9)

<details>
<summary>21.3.1　冻结历史与开工下界</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch21-s10)


<details>
<summary>开工下界取重排时刻、释放时刻、已锁定前序完工时刻的最大值</summary>

**核心公式**　$`s_j\ge\max(\tau,r_j,f_j)`$

**直观理解**　τ 是重排时刻，rⱼ 是释放时刻，fⱼ 是已锁定前序中最晚的完工时刻。没有这类前序就略去该项。资源冲突还可能推迟开工。

**应用例子**　时刻 4 重排，零件在 6 备齐，已锁定的焊接到 8 结束。检验工序即便有空机，也不能早于 8。

</details>

<details>
<summary>保留待排工序间的先后约束，复查跨越重排时刻的占用</summary>

**核心公式**　$`s_j\ge s_i+p_i`$

**直观理解**　前序 i 也在重排时，完工时刻仍是变量。后继 j 不能早于新的前序完工时刻，若原本有足够空档就不必移动。

**应用例子**　机台被在制任务占到 7，待排的切割需 2 格。切割从 7 开工，后序装配要从 9 或更晚开始。

</details>

</details>

<details>
<summary>21.3.2　限时优化与基线回退</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch21-s11)


<details>
<summary>先按当前状态生成并验解基线，超时无更好合格方案时回退</summary>

**核心公式**　$`J_{\mathrm{exec}}=\min_{x\in F_T}J(x)`$

**直观理解**　F_T 包含截至 T 已验过、当前仍可执行的方案，含合格基线。集合非空时才取成本最小者。超时交付的方案不参加比较。

**应用例子**　发令时限 0.3 秒，基线成本 11 已验过。优化器在 0.4 秒才交出成本 3 的方案，本次仍按 11 执行。

</details>

<details>
<summary>若基线也不可执行，停止下发冲突任务并上报缺口</summary>

**核心公式**　$`F_T=\varnothing\Rightarrow\mathrm{STOP}`$

**直观理解**　截至发令期限没有合格方案时，停止自动发令并上报缺口。这里的空集只表示手上没有已验方案，不能证明原问题无解。

**应用例子**　急单增加 D1、D2 两道工序，旧基线只含原来的 3 道，新候选又违反停机约束。两张表都不能直接下发。

</details>

</details>

</details>

<details>
<summary>练习与面试</summary>

- [先做判断 · 开工确认、区间相接与通知延迟](https://alan200107.github.io/operations-research-done-right_zh/#ch21-s2)
- [动手实验 · 故障通知延迟与现场拒绝开工](https://alan200107.github.io/operations-research-done-right_zh/#ch21-s12)
- [课后自测 · 连续维护、在制占用与拒绝反馈](https://alan200107.github.io/operations-research-done-right_zh/#ch21-s13)
- [面试追问 · 求解期间状态变化与下发复核](https://alan200107.github.io/operations-research-done-right_zh/#ch21-s14)

</details>

</blockquote>

</details>

<details>
<summary>第 22 章　策略回放与实验评估</summary>

[在线阅读](https://alan200107.github.io/operations-research-done-right_zh/#ch22) · [仓库原文](chapters/22.md)

<blockquote>

<details>
<summary>22.1　配对回放的可比条件</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch22-s3)

<details>
<summary>22.1.1　外部输入与策略执行轨迹</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch22-s4)


<details>
<summary>固定初态和外部消息，按场景、工单、工序预先分配随机工时</summary>

**核心公式**　$`p_{sij}^{A}=p_{sij}^{B}`$

**直观理解**　若工时与顺序无关，按场景 s、工单 i 和工序 j 绑定随机工时 p，确保两种策略面对同一批工作。

**应用例子**　把甲单切割固定为 3 分钟、乙单切割固定为 7 分钟。即使策略 B 先做乙，也要让乙耗时 7 分钟。

</details>

<details>
<summary>各策略生成自己的完工记录，同一随机种子未必能对齐工单耗时</summary>

**核心公式**　$`C_i^\pi=s_i^\pi+p_i`$

**直观理解**　同一道不可中断工序的时长 p 固定，开工时刻 s 随策略改变。若按开工顺序依次抽工时，同一随机种子也可能把工时分给不同工单。

**应用例子**　单机上甲需 3 分钟、乙需 7 分钟。从 0 连续加工，先做甲时甲在 3 完工，先做乙时甲在 10 完工。

</details>

</details>

<details>
<summary>22.1.2　统一发令时限与独立验解</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch22-s5)


<details>
<summary>用同一时限和独立检查器验收两边的排程</summary>

**核心公式**　$`t_{\mathrm{ready}}\le T\ \land\ x\in F`$

**直观理解**　交付时刻包括验解所需时间。必须在共同期限 T 内拿到满足原始约束集 F 的排程。

**应用例子**　两边都限 300 毫秒。新策略求解用 280 毫秒、验解用 35 毫秒，合计 315 毫秒，须检查回退方案。

</details>

<details>
<summary>候选不合格时，按及时执行的回退方案计分，否则记录失败</summary>

**核心公式**　$`J_{\mathrm{exec}}=J(x_{\mathrm{backup}})`$

**直观理解**　候选被拒绝后，若能及时执行已验过的备用方案，就按备用方案计费。没有执行方案时，成本缺失。

**应用例子**　一份报称成本 2 的表漏排一单。车间在时限内改用成本 6 的备用表，日志应保留拒绝原因并记实际成本 6。

</details>

</details>

</details>

<details>
<summary>22.2　配对成本差与统计分母</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch22-s6)

<details>
<summary>22.2.1　逐场景计算实际节省</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch22-s7)


<details>
<summary>节省＝基线成本−新策略实际执行成本</summary>

**核心公式**　$`D_i=J_i^{\mathrm{base}}-J_i^{\mathrm{new}}`$

**直观理解**　在同一场景 i 下用基线成本减去新策略的实际执行成本。正值是省下的费用，负值是额外支出。

**应用例子**　同一插单场景下，基线的加权拖期成本为 11，新策略为 3。差值 11−3＝8，表示节省 8 个成本单位。

</details>

<details>
<summary>除平均节省外，还要查改善是否集中在少数场景</summary>

**核心公式**　$`\bar D=\frac{1}{n}\sum_i D_i`$

**直观理解**　当可比场景数 n＞0 时，节省总和除以 n 得到等权均值。逐行核对贡献，避免把少数场景的改善当作普遍收益。

**应用例子**　四个场景各省 1、0、8、0，平均省 2.25。仅插单就贡献了总节省的 8/9，两个停机场景均无改善。

</details>

</details>

<details>
<summary>22.2.2　零改善、负节省与缺失配对</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch22-s8)


<details>
<summary>同价记零，成本增加记负，任一侧未能派工则该对节省缺失</summary>

**核心公式**　$`P=\{i:J_i^A,J_i^B\in\mathbb R\}`$

**直观理解**　集合 P 只含双方都实际执行且有有限成本记录的场景。回退成功按回退计费，未能执行则缺失。同价和亏损都要保留。

**应用例子**　三次基线成本均为 6，新策略依次为 6、9、未能发单。可比差值为 0 和 −3，第三次单独记失败。

</details>

<details>
<summary>报告平均节省时列明可比较的场景数、总场景数和双方失败数</summary>

**核心公式**　$`\bar D_P=\frac{\sum_{i\in P}D_i}{|P|}`$

**直观理解**　分母只计有效配对数。还要列出总场景数与双方失败数。一次有效配对都没有时，均值未定义。

**应用例子**　10 个班次，基线失败 0 次，新策略失败 2 次。其余班次共省 16 元，故可比 8/10，平均省 2 元。不能说全部班次平均省 2 元。

</details>

</details>

</details>

<details>
<summary>22.3　从回放结果到实际收益</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch22-s9)

<details>
<summary>22.3.1　求解状态与执行成本核对</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch22-s10)


<details>
<summary>逐行核对求解状态、耗时、验解、回退和最终成本</summary>

**核心公式**　$`D_{\mathrm{exec}}=J_B-J_{\mathrm{exec}}`$

**直观理解**　求解日志描述候选，发令日志描述执行结果。核对时间、验解和回退标记后，再与基线成本 J_B 比较。

**应用例子**　插单时优化器超时，车间按已验基线执行。基线和实发成本均为 11，实际节省为 0，超时标记仍保留。

</details>

<details>
<summary>已知全部信息的离线最优值给出节省上限，实际收益须按发令时限重测</summary>

**核心公式**　$`D_{\mathrm{exec}}\le J_B-J^\star`$

**直观理解**　相同约束和成本下，掌握全部信息的离线最优成本是实际成本的下界，因而给出节省上限。

**应用例子**　仅插单时基线 11，离线最优 3，最多省 8。若及时按 D2、A2、B2 的顺序使用治具，三道分别在 4、6、9 完工，其余准时，实际只罚 B 单 4，省 7。

</details>

</details>

<details>
<summary>22.3.2　场景联合频率与加权期望</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch22-s11)


<details>
<summary>若场景覆盖未来且类内节省稳定，按留出班次的联合频率加权</summary>

**核心公式**　$`\mathbb E[D]=\sum_s p_s\mu_s`$

**直观理解**　场景须互斥且覆盖全部班次。p 是发生概率，μ 是条件平均节省。用历史估未来还要假设频率与类内节省稳定，且已统一处理失败成本。

**应用例子**　若正常班占 60%、仅插单占 10%，分别省 1 和 8，其余班次不省钱，则每班期望节省 0.6＋0.8＝1.4。

</details>

<details>
<summary>重复抽取少量人工场景无法推断真实发生概率</summary>

**核心公式**　$`\hat p_s=\frac{n_s}{N}`$

**直观理解**　在 N＞0 个有代表性的留出班次中统计场景 s 的出现次数。重复跑人工测试只能增加运行次数，无法识别现场发生概率。

**应用例子**　100 个真实班次中仅插单出现 6 次，估计频率为 6%。把四张人工场景表各跑 50 遍，只会得到设计好的 25%。

</details>

</details>

</details>

<details>
<summary>练习与面试</summary>

- [先做判断 · 场景对齐、超时回退与改善概率](https://alan200107.github.io/operations-research-done-right_zh/#ch22-s2)
- [动手实验 · 日志错序、缺行与失败对均值的影响](https://alan200107.github.io/operations-research-done-right_zh/#ch22-s12)
- [课后自测 · 降幅分母、事件重叠与回退费用](https://alan200107.github.io/operations-research-done-right_zh/#ch22-s13)
- [面试追问 · 按事件组合设计后续对照实验](https://alan200107.github.io/operations-research-done-right_zh/#ch22-s14)

</details>

</blockquote>

</details>

</blockquote>

</details>

<details>
<summary><strong>第 07 篇　行业应用与求职项目</strong></summary>

<blockquote>

<details>
<summary>项目 A　工业排程、性能比较与独立验证</summary>

[在线阅读](https://alan200107.github.io/operations-research-done-right_zh/#cA) · [仓库原文](projects/A.md)

<blockquote>

<details>
<summary>第 1 步　冻结已完工序，区分四种现场</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#cA-s2)


<details>
<summary>时刻 2 先结算完工，再读取停机和插单通知</summary>

**核心公式**　$`R_t=(R_{t^-}\setminus H_t)\cup A_t`$

**直观理解**　R 记录未完工工序。先扣除本时刻已完工的 H，再加入新收到的工序 A。本例没有在制任务。若有，应先锁定它们，再决定哪些可重排。

**应用例子**　时刻 2，原有 6 道工序中有 3 道完工。若接到急单再添 2 道，待排共 5 道。未收到急单时只排 3 道。

</details>

<details>
<summary>工序占用 [开始, 结束)，机台与共享治具都要查</summary>

**核心公式**　$`\sum_{i\in I_r}\mathbf{1}_{[s_i,e_i)}(t)\le1`$

**直观理解**　对每个单容量资源 r，数一数需要它的工序中有几道在时刻 t 占用。半开区间在完工瞬间释放资源。

**应用例子**　A2 用 M2，B2 用 M3，都要同一套治具。若分别占 [2,4) 和 [3,6)，时刻 3 的治具占用数是 2，超限。

</details>

</details>

<details>
<summary>第 2 步　加权总拖期模型与独立验解</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#cA-s3)

<details>
<summary>EDD 基线与 CP-SAT 排程</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#cA-s4)


<details>
<summary>工单完工时刻 Cᵢ、交期 dᵢ，最小化加权总拖期 ∑ᵢ wᵢ max(0, Cᵢ − dᵢ)</summary>

**核心公式**　$`\min\sum_i w_i(C_i-d_i)^+`$

**直观理解**　Cᵢ 取工单 i 末道工序的完工时刻。正部只保留超出交期的时间，乘以权重 wᵢ，提前完工不能抵消别单的拖期。

**应用例子**　A 单交期 6，在 8 完工，权重 3，罚 6。D 单交期 5，在 6 完工，权重 5，罚 5。其余准时则总成本为 11。

</details>

<details>
<summary>基线先比最早开工时刻，再比交期。模型允许主动空闲</summary>

**核心公式**　$`\arg\min_{i\in E}(s_i^{\min},d_i,i)`$

**直观理解**　E 是前序已完工或已排定的候选工序集。基线按最早可开工时刻、交期、编号依次升序，前一项相同才比较下一项。

**应用例子**　A2 和 B2 都能在 2 开工，交期分别是 6 和 5，基线让 B2 先用治具。若 B2 最早只能从 4 开始，则 A2 先做。

</details>

<details>
<summary>交期按工单末道工序计一次，机台、治具分别用 NoOverlap 约束</summary>

**核心公式**　$`C_i=e_{i,\mathrm{last}}`$

**直观理解**　每道工序占用指定机台，标明需要治具的还要占治具。成本按工单结算，取末道完工时刻，避免逐工序重复计罚。

**应用例子**　D1 和 D2 依次在 6 和 7 完工，交期 5、权重 5。只按 D2 计 5×2＝10，若两行都计会误报 15。

</details>

</details>

<details>
<summary>从工艺表重建约束并核对导出表</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#cA-s5)


<details>
<summary>每道待排工序恰好出现一次，核对释放、工时和前序</summary>

**核心公式**　$`\forall j\in R,\ n_j=1,\quad N=|R|`$

**直观理解**　从原表构造待排集合 R。核对每个编号恰好出现一次及总行数 N，防止多出未知工序，再查释放、时长和前序。

**应用例子**　应有 A2、B2、C2 三行，导出却是 A2、A2、C2。总行数仍为 3，但 A2 重复且 B2 遗漏，应拒绝。

</details>

<details>
<summary>分别检查机台、治具、停机时段，再独立计算拖期</summary>

**核心公式**　$`[s_i,e_i)\cap D_{m_i}=\varnothing`$

**直观理解**　D 是指定机台的停机时段之并。工序必须避开 D，还要另查机台与治具的同时占用。全部通过后再算成本。

**应用例子**　M2 维护占 [2,6)。若 A2 占 [6,8)，它与维护不重叠。治具也空闲时，按交期 6、权重 3 计罚 6。

</details>

</details>

</details>

<details>
<summary>第 3 步　故障注入与限时回退</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#cA-s6)


<details>
<summary>分别制造跨机台的治具冲突和停机期间开工</summary>

**核心公式**　$`\ell=\max(0,\min(e,b)-\max(s,a))`$

**直观理解**　用两段占用的重叠长度 ℓ 定位冲突。每次只改一个条件，检查验解器能否报出相应资源。

**应用例子**　把治具占用改成 [2,4) 和 [3,6)，重叠 1 格。另把加工改成 [5,7)，与停机 [2,6) 也重叠 1 格。

</details>

<details>
<summary>求解无候选时，重新核验当前情景的基线</summary>

**核心公式**　$`x_{\mathrm{backup}}\in F(\omega)`$

**直观理解**　回退表也必须属于当前情景 ω 的可行集。插单或停机后，即使旧表曾经通过验解，也要按当前约束重新检查。

**应用例子**　仅插单时要求 5 道待排工序。正常班的 3 行旧表漏掉 D1、D2，不能回退。当前班已验基线的成本是 11。

</details>

</details>

<details>
<summary>第 4 步　用瓶颈资源证明拖期下界</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#cA-s7)


<details>
<summary>仅插单时，按治具总工时推算最早完工时刻</summary>

**核心公式**　$`C_{\mathrm{last}}\ge t_0+\sum_j p_j`$

**直观理解**　把共用一套治具的工序时长 p 相加，从治具可用时刻起算，得到最后一道治具工序的完工下界。只算末单的罚值也能给总成本定下界。

**应用例子**　仅插单时治具从 2 可用，A2、D2、B2 需 2＋1＋3 格。末单不早于 8 完工。若末单为 A、D、B，单独至少罚 6、15、3，故总成本至少为 3。

</details>

<details>
<summary>停机并插单时，比较 M2 上两道工序的两种次序</summary>

**核心公式**　$`J^\star=\min(J_{AD}^\star,J_{DA}^\star)`$

**直观理解**　同一机台上的两道工序只有两种相对顺序。分别求出该顺序下可达到的最低成本，再取较小者。

**应用例子**　M2 在 6 复机。A2、D2 依次在 8、9 完工共罚 6＋20＝26。反过来 D2、A2 在 7、9 完工共罚 10＋9＝19。两种排法其余单均可准时，故最优为 19。

</details>

</details>

<details>
<summary>第 5 步　同一批工单上比较五种策略</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#cA-s8)

<details>
<summary>最优值与验解结果的性质测试</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#cA-s9)


<details>
<summary>权重全翻倍，最优值翻倍，最优排法可能有多个</summary>

**核心公式**　$`\min_x 2J(x)=2\min_x J(x)`$

**直观理解**　所有权重乘同一个正数，可行域不变，所有方案成本同比变化。并列最优的方案仍然并列。

**应用例子**　仅插单时最优加权拖期是 3。把每单权重翻倍，最优值必须为 6，求解器可以返回另一张同成本的表。

</details>

<details>
<summary>导出行倒序不改变验解结果，重复一行应被拒绝</summary>

**核心公式**　$`n_j=\sum_k\mathbf{1}\{i_k=j\}`$

**直观理解**　第 k 行的编号是 iₖ。逐行计数对排列顺序不敏感，但额外追加一条相同记录会改变次数。

**应用例子**　把 A2、B2、C2 三行倒排，各出现一次，起止时间也没变。若再追加 A2，计数变成 2，必须拒绝。

</details>

</details>

<details>
<summary>派工规则、相邻交换与限时优化</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#cA-s10)


<details>
<summary>逐例配对 EDD、SPT、加权贪心、Swap 和 CP-SAT</summary>

**核心公式**　$`\Delta_{i,m}=J_{i,\mathrm{EDD}}-J_{i,m}`$

**直观理解**　在同一工单实例 i 上，把方法 m 与 EDD 配对。两边都通过验解时，正差值才表示改善。

**应用例子**　四单停机例按种子 41、42、43 排列，EDD 成本为 19、38、49，Swap 为 19、38、46。合计从 106 降至 103，平均省 1，只有最后一组改善。

</details>

<details>
<summary>Swap 只接受可行且严格改善的交换，一轮扫描未必局部最优</summary>

**核心公式**　$`J(x')<J(x),\quad x'\in F`$

**直观理解**　交换相邻工序后要重排时间。新顺序须可行且严格更优。后面的交换可能让已经检查过的位置重新值得交换。

**应用例子**　单机从 0 连做，工时依次为 3、2、1，交期全为 0，权重全为 1。左到右扫一轮变成 2、1、3，成本 2＋3＋6＝11。再换前两单可降到 10。

</details>

</details>

<details>
<summary>整数下界、求解状态与相对间隙</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#cA-s11)


<details>
<summary>binary64 在 2⁵³ 以上会跳过部分整数，应读取整数下界 L</summary>

**核心公式**　$`\mathrm{fl}(2^{53}+3)=2^{53}+4`$

**直观理解**　在 [2⁵³,2⁵⁴) 内，binary64 相邻数间隔为 2。默认舍入在正中间时取尾数末位为 0 的邻值。之后转回整数也无法恢复原值。

**应用例子**　旧做法将 9007199254740995 报成 9007199254740996。若当下界就比可行成本高 1。现程序拒绝成本上界超过 2⁵³ 的输入。

</details>

<details>
<summary>下界 L ≤ 最优值 ≤ 可行成本 J，间隙为 (J − L) / max(1, J)</summary>

**核心公式**　$`g=\frac{J-L}{\max(1,J)}`$

**直观理解**　最小化时，L 是有效下界，J 是已验可行成本。本项目按非负成本归一化，并避免成本为零时除零。

**应用例子**　四单停机例种子 41 的一次首解记录为 J＝14、L＝2，报告间隙 12/14≈85.7%。穷举得到最优值 12，实际只多付 2。

</details>

<details>
<summary>FEASIBLE 表示有可行解，OPTIMAL 还须核对 L = J</summary>

**核心公式**　$`L=J\ \Rightarrow\ J=J^\star`$

**直观理解**　本项目用已验排程重算整数成本 J，再核对同一最小化问题的有效整数下界 L。L＝J 即可证优，L＜J 时无法仅凭两者断定有更好解。

**应用例子**　停机并插单时有成本 19 的排程。假设只知下界 16，最多还能省 3，也可能省 0。枚举两种机台次序可将下界提高到 19，证实确实省不了。

</details>

</details>

</details>

<details>
<summary>第 6 步　复现实验与交付排程建议</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#cA-s12)


<details>
<summary>保留实例、种子、时限与逐例结果，注明回退条件</summary>

**核心公式**　$`t_{\mathrm{ready}}=t_{\mathrm{gen}}+t_{\mathrm{check}}`$

**直观理解**　项目计时含候选生成，不含共用的外部验解。若另设端到端发令期限，两项串行耗时都得计入，还应给传输留出时间。

**应用例子**　限定 0.3 秒发令。生成排程用 0.21 秒，独立验解用 0.06 秒，合计 0.27 秒，还剩 0.03 秒传输。

</details>

<details>
<summary>同时报告可行率和成本，不能把无候选记为零成本</summary>

**核心公式**　$`r=\frac{N_{\mathrm{valid}}}{N_{\mathrm{all}}}`$

**直观理解**　运行次数为正时，以全部运行次数为分母。无候选就没有该次候选的成本，应披露失败。评价实际执行效果时另计回退成本。

**应用例子**　3 次运行只有两次交出合格方案，成本为 8 和 10。通过率为 2/3，成功样本均值为 9，本项目的全组成本均值留空。

</details>

</details>

</blockquote>

</details>

<details>
<summary>案例 B　航空货运与多维容量决策</summary>

[在线阅读](https://alan200107.github.io/operations-research-done-right_zh/#cB) · [仓库原文](projects/B.md)

<blockquote>

<details>
<summary>第 1 步　多维容量的机会成本与接单门槛</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#cB-s2)

<details>
<summary>载重与体积的联合价值差</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#cB-s3)


<details>
<summary>V(载重, 体积) 表示未来价值，整票占用的机会成本为 V(2,2) − V(1,1)</summary>

**核心公式**　$`\Delta V=V(2,2)-V(1,1)`$

**直观理解**　V 表示明天剩余载重与体积能带来的期望收入。今天一票货同时消耗两项资源，要比较整票接收前后的状态。

**应用例子**　明天有一半概率收到一笔 100 元订单，需用满两项容量。今天各占 1 单位后，这单就装不下，机会成本为 50 元。

</details>

<details>
<summary>逐项扣减须更新剩余容量，从同一起点报价会重复计损</summary>

**核心公式**　$`(V_0-V_1)+(V_1-V_2)=V_0-V_2`$

**直观理解**　逐项扣减时，上一步的终点是下一步的起点。中间状态的价值 V₁ 抵消，同一未来订单只损失一次。

**应用例子**　载重和体积各剩 2 单位时，未来价值 50 元。先扣载重后价值降至 0，再扣体积仍是 0。实际损失 50＋0＝50 元。从同一起点各算一次会误报 100 元。

</details>

</details>

<details>
<summary>接单阈值、平局与误拒损失</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#cB-s4)


<details>
<summary>明日到单概率为 p，比较今日报价与未来期望收入损失 100p</summary>

**核心公式**　$`r\ge100p`$

**直观理解**　明天以概率 p 来一票 100 元的货，否则无单。这票货会占满两项原始容量。接下今日报价 r 就装不下明日订单。无残值、最大化期望收入且平局接单。

**应用例子**　报价 60 元。若明天有单概率为 0.5，保留容量只值 50 元，接单多赚 10 元。概率为 0.8 时应留给明天。

</details>

<details>
<summary>严格分歧区间不含平局端点，端点损失取决于接单规则</summary>

**核心公式**　$`100p<r<200p`$

**直观理解**　明日整票期望值为 100p，重复估价会把门槛抬到 200p。严格分歧要求今日报价落在两者之间。端点按平局规则单算。

**应用例子**　报 60 元时，严格分歧为 0.3＜p＜0.6。p＝0.3 时按原题平局接单，无损失。若改为平局拒单，才损失 30 元。p＝0.6 时接拒等价。

</details>

</details>

</details>

</blockquote>

</details>

<details>
<summary>项目 C　LLM 推理调度与排队系统仿真</summary>

[在线阅读](https://alan200107.github.io/operations-research-done-right_zh/#cC) · [仓库原文](projects/C.md)

<blockquote>

<details>
<summary>第 1 步　先到先服务、短作业优先与等待保护</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#cC-s2)


<details>
<summary>FCFS 按到达顺序，SJF 按估计工时。开工等待和首词延迟分开计</summary>

**核心公式**　$`\mathrm{TTFT}=(s-r)+(f-s)`$

**直观理解**　到达 r 后等到 s 才开工，处理到 f 才有首词。本例单机不可抢占，SJF 只看预计工时，首词固定在开工 1 秒后到达。

**应用例子**　X 从 0 忙到 2，L 在 1 到达，工时 5 秒。时刻 2、3、4 各来一条 1 秒短请求。预测准确时，SJF 让 L 在 5 开工、6 收首词，等待 4 秒，首词延迟 5 秒。

</details>

<details>
<summary>Guard 在派工时优先处理久等请求，无法中断当前服务，不能保证硬时限</summary>

**核心公式**　$`s_L\ge e_{\mathrm{busy}}`$

**直观理解**　服务不可抢占，Guard 只在空闲派工时才检查谁达到阈值。秒级手算用 3 秒，后面的毫秒仿真用 100 毫秒，两者都无法保证硬上限。

**应用例子**　手算变式中，L 在 1 到达，短请求 A 在 2 开工，实际运行到 8。L 在 4 达到 3 秒阈值，直到 8 才能开工，已等 7 秒。

</details>

</details>

<details>
<summary>第 2 步　用排队论核对系统人数和停留时间</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#cC-s3)

<details>
<summary>人数曲线面积与 Little 定律</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#cC-s4)


<details>
<summary>空系统到空系统，人数曲线下面积等于总停留时间</summary>

**核心公式**　$`\int_0^T N(t)\,dt=\sum_i R_i`$

**直观理解**　窗口两端系统都为空。把每人从到达到完成的停留时间 R 画成横条，叠起来的高度就是系统人数 N。

**应用例子**　手算的 Guard 从空到空共 10 秒，完成 5 个请求。总等待 8 秒、总服务 10 秒，人数曲线下面积为 18 人秒，平均在系统内有 1.8 人。

</details>

<details>
<summary>长期稳定且边界影响消失时，平均人数 L＝到达率 λ × 平均停留时间 W</summary>

**核心公式**　$`L=\lambda W`$

**直观理解**　系统稳定、长期平均存在且边界影响消失时，进入系统的平均速率乘平均总停留时间等于平均人数。三者须统计同一群体，时间单位一致。

**应用例子**　服务台平均每秒接收 16 个请求，每个从到达到完成平均耗时 0.25 秒。平均有 16×0.25＝4 个请求在系统内。

</details>

<details>
<summary>若只统计排队人数，L＝λW 中的 W 也只计开工前等待</summary>

**核心公式**　$`L_q=\lambda W_q`$

**直观理解**　本例无流失。只数尚未开工者，就只累计从到达到开工的等待时间，立即开工者也计入平均，等待记 0。

**应用例子**　从空到空的 10 秒里到达 5 人，总等待 8 秒。平均等待 1.6 秒，平均排队人数为 0.5×1.6＝0.8 人。

</details>

</details>

<details>
<summary>M/M/1 的稳态与拥塞</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#cC-s5)


<details>
<summary>泊松到达、独立指数服务、单台服务器、先到先服务、等候空间无限</summary>

**核心公式**　$`\rho=\frac{\lambda}{\mu}<1`$

**直观理解**　泊松到达、独立指数服务的单服务台若有无限等待空间，要达到稳态，平均到达率 λ 必须小于服务率 μ。

**应用例子**　每秒到达 16 个请求，平均每秒可服务 20 个，利用率为 80%。若到达率升到 20，系统不再有稳态人数分布。

</details>

<details>
<summary>到达率 λ 小于服务率 μ 时，稳态平均停留 W = 1/(μ − λ)</summary>

**核心公式**　$`W=\frac{1}{\mu-\lambda}`$

**直观理解**　稳态 M/M/1 的平均总停留时间取决于服务率与到达率之差。越接近满载，同样的流量增长会带来越大的平均延时。

**应用例子**　服务率固定为每秒 20 个。到达率从 16 升至 19，每秒余量从 4 降到 1，平均停留从 0.25 秒涨到 1 秒。

</details>

<details>
<summary>批量推理的首词延迟不能直接套用此式</summary>

**核心公式**　$`W_q=W-\frac{1}{\mu}`$

**直观理解**　稳定的 M/M/1 中，从平均总停留时间减去平均服务时长即得平均排队时间。批量推理的首词还取决于预填充耗时。

**应用例子**　到达率 16、服务率 20，单位均为每秒请求数。总停留 0.25 秒减去服务 0.05 秒，得到排队 0.20 秒，不能当作首词预测。

</details>

</details>

</details>

<details>
<summary>第 3 步　预填充、解码与动态组批</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#cC-s6)


<details>
<summary>TTFT 从到达算到首词，包含排队和预填充</summary>

**核心公式**　$`\mathrm{TTFT}_i=f_i-r_i`$

**直观理解**　到达时刻 r 到预填充结束时刻 f 之间，用户还没看到第一个词元。这个模型把首词生成计入预填充。

**应用例子**　两请求同时在 0 到达并入批，输入各长 8。预填充耗时 4＋⌈16/4⌉＝8 毫秒，两者的首词延迟均为 8 毫秒。

</details>

<details>
<summary>TPOT＝(末词时刻−首词时刻)/(输出词元数−1)，单词元样本除外</summary>

**核心公式**　$`\mathrm{TPOT}_i=\frac{e_i-f_i}{n_i-1}`$

**直观理解**　输出 n≥2 个词元时，从首词 f 到末词 e 只有 n−1 个间隔。n＝1 时没有间隔，计算 TPOT 分位数要排除该请求，TTFT 仍计。

**应用例子**　同批两条请求分别输出 3、2 个词元，首词均在第 8 毫秒。解码两轮各耗 4、3 毫秒，长的在第 15 毫秒结束，TPOT＝7/2＝3.5 毫秒。

</details>

<details>
<summary>Batch 按队首顺序取能装下的连续前缀，最多 4 条，批内不补位</summary>

**核心公式**　$`k=\max\{j\le\min(4,n):\sum_{i=1}^j b_i\le B\}`$

**直观理解**　队列中已有 n 条请求，第 i 条预留 bᵢ 个槽。j 是前缀长度，取非负整数。每条单独都能装入，预算为 B，遇到装不下的就停。

**应用例子**　队首三条依次需要 48、64、40 个槽，预算 100。前两条要 112 个槽，所以只收第一条，不能跳过第二条塞进第三条。

</details>

</details>

<details>
<summary>第 4 步　四种策略的回放、审计与评分</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#cC-s7)


<details>
<summary>先检查可行性和耗时，再按当时可见信息核对选单，最后评分</summary>

**核心公式**　$`i^*=\arg\min_{i\in Q_t}(\hat p_i,r_i,i)`$

**直观理解**　先验算排程与耗时，再独立审计 SJF。对当时已到且未服务的请求，按预计工时、到达时刻、行号依次升序。实际工时只能用于事后评分。

**应用例子**　请求 0、1 同时到达，输入长 24、8，预计输出 1、2 个词元，预计用时 10、9 毫秒。实际输出 1、3 个，用时 10、12 毫秒。SJF 仍应先选 1。

</details>

<details>
<summary>默认吞吐窗口从首个到达延续到末个完成，平移时钟不改变结果</summary>

**核心公式**　$`X=\frac{1000n}{\max_i e_i-\min_i r_i}`$

**直观理解**　默认对 n＞0 条全部完成的请求，从最早到达 r 算至最后完成 e。窗口长度为正，以毫秒计。乘 1000 换算成每秒请求数。

**应用例子**　一条请求从 0 到 6 毫秒完成，平移后从 1000 到 1006。两次窗口都长 6 毫秒，吞吐均约为每秒 166.67 个。

</details>

<details>
<summary>首词延迟 P95 降低时，P99 仍可能上升</summary>

**核心公式**　$`\Delta P_q=P_q^{\mathrm{SJF}}-P_q^{\mathrm{FCFS}}`$

**直观理解**　用同一批到达、预测和真实长度，分别对两种策略的首词延迟取第 q 分位数再相减。短请求受益时，少量长请求可能被反复推迟。

**应用例子**　合成日志 400 条，种子 2026，设定每秒平均到达 16 条。从 FCFS 改为 SJF，首词 P95 从 650 降到 339 毫秒，P99 却从 782 升到 1732 毫秒。

</details>

</details>

<details>
<summary>第 5 步　KV 缓存预算与两项尾延迟约束</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#cC-s8)


<details>
<summary>每条请求预留输入长度加 32 个槽，每轮解码耗时取决于仍在生成的请求数</summary>

**核心公式**　$`\sum_{i\in B}(p_i+32)\le K`$

**直观理解**　批内按输入长度 pᵢ 加 32 个输出槽预留，总量不能超过 K。每轮若仍有 m 条请求要生成下一词元，该轮就耗时 2＋m 毫秒。

**应用例子**　两个输入各长 8，要预留 80 个槽。两条同时解码时一轮耗时 2＋2＝4 毫秒，只剩一条时降为 3 毫秒。

</details>

<details>
<summary>同时核对 TTFT 与 TPOT 的 P99，合成耗时须经实机校准才能用于部署</summary>

**核心公式**　$`P_{99}^{\mathrm{TTFT}}\le500\ \land\ P_{99}^{\mathrm{TPOT}}\le4`$

**直观理解**　两个分位数都以毫秒计，须同时达标。TPOT 排除只输出一个词元的请求。合成模型只能筛选候选预算，部署前还要用目标硬件复测。

**应用例子**　Batch 回放 400 条，种子 2026，设定平均每秒到达 16 条。预算 120 时两项 P99 为 421 和 4，均达标。预算 192 时为 239 和 5，解码超限。

</details>

</details>

</blockquote>

</details>

</blockquote>

</details>

</details>
