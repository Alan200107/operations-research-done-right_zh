# 运筹优化 · 全书思维导图

[打开横向交互导图](https://alan200107.github.io/operations-research-done-right_zh/#map) · [返回全书目录](README.md)

点击三角或标题逐层展开，再点一次收起。展开小节可查看模型、适用条件与反例，点击「阅读本节」核对原文。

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

- 工单 i 分给空位 j 时 xᵢⱼ＝1，否则为 0
- 独立时段可拆成空位，跨时段加工需改用排程模型

</details>

<details>
<summary>1.1.2　允许组合与禁配处理</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch01-s5)

- 令 cᵢⱼ 为指派费用，在允许集合 E 上最小化 ∑ cᵢⱼxᵢⱼ
- 禁配应删变量或令其为零，虚构高价仍允许选中

</details>

</details>

<details>
<summary>1.2　交付要求与空位容量</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch01-s6)

<details>
<summary>1.2.1　逐单约束交付次数</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch01-s7)

- 按原始订单逐行要求 ∑ⱼ xᵢⱼ＝1
- 无合格空位时得到 0＝1，改用 ≤1 会放过漏单

</details>

<details>
<summary>1.2.2　每个空位至多接一单</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch01-s8)

- 每列 ∑ᵢ xᵢⱼ≤1，允许备用空位闲置
- 工单数不超过空位数是必要条件，资格冲突仍可导致无解

</details>

</details>

<details>
<summary>1.3　顺序贪心与全局最优</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch01-s9)

<details>
<summary>1.3.1　局部最低价的贪心反例</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch01-s10)

- 甲先挑最低价会使总价达 101 元，交换后仅需 4 元
- 两单两机均可配时，优先把 A 给「B 价减 A 价」更大的工单

</details>

<details>
<summary>1.3.2　Python 排列枚举</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch01-s11)

- 依工单顺序枚举互异空位，排除禁配后比较总价
- 十单十机最多检查 10! 种排列，适合核对小例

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

- 任务可拆分时，自有工时 x 与外包工时 y 可取非负实数
- 外包效率减半时需求改为 x＋0.5y≥12，整班采购须用整数班次

</details>

<details>
<summary>2.1.2　成本目标与可行域</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch02-s5)

- 外包小时单价为 r，最小化 2x＋ry
- 等效率时要求 x＋y≥12、0≤x≤10、y≥0

</details>

</details>

<details>
<summary>2.2　多面体极点与最优面</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch02-s6)

<details>
<summary>2.2.1　极点判据与基本可行解</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch02-s7)

- 极点不能写成两个不同可行点的中点
- 多面体的可行点是极点，当且仅当活跃约束法向量张成全空间
- 单纯形法的标准形中，非基变量置零，基变量非负即得基本可行解

</details>

<details>
<summary>2.2.2　最优极点与最优面</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch02-s8)

- 使线性目标达到最小值的全部可行点组成最优面
- 非空有界多面体上的线性目标至少有一个最优极点
- 外包价 r＝2 时，两个最优端点的任意凸组合都最优

</details>

</details>

<details>
<summary>2.3　求解状态与独立验算</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch02-s9)

<details>
<summary>2.3.1　不可行、目标无界与超时</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch02-s10)

- 容量为 10 时再限 y≤1 则不可行。外包不限量且单价为负则成本无下界
- 超时只说明触发了时限，还要检查是否有可行解

</details>

<details>
<summary>2.3.2　linprog 的约束方向与残差</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch02-s11)

- 需求下限须改写为 −x−y≤−12
- 按原订单复算交货余量、闲置容量和费用，容差随单位调整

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

- 将容量上限改写为 −x≥−10，与需求 x＋y≥12 同向
- 需求乘 5、容量乘 3 再相加，得到成本下界 2x＋5y≥30

</details>

<details>
<summary>3.1.2　弱对偶与下界最大化</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch03-s5)

- 需求和容量权重 λ、μ 非负，满足 λ−μ≤2、λ≤5
- 12λ−10μ 不超过任一可行成本，对偶问题最大化这个下界
- 原变量可自由取值时，对应的对偶约束须取等号

</details>

</details>

<details>
<summary>3.2　强对偶与互补松弛</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch03-s6)

<details>
<summary>3.2.1　线性规划强对偶的前提</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch03-s7)

- 原问题最小化 cᵀz，满足 Az≥b、z≥0
- 对偶最大化 bᵀw，满足 Aᵀw≤c、w≥0
- 有限维 LP 可行且最优值有限时，双方取到同一最优值，整数规划未必如此

</details>

<details>
<summary>3.2.2　从对偶间隙推导互补松弛</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch03-s8)

- 两侧可行时，价差是变量与对应松弛量的非负乘积之和
- 最优时正乘子对应的约束必取等号，取等号却未必有正乘子
- 反过来，两侧可行且所有互补乘积为零，也能证明双方最优

</details>

</details>

<details>
<summary>3.3　最优性证书与误差界</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch03-s9)

<details>
<summary>3.3.1　原始可行性与对偶可行性</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch03-s10)

- 工时查非负、需求和容量，价格查非负及每一列的系数限制
- 任一侧不可行时，金额相等也无法证明最优

</details>

<details>
<summary>3.3.2　同值证优与剩余价差</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch03-s11)

- 通过可行性检查后，对偶下界 L≤最低成本≤方案成本 U
- U＝L 即证最优，U−L 为正只给出最多可能多花的金额
- 验证具体同值证书只需弱对偶，浮点近似相等须报告残差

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

- 自有工时 x 的上限为 b≥0，增容不要求用满
- 工时可分且等效时，每用一小时自制替代外包可省 3 元

</details>

<details>
<summary>4.1.2　最低运行成本的分段表达</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch04-s5)

- 需求为 12 小时时，最优自有工时为 min(b,12)
- 最低运行成本 V(b)＝max(60−3b,24)

</details>

</details>

<details>
<summary>4.2　影子价格与适用范围</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch04-s6)

<details>
<summary>4.2.1　边际节省与扩容收益上界</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch04-s7)

- 同一线性段内，每增一小时节省额为成本斜率的相反数
- 只增容 Δ 时，原最优容量乘子 μ 给出节省上界 μΔ

</details>

<details>
<summary>4.2.2　折点的单侧导数与多重乘子</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch04-s8)

- 容量为 12 时成本左导数为 −3，右导数为 0
- 此处最优容量乘子可取 [0, 3] 内任意值，买入与出让应分开估价

</details>

</details>

<details>
<summary>4.3　扩容计费与采购决策</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch04-s9)

<details>
<summary>4.3.1　分段线性加班费与档位顺序</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch04-s10)

- 同效工时分档计费，后档更贵时最优解会先用便宜档
- 若后档打折，仅分档设置上限可能允许跳档购买

</details>

<details>
<summary>4.3.2　整批扩容的增量成本</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch04-s11)

- 总成本增量等于扩容费减去运行费节省额
- 容量从 10 增至 15 小时只能替代 2 小时外包，共省 6 元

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

- 凸集包含任意两点间的线段，凸函数在该线段上不高于两端函数值的连线
- 凸集上凸函数的局部极小点必为全局极小点，严格凸时至多有一个
- 开凸域上的可微函数凸，当且仅当每个切平面都给出全局下界

</details>

<details>
<summary>5.1.2　Hessian 与组合方差</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch05-s5)

- 开凸域上二阶连续可微函数凸，当且仅当 Hessian 处处半正定
- 开凸域上 Hessian 处处正定可推出严格凸。x⁴ 在零点二阶导为零，仍严格凸
- 组合目标 wᵀΣw/2 的 Hessian 为 Σ，因 dᵀΣd 是方差，故 Σ 半正定

</details>

</details>

<details>
<summary>5.2　拉格朗日对偶与 KKT 条件</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch05-s6)

<details>
<summary>5.2.1　对偶下界与 KKT 四项条件</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch05-s7)

- 对 ≤ 0 约束取非负乘子，等式乘子自由。拉格朗日函数下确界给出目标下界
- 原始可行、对偶可行、驻点条件（拉格朗日函数对原变量梯度为零）、互补松弛
- 目标与不等式约束凸且可微、等式仿射时，满足这四项条件即可证优

</details>

<details>
<summary>5.2.2　Slater 条件与乘子存在性</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch05-s8)

- 严格可行点满足全部等式，且使每个不等式都严格成立
- 本节凸问题有严格可行点且取到有限最优值时，强对偶成立，最优点有 KKT 乘子
- 最小化 x 且 x²≤0，唯一可行点虽最优却无满足驻点条件的乘子

</details>

</details>

<details>
<summary>5.3　均值与方差的组合优化</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch05-s9)

<details>
<summary>5.3.1　均值–方差模型与凸二次规划（QP）</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch05-s10)

- 在期望收益 μᵀw≥r、权重非负且和为 1 下最小化 wᵀΣw/2
- 本例 B 的权重 b 满足 max(0,(r−2)/4) ≤ b ≤ 1
- 原例协方差正定，门槛 r≤6 时解唯一，超过 6 则不可行

</details>

<details>
<summary>5.3.2　收益门槛乘子与边际成本</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch05-s11)

- 原例 2.8 &lt; r &lt; 6 时，最优权重 b＝(r−2)/4，乘子 λ＝(5b−1)/4
- λ 衡量最小方差的一半对门槛的变化率，最小方差的导数为 2λ

</details>

</details>

<details>
<summary>练习与面试</summary>

- [先做判断 · 局部最优、最小值存在性与门槛价格](https://alan200107.github.io/operations-research-done-right_zh/#ch05-s2)

<details>
<summary>动手实验 · 有效前沿、奇异协方差与唯一性</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch05-s12)

- 半正定（PSD）只保证凸性，须再看可行方向上的曲率
- 秩一协方差也可能在预算线上严格凸，另加 ridge 惩罚会改变目标
- 有效前沿上的组合无法在不增加风险的同时提高期望收益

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

- 匹配选取端点互不重复的资格边，完美匹配须覆盖两侧所有点
- 沿两端未匹配的交替路翻转选边状态，匹配增加一条边

</details>

<details>
<summary>6.1.2　Hall 定理与缺额集合</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch06-s5)

- N(S) 是工单集合 S 的所有合格机台的并集
- 能覆盖所有工单，当且仅当每个工单子集 S 都满足 |N(S)|≥|S|
- 若有缺额，至少 |S|−|N(S)| 张工单无法安排

</details>

</details>

<details>
<summary>6.2　最小费用指派的对偶证书</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch06-s6)

<details>
<summary>6.2.1　行价与列价构造费用下界</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch06-s7)

- 每条资格边上行价 uᵢ 与列价 vⱼ 满足 uᵢ＋vⱼ≤cᵢⱼ
- 方阵指派以行列价总和为下界。空位可闲置时，还须限制列价 vⱼ ≤ 0

</details>

<details>
<summary>6.2.2　行列约简与同值证书</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch06-s8)

- 方阵例中先扣各行最低价，再取剩余成本的各列最低价
- 若完美匹配的每条边费用都等于行列价之和，就达到下界

</details>

</details>

<details>
<summary>6.3　修复资格缺口与验证排班</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch06-s9)

<details>
<summary>6.3.1　新增资格边如何缩小缺额</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch06-s10)

- 要缩小集合 S 的缺额，须把其中工单连到原邻居集合之外
- 修复一组缺额后，还要核查其他工单集合

</details>

<details>
<summary>6.3.2　子集检查与排列枚举互证</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch06-s11)

- n 单 n 机时，检查 2ⁿ−1 个非空子集或至多 n! 个排列
- 两种穷举应对可行性给出相同结论，规模大时改用增广路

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

- 各边流量满足 0≤f≤u，u 为该边容量
- 无损耗且库存不变时，中间点流入等于流出
- 最大化源点净流出量，它等于汇点净流入量

</details>

<details>
<summary>7.1.2　节点拆分与单位容量匹配网络</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch07-s5)

- 将设备拆为进、出两点，用中间一条容量边限制总处理量
- 源点、工单、合格机台、汇点依次相连，单位容量整数流对应匹配

</details>

</details>

<details>
<summary>7.2　残量增广与流割对偶</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch07-s6)

<details>
<summary>7.2.1　残量网络与反向撤销</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch07-s7)

- 原边容量 u、流量 f，正向残量为 u−f，反向残量为 f
- 沿源汇路径按最小残量增广，反向走表示减少原流量
- 整数容量下从零开始这样增广，有限步内可得整数最大流

</details>

<details>
<summary>7.2.2　最大流最小割定理</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch07-s8)

- 任一可行流的流值不超过任一源汇割的容量，割容量只计离开源侧的边
- 无增广路时，残量网络中源点可达集给出与流值相等的最小割

</details>

</details>

<details>
<summary>7.3　识别瓶颈与评估扩容</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch07-s9)

<details>
<summary>7.3.1　从残量可达集恢复最小割</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch07-s10)

- 串联无旁路时，较小容量既是可实现的流值，也是割给出的上界
- 串联容量从 (10, 10) 增至 (14, 10)，残量可达集扩大，吞吐量不变

</details>

<details>
<summary>7.3.2　多个最小割与扩容条件</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch07-s11)

- 有限网络只增容时，最大流严格上升当且仅当所有原最小割容量均增加
- 若要求提升指定幅度，还须核查其他接近瓶颈的割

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

- 约化成本＝边的单位费用＋起点势−终点势
- 势差沿途相消，同端点路径的费用排序与环总费用不变

</details>

<details>
<summary>8.1.2　正向增运与反向撤单</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch08-s5)

- 正向残量＝容量−流量，按原单价增运
- 全额可退时反向残量等于已分配流量，单价取原价的相反数

</details>

</details>

<details>
<summary>8.2　最小费用流的可行性与最优性</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch08-s6)

<details>
<summary>8.2.1　容量约束与节点供需平衡</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch08-s7)

- 流量满足 0 ≤ f ≤ 容量，最小化各边单位运费乘流量之和
- 每个节点的流出量−流入量＝净供给
- 供需平衡后，用超级源汇检验最大流能否达到总供给

</details>

<details>
<summary>8.2.2　残量网络的负环判据</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch08-s8)

- 可行流最优当且仅当正残量边中没有负费用有向环
- 同一供需下两份可行流之差可沿残量边分解为环流之和

</details>

</details>

<details>
<summary>8.3　负环消去与最优性证书</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch08-s9)

<details>
<summary>8.3.1　沿负环调整的步长与费用</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch08-s10)

- 步长取环上最小残量，费用改变量＝步长×环的单位费用
- 容量为有限整数且初始流为整数时，按此规则有限步终止

</details>

<details>
<summary>8.3.2　用节点势验证最优性</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch08-s11)

- 全部正残量边的约化成本非负，即可证明当前可行流最优
- 此时流量为正且未满的原边约化成本为零
- 无负环时，从超级源向所有点连零费用边，取 Bellman–Ford 最短路距离为势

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

- 双随机矩阵非负，各行和与各列和均为 1
- 对正数格应用 Hall 条件找完美匹配，逐次分解为置换矩阵的凸组合

</details>

<details>
<summary>9.1.2　整数极点与分数最优解</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch09-s5)

- 普通方阵指派的极点恰为可行置换矩阵，故可行时有整数最优解
- 不同最优排法的凸组合也最优，可能出现分数

</details>

</details>

<details>
<summary>9.2　全幺模性（TU）与整数性保证</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch09-s6)

<details>
<summary>9.2.1　全幺模矩阵的子式判据</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch09-s7)

- TU 要求所有方形子矩阵的行列式都属于 {−1, 0, 1}
- 指派约束的机器行变号后得到有向图关联矩阵，可按列展开归纳证明

</details>

<details>
<summary>9.2.2　整数右端项与极点证明</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch09-s8)

- 若矩阵为 TU，右端项与变量上下界均为整数，则所有极点取整数值
- 满秩活跃约束方阵的行列式为 ±1，可用克拉默法则求证

</details>

</details>

<details>
<summary>9.3　共享资源约束与整数间隙</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch09-s9)

<details>
<summary>9.3.1　共享治具截出分数极点</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch09-s10)

- 两格对角分配量均为 t，共用一套治具时 2t ≤ 1，新极点为 t＝½
- 新增约束使某个子式的绝对值为 2，失去 TU 保证后，整数间隙仍可能为零

</details>

<details>
<summary>9.3.2　整数间隙与扩容价值</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch09-s11)

- 最小化时，绝对整数间隙＝整数最优值−LP 松弛最优值
- 扩容实际节省额＝LP 预计节省额＋原间隙−新间隙
- 一套治具时，松弛可取 t＝½，整数解只能取 0，最低费用分别为 5 和 8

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

- MILP 用二元变量记录启用状态，用连续变量表示工时
- 逐一固定开关组合后解线性规划，再比较各可行组合的最优值

</details>

<details>
<summary>10.1.2　固定费用与变动费用</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch10-s5)

- 总成本＝自有工时费＋外包工时费＋每班一次的启用费
- 本例每小时节省 3，启用费 24，使用 8 小时与全外包打平
- 自有工时 x、外包工时 y、开关 z 的成本为 2x＋5y＋24z

</details>

</details>

<details>
<summary>10.2　大 M（Big-M）与开机逻辑</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch10-s6)

<details>
<summary>10.2.1　从物理容量推导有效上界</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch10-s7)

- 工时 x、开关 z 满足 x ≤ Mz，M 要覆盖所有合法开机工时
- 一般情形下，按约束解除时可能超出原上限的最大值确定放宽量

</details>

<details>
<summary>10.2.2　单向蕴含与最低开机量</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch10-s8)

- 联动上界保证正工时必开机，但允许开机后空转
- 合同要求至少加工两小时时才加下界 x ≥ 2z

</details>

</details>

<details>
<summary>10.3　整数模型等价性与 LP 松弛强度</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch10-s9)

<details>
<summary>10.3.1　大 M 的取值与整数凸包</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch10-s10)

- 在整数可行域相同时，缩小松弛域不会降低最小化问题的下界
- 单机产能为 10 时，0≤x≤10z 与 0≤z≤1 刻画两种状态的凸包

</details>

<details>
<summary>10.3.2　用 milp 对比松弛与整数成本</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch10-s11)

- 保留物理容量，分别求解连续松弛和只限制开关为整数的模型
- 本例 M 从 100 降到 10，松弛下界从 32.4 升到 54
- M＝6 误删合法方案，得到的 60 不能作为原问题的下界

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

- 本例在松弛解中找违反整数要求的开关变量，连续工时允许取小数
- 固定开关后重新优化工时，直接舍入可能违反联动约束

</details>

<details>
<summary>11.1.2　互斥分支与整数解覆盖</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch11-s5)

- 整数变量 w 的松弛值若为 3.7，分成 w ≤ 3 与 w ≥ 4
- 分支排除当前分数点，同时保留所有整数可能性

</details>

</details>

<details>
<summary>11.2　最小化问题的定界与剪枝</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch11-s6)

<details>
<summary>11.2.1　可行上界与全局下界</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch11-s7)

- 最佳已知可行成本是上界 U，节点 LP 最优值给出该节点下界
- 全局下界 L 取 U 与所有未排除节点下界中的最小值

</details>

<details>
<summary>11.2.2　不可行、界支配与整数剪枝</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch11-s8)

- 只求一个最优解时，松弛已证不可行或节点下界 ≥ U 即可剪枝
- 若松弛最优点满足整数要求，便可用它更新上界并结束该节点

</details>

</details>

<details>
<summary>11.3　最优性间隙与终止状态</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch11-s9)

<details>
<summary>11.3.1　绝对间隙与相对间隙</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch11-s10)

- 上下界有限时，绝对间隙 U−L 是当前方案可能多花的金额上限
- 本章在 U ≠ 0 时用 (U−L)/|U|，平移目标可能改变相对间隙

</details>

<details>
<summary>11.3.2　区分超时、有解与已证不可行</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch11-s11)

- 超时未找到可行解不能证明不可行，有候选时仍须复核原始约束
- 分别记录停止原因、候选成本、有效下界和最优性容差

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

- 线性目标在整数可行集及其凸包上的最优值相同
- 割要保留全部整数可行点，同时排除当前松弛点

</details>

<details>
<summary>12.1.2　聚合取整与背包覆盖割</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch12-s5)

- 对 ≤ 型约束作非负组合，若左端在整数可行解上恒为整数，可将右端向下取整
- 0–1 背包中，若集合 C 内货物总重超限且重量均为正，最多选 |C|−1 件

</details>

</details>

<details>
<summary>12.2　列生成与受限主问题</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch12-s6)

<details>
<summary>12.2.1　装载模式与派车模型</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch12-s7)

- 每列对应一种合法装法，最小化总车数并要求每件货恰好运走一次
- 受限 LP 最优值不低于完整 LP 最优值，未必是原整数问题的下界

</details>

<details>
<summary>12.2.2　对偶价格与模式约化成本</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch12-s8)

- 每车成本为 1 时，模式约化成本＝1−车内各件货的对偶价格之和
- 负约化成本说明当前对偶价格不满足该列的约束，退化时加列未必降低最优成本

</details>

</details>

<details>
<summary>12.3　分离、定价与最优性证明</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch12-s9)

<details>
<summary>12.3.1　分离找割，背包定价找列</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch12-s10)

- 分离寻找被当前点违反的有效不等式，只查一类割可能遗漏其他割
- 用受限主问题的最优对偶价格，在容量限制下最大化装车货物的价格和
- 每车成本为 1 时，证明最大价格和 ≤ 1 即可确认完整 LP 最优

</details>

<details>
<summary>12.3.2　完整松弛与整数最优性</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch12-s11)

- 车数必为整数时，可将完整 LP 最优值向上取整得到派车数下界
- 仅在已生成列上求整数解可能遗漏最优方案，必要时在分支节点继续定价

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

- 统一单位和时间原点，连续约束按绝对容差与相对容差检验残差
- 先检查数值有限且接近合法整数，再取整并复核全部原始约束

</details>

<details>
<summary>13.1.2　工单主键与逐行计数</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch13-s5)

- 按主表生成必做工单，保留没有合格机台的工单并报告冲突
- 结果按编号逐行计数，提前去重会掩盖重单

</details>

</details>

<details>
<summary>13.2　冲突证明与不可行诊断</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch13-s6)

<details>
<summary>13.2.1　用 Hall 条件定位资格冲突</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch13-s7)

- 一机一单时，若某组工单的合格机台总数少于工单数，则无法全配
- 即便匹配成功，仍须检查治具和工时等额外条件

</details>

<details>
<summary>13.2.2　删行法与不可约不可行子系统（IIS）</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch13-s8)

- 固定变量域，删行后仍证实不可行才永久移除该行，超时未决则保留
- IIS 本身无解，删去其中任一行即可行，但行数未必最少
- 给容量加入非负松弛量并最小化它，可量化缺额

</details>

</details>

<details>
<summary>13.3　独立验解与回归测试</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch13-s9)

<details>
<summary>13.3.1　用原始规则复核方案与成本</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch13-s10)

- 从原表验证编号、资格、容量和治具用量，避免复用建模时的筛选逻辑
- 方案可行后再逐行重算费用，与报告值核对

</details>

<details>
<summary>13.3.2　小例穷举与置换测试</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch13-s11)

- 用穷举建立基准，一致重命名或调整行序应保持最优值
- 费用不变时放宽容量，最小成本不会上升，比较前须确认两次均已证优

</details>

</details>

<details>
<summary>练习与面试</summary>

- [先做判断 · 漏写约束、资格瓶颈与冲突规模](https://alan200107.github.io/operations-research-done-right_zh/#ch13-s2)

<details>
<summary>动手实验 · 注入漏单、重单、禁配和治具超用错误</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch13-s12)

- 多轮检查前先保存输入行，避免迭代器耗尽后漏查
- 先核对每个工单的出现次数，只给通过检查的方案计价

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

- 恰好交付 12 吨，目标为各线固定费与变动费之和最小
- 固定开机组合后按单位费用从低到高生产，比较所有可行组合的成本

</details>

<details>
<summary>14.1.2　大 M、覆盖割与指示约束</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch14-s5)

- 保留物理容量后，可用宽松或紧的大 M，也可用指示约束表达停机即零产量
- 本例任一条线都无法独立交货，故可添加至少开两条线的覆盖割

</details>

</details>

<details>
<summary>14.2　显式松弛、根节点界与最终界</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch14-s6)

<details>
<summary>14.2.1　用等效单价复算连续松弛</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch14-s7)

- 仅用大 M 联动且固定费为正时，等效单价＝单位费＋固定费/M
- 本例宽松版、紧约束版与加覆盖割版的下界依次为 18、42、333/7
- 直接删除指示约束会丢失启用逻辑，不能据此比较模型松弛强度

</details>

<details>
<summary>14.2.2　Gurobi 的 MIP 日志</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch14-s8)

- 预处理可收紧系数，日志中的根节点界可能高于手写松弛的下界
- 最小化时 Incumbent 是可行上界，BestBd 是全局下界

</details>

</details>

<details>
<summary>14.3　求解状态、数值验收与冲突排查</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch14-s9)

<details>
<summary>14.3.1　限时返回与原始残差检查</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch14-s10)

- OPTIMAL 表示容差内最优，超时后有候选解才可读取其数值
- Gurobi 用 SolCount &gt; 0 判断是否有候选解
- 开关取整后按实际容量复查产量、交付总量和成本，防止大 M 放大误差

</details>

<details>
<summary>14.3.2　用 IIS 追查产能冲突</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch14-s11)

- 已证不可行后用 computeIIS 定位订单等式与产能上界的冲突
- 局部冲突消除后仍须同步更新变量界和联动系数，再求解整个模型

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

- 逗留时间＝完工时刻−到达时刻
- 延迟＝完工时刻−交期，提前完工时为负
- 同一批工单的到达时刻固定，总逗留时间与总完工时间相差常数

</details>

<details>
<summary>15.1.2　拖期与按时率</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch15-s5)

- 拖期＝max(0, 延迟)，最大拖期＝max(0, 最大延迟)
- 总拖期相同，按时完成的工单比例仍可能不同

</details>

</details>

<details>
<summary>15.2　单机排序的相邻交换证明</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch15-s6)

<details>
<summary>15.2.1　最短工时优先 SPT</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch15-s7)

- 单机无换型、不可抢占，独立工单同时就绪且工时固定
- 连续加工时把相邻的长、短工单对调，总完工时间减少两者的工时差
- 消去全部工时逆序对，得到使总完工时间最小的排列

</details>

<details>
<summary>15.2.2　最早交期优先 EDD</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch15-s8)

- 独立工单同时就绪、工时固定、单机无换型且不可抢占，EDD 最小化最大延迟
- 交换交期逆序的相邻工单，最大延迟不会增加
- 最大延迟最小的顺序未必使按时率最高

</details>

</details>

<details>
<summary>15.3　到达时刻与主动空闲</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch15-s9)

<details>
<summary>15.3.1　分批到达时的固定顺序排程</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch15-s10)

- 最早开工时刻＝max(前单完工时刻, 本单到达时刻)
- 若提前交付也受罚，尽早开工可能吃亏

</details>

<details>
<summary>15.3.2　已知急单到达时刻时的等待决策</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch15-s11)

- 提前留出机台可能降低最大延迟
- 单个工单的延迟下界＝到达时刻＋工时−交期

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

- 完工时刻＝开工时刻＋固定工时
- 工时、释放时刻、交期和停机区间须用同一时间单位

</details>

<details>
<summary>16.1.2　前序约束与排程时域</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch16-s5)

- 开工不能早于当前时刻、释放时刻及所有前序完工时刻
- 本例可从全部释放且机台恢复后串行加工，得到时域上界

</details>

</details>

<details>
<summary>16.2　CP-SAT 资源约束与目标</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch16-s6)

<details>
<summary>16.2.1　机台互斥与 NoOverlap</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch16-s7)

- 同一机台上的任意两道工序必须有一道先完成，另一道才开工
- 把停机作为固定区间加入对应机台
- 约束传播先排除不可能的顺序，仍有选择时再分支搜索

</details>

<details>
<summary>16.2.2　共享治具与加权总拖期</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch16-s8)

- 一道工序同时占机台和治具时，把它的同一区间放入两组互斥约束
- 每张工单按末道工序的拖期乘权重，求和后最小化
- 交期允许违反，找到可行排程并不保证拖期罚值最小

</details>

</details>

<details>
<summary>16.3　排程的独立可行性检验</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch16-s9)

<details>
<summary>16.3.1　半开区间的相交判据</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch16-s10)

- 两段正时长作业重叠，当且仅当较晚开工时刻早于较早完工时刻
- 若清洁只占治具，仅延长治具的占用区间

</details>

<details>
<summary>16.3.2　按资源扫描排程冲突</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch16-s11)

- 先查工序遗漏或重复，再查释放、前序与停机约束
- 单容量资源按开工排序，若开工早于此前最晚完工则冲突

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

- 从仓库出发，恰好访问每位客户一次并回仓，最小化总里程
- 每点一进一出仍允许出现与仓库分离的子环

</details>

<details>
<summary>17.1.2　子环消除与车辆路径问题 VRP</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch17-s5)

- 单车模型要求每个非空客户子集至少有一条弧通往集合外
- 多车还须分配客户并逐车核验回仓、载重和访问顺序

</details>

</details>

<details>
<summary>17.2　固定路线的服务时间窗</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch17-s6)

<details>
<summary>17.2.1　正推最早开工与离开时刻</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch17-s7)

- 最早开工＝max(到达时刻, 窗口起点)
- 开工窗口仅限制服务开始时刻，离开时还要加上服务时长

</details>

<details>
<summary>17.2.2　倒推最迟开工与等待余量</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch17-s8)

- 最迟开工＝min(本窗上限, 下站最迟开工−本站服务时长−车程)
- 若最早开工晚于最迟开工，该顺序不可行

</details>

</details>

<details>
<summary>17.3　局部搜索与候选路线验收</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch17-s9)

<details>
<summary>17.3.1　2-opt 反转与里程变化</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch17-s10)

- 切断两条边，将中间客户序列反转后重新连接
- 距离对称时，里程变化＝新接两条边的总长−原两条边的总长

</details>

<details>
<summary>17.3.2　时间窗复查与邻域局部最优</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch17-s11)

- 从改动处往后重查时间窗，可行路线只接受可行且更短的反转
- 遍历所有反转均无改进，只能证明在该邻域内局部最优
- 一次扫描有 O(n²) 个候选，逐站验时最坏需 O(n³) 时间

</details>

</details>

<details>
<summary>练习与面试</summary>

- [先做判断 · 连通性、出发时刻与改线效果](https://alan200107.github.io/operations-research-done-right_zh/#ch17-s2)

<details>
<summary>动手实验 · 改线前后的里程与到达时刻</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch17-s12)

- 核对仓库起终点、客户编号和访问次数，再比较里程和到达时刻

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

- 需求为期望有限的非负整数，售价 &gt; 进价 &gt; 残值，缺货时订单流失
- 单位缺货损失＝售价−进价，单位过量损失＝进价−残值
- 相对已知需求时的利润，期望损失最小等价于期望利润最大

</details>

<details>
<summary>18.1.2　售罄造成需求右删失</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch18-s5)

- 销量＝min(需求, 备货量)，售罄时只知道需求下界
- 直接删除售罄日会丢失高需求样本

</details>

</details>

<details>
<summary>18.2　边际差分与最优订货量</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch18-s6)

<details>
<summary>18.2.1　离散凸性与临界分位数</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch18-s7)

- 单位缺货损失 cᵤ、过量损失 cₒ 均为正，临界比例 α＝cᵤ/(cᵤ＋cₒ)
- 多订一件的期望损失增量为 (cᵤ＋cₒ) P(需求 ≤ q) − cᵤ，随订量 q 不减
- 最小最优订量是使 P(需求 ≤ q) ≥ α 的最小非负整数 q

</details>

<details>
<summary>18.2.2　离散分布的并列最优区间</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch18-s8)

- 设 F(q) 为需求不超过 q 的概率，F(−1)＝0
- 整数订量 q 最优当且仅当 F(q−1) ≤ α ≤ F(q)
- 需求仅为 2 或 7 且 P(需求＝2)＝α 时，2 至 7 都最优

</details>

</details>

<details>
<summary>18.3　预测误差与决策损失</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch18-s9)

<details>
<summary>18.3.1　均值、中位数与分位数的目标</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch18-s10)

- 平方误差选均值，绝对误差选中位数，非对称损失选相应分位数
- 五天例中，订 2 件比订 7 件绝对误差更小，期望损失却更大

</details>

<details>
<summary>18.3.2　分位数回归与样本外检验</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch18-s11)

- 分位数回归的检查损失对低估和高估分别按 α 和 1−α 计罚
- 用下单前可知的信息估计分位数，再用后续需求评估实际成本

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

- 报价前记日期和余票，接单时还须知道当前报价
- 合并历史须保证可选动作一致，同一动作的收益与转移条件分布相同

</details>

<details>
<summary>19.1.2　情景树与信息到达顺序</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch19-s5)

- 今天接单时尚不知道明天是否来人，不能按明天的结果选择今天的动作
- 逐情景先取最大再平均，可能高估可实现的期望收入

</details>

</details>

<details>
<summary>19.2　有限期价值函数与逆向递推</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch19-s6)

<details>
<summary>19.2.1　Bellman 方程与终端条件</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch19-s7)

- 本例期末或售罄后价值为零。设明天有 k 张余票的期望最优收入为 V(k)
- 今天有 k ≥ 1 张余票，以概率 p 收到单张报价 r，来电后再选接或拒
- 报价前的价值为 (1−p)V(k)＋p max{V(k), r＋V(k−1)}

</details>

<details>
<summary>19.2.2　容量机会成本与接单门槛</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch19-s8)

- 机会成本＝明天保留全部余票的价值−少留一张时的价值
- 有票时，单张报价达到这一边际价值就接单，不能用每张票的平均价值替代

</details>

</details>

<details>
<summary>19.3　价值表与策略执行</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch19-s9)

<details>
<summary>19.3.1　三天售票的价值表</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch19-s10)

- 按日期倒推每种余量的最大期望收入
- 多留一张票的价值取决于还剩几张，不能直接累加未来各天的期望报价

</details>

<details>
<summary>19.3.2　滚动存储与多张票的接单门槛</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch19-s11)

- 按天数 T、容量 K 倒推需 O(TK) 时间，只求期初价值可保留两行
- 逐日执行可按日期和余量保存接单门槛
- 容量足够时，整单票款与售出前后两种余量的未来价值之差比较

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

- 可见历史相同的情景必须共用同一决策
- 需求揭晓前共用预订量，揭晓后可分情景安排加急量

</details>

<details>
<summary>20.1.2　完美信息的期望价值（EVPI）</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch20-s5)

- 完美信息价值＝事先签约的最低期望成本−预知需求时的期望最优成本
- 合同与可选行动不变时，这是风险中性买方愿付的信息费上限

</details>

</details>

<details>
<summary>20.2　两阶段随机规划与补救</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch20-s6)

<details>
<summary>20.2.1　预订与加急的线性规划</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch20-s7)

- 各情景的预订量＋加急量 ≥ 对应需求，变量均非负
- 最小化一次预订费与按情景概率加权的加急费之和
- 每单位预订费 2 元、加急费 5 元。加急量有上限时须逐情景检查可行性

</details>

<details>
<summary>20.2.2　期望成本的分段斜率</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch20-s8)

- 预订量位于 (4, 10) 时，期望成本斜率＝2−5×高需求概率
- 相对最优预订策略，按均值预订多花 1.2 元，预知需求能省 3.6 元

</details>

</details>

<details>
<summary>20.3　鲁棒优化与最坏预算约束</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch20-s9)

<details>
<summary>20.3.1　区间不确定性与最坏成本</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch20-s10)

- 需求 d 在 [4, 10] 内。选预订量 q ≥ 0，使成本 2q＋5 max(0,d−q) 的最大值最小
- 本例成本随需求单调不减，最坏值可在区间上端取得
- 本例预订 10 单位可把最坏成本降至最低，为 20 元

</details>

<details>
<summary>20.3.2　最坏支出上限与期望成本权衡</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch20-s11)

- 约束每一种可能需求下的总支出，再按给定概率最小化期望成本
- 若预算低于可达到的最小最坏成本，则无可行方案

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

- 现场按实际发生时刻推进，策略只能读取已经送达的消息
- 初态与可见历史相同，确定性策略应发出相同指令，执行结果仍可能不同

</details>

<details>
<summary>21.1.2　任务状态与可重排范围</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch21-s5)

- 锁定已完工记录，保留不可中断工序的剩余资源占用
- 确认未开工才可重排，已派工未确认时先核实

</details>

</details>

<details>
<summary>21.2　离散事件模拟与资源占用</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch21-s6)

<details>
<summary>21.2.1　同刻事件的处理顺序</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch21-s7)

- 时钟跳到下一个可能改变决策或现场状态的时刻
- 本例先结算完工，再处理已到消息，最后从新状态派工

</details>

<details>
<summary>21.2.2　维护区间与不可中断工序</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch21-s8)

- 工序完工不晚于停机开始，或工序开工不早于复机时刻
- 仅检查开工时设备是否可用会漏掉加工途中的冲突

</details>

</details>

<details>
<summary>21.3　新旧排程的衔接与验解</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch21-s9)

<details>
<summary>21.3.1　冻结历史与开工下界</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch21-s10)

- 开工下界取重排时刻、释放时刻、已锁定前序完工时刻的最大值
- 保留待排工序间的先后约束，复查跨越重排时刻的占用

</details>

<details>
<summary>21.3.2　限时优化与基线回退</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch21-s11)

- 先按当前状态生成并验解基线，超时无更好合格方案时回退
- 若基线也不可执行，停止下发冲突任务并上报缺口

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

- 固定初态和外部消息，按场景、工单、工序预先分配随机工时
- 各策略生成自己的完工记录，同一随机种子未必能对齐工单耗时

</details>

<details>
<summary>22.1.2　统一发令时限与独立验解</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch22-s5)

- 用同一时限和独立检查器验收两边的排程
- 候选不合格时，按及时执行的回退方案计分，否则记录失败

</details>

</details>

<details>
<summary>22.2　配对成本差与统计分母</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch22-s6)

<details>
<summary>22.2.1　逐场景计算实际节省</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch22-s7)

- 节省＝基线成本−新策略实际执行成本
- 除平均节省外，还要查改善是否集中在少数场景

</details>

<details>
<summary>22.2.2　零改善、负节省与缺失配对</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch22-s8)

- 同价记零，成本增加记负，任一侧未能派工则该对节省缺失
- 报告平均节省时列明可比较的场景数、总场景数和双方失败数

</details>

</details>

<details>
<summary>22.3　从回放结果到实际收益</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch22-s9)

<details>
<summary>22.3.1　求解状态与执行成本核对</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch22-s10)

- 逐行核对求解状态、耗时、验解、回退和最终成本
- 已知全部信息的离线最优值给出节省上限，实际收益须按发令时限重测

</details>

<details>
<summary>22.3.2　场景联合频率与加权期望</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#ch22-s11)

- 若场景覆盖未来且类内节省稳定，按留出班次的联合频率加权
- 重复抽取少量人工场景无法推断真实发生概率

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

- 时刻 2 先结算完工，再读取停机和插单通知
- 工序占用 [开始, 结束)，机台与共享治具都要查

</details>

<details>
<summary>第 2 步　加权总拖期模型与独立验解</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#cA-s3)

<details>
<summary>EDD 基线与 CP-SAT 排程</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#cA-s4)

- 工单完工时刻 Cᵢ、交期 dᵢ，最小化加权总拖期 ∑ᵢ wᵢ max(0, Cᵢ − dᵢ)
- 基线先比最早开工时刻，再比交期。模型允许主动空闲
- 交期按工单末道工序计一次，机台、治具分别用 NoOverlap 约束

</details>

<details>
<summary>从工艺表重建约束并核对导出表</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#cA-s5)

- 每道待排工序恰好出现一次，核对释放、工时和前序
- 分别检查机台、治具、停机时段，再独立计算拖期

</details>

</details>

<details>
<summary>第 3 步　故障注入与限时回退</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#cA-s6)

- 分别制造跨机台的治具冲突和停机期间开工
- 求解无候选时，重新核验当前情景的基线

</details>

<details>
<summary>第 4 步　用瓶颈资源证明拖期下界</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#cA-s7)

- 仅插单时，按治具总工时推算最早完工时刻
- 停机并插单时，比较 M2 上两道工序的两种次序

</details>

<details>
<summary>第 5 步　同一批工单上比较五种策略</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#cA-s8)

<details>
<summary>最优值与验解结果的性质测试</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#cA-s9)

- 权重全翻倍，最优值翻倍，最优排法可能有多个
- 导出行倒序不改变验解结果，重复一行应被拒绝

</details>

<details>
<summary>派工规则、相邻交换与限时优化</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#cA-s10)

- 逐例配对 EDD、SPT、加权贪心、Swap 和 CP-SAT
- Swap 只接受可行且严格改善的交换，一轮扫描未必局部最优

</details>

<details>
<summary>整数下界、求解状态与相对间隙</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#cA-s11)

- binary64 在 2⁵³ 以上会跳过部分整数，应读取整数下界 L
- 下界 L ≤ 最优值 ≤ 可行成本 J，间隙为 (J − L) / max(1, J)
- FEASIBLE 表示有可行解，OPTIMAL 还须核对 L = J

</details>

</details>

<details>
<summary>第 6 步　复现实验与交付排程建议</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#cA-s12)

- 保留实例、种子、时限与逐例结果，注明回退条件
- 同时报告可行率和成本，不能把无候选记为零成本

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

- V(载重, 体积) 表示未来价值，整票占用的机会成本为 V(2,2) − V(1,1)
- 逐项扣减须更新剩余容量，从同一起点报价会重复计损

</details>

<details>
<summary>接单阈值、平局与误拒损失</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#cB-s4)

- 明日到单概率为 p，比较今日报价与未来期望收入损失 100p
- 严格分歧区间不含平局端点，端点损失取决于接单规则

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

- FCFS 按到达顺序，SJF 按估计工时。开工等待和首词延迟分开计
- Guard 在派工时优先处理久等请求，无法中断当前服务，不能保证硬时限

</details>

<details>
<summary>第 2 步　用排队论核对系统人数和停留时间</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#cC-s3)

<details>
<summary>人数曲线面积与 Little 定律</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#cC-s4)

- 空系统到空系统，人数曲线下面积等于总停留时间
- 长期稳定且边界影响消失时，平均人数 L＝到达率 λ × 平均停留时间 W
- 若只统计排队人数，L＝λW 中的 W 也只计开工前等待

</details>

<details>
<summary>M/M/1 的稳态与拥塞</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#cC-s5)

- 泊松到达、独立指数服务、单台服务器、先到先服务、等候空间无限
- 到达率 λ 小于服务率 μ 时，稳态平均停留 W = 1/(μ − λ)
- 批量推理的首词延迟不能直接套用此式

</details>

</details>

<details>
<summary>第 3 步　预填充、解码与动态组批</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#cC-s6)

- TTFT 从到达算到首词，包含排队和预填充
- TPOT＝(末词时刻−首词时刻)/(输出词元数−1)，单词元样本除外
- Batch 按队首顺序取能装下的连续前缀，最多 4 条，批内不补位

</details>

<details>
<summary>第 4 步　四种策略的回放、审计与评分</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#cC-s7)

- 先验可行性和耗时，再按当时可见信息核对选单，最后评分
- 默认吞吐窗口从首个到达延续到末个完成，平移时钟不改变结果
- 首词延迟 P95 降低时，P99 仍可能上升

</details>

<details>
<summary>第 5 步　KV 缓存预算与两项尾延迟约束</summary>

[阅读本节](https://alan200107.github.io/operations-research-done-right_zh/#cC-s8)

- 每个请求预留输入长度加 32 个词元槽，增大批次会增加每轮解码耗时
- 同时核对 TTFT 与 TPOT 的 P99，合成耗时须经实机校准才能用于部署

</details>

</blockquote>

</details>

</blockquote>

</details>

</details>
