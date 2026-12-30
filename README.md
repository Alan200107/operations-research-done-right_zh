# 运筹优化的数学原理与求职实战

**[在线阅读](https://alan200107.github.io/operations-research-done-right_zh/)** · [从第 01 章开始](https://alan200107.github.io/operations-research-done-right_zh/#ch01) · [下载全书与代码](https://github.com/Alan200107/operations-research-done-right_zh/archive/refs/heads/main.zip) · [单文件与示例下载](https://alan200107.github.io/operations-research-done-right_zh/#download) · [车间项目](projects/A.md) · [航空货运案例](projects/B.md) · [推理调度](projects/C.md)

两张工单争一台机器，按顺序挑便宜的机台要花 101 元，换个顺序只花 4 元。怎样证明 4 元已经是最低成本？如果两张工单还要抢同一套治具，原来的证明哪里会失效？

这本书从这两张工单讲起，逐步加入容量、固定费用、工序顺序、未知需求和停机通知。学完后，你可以把业务规则写成数学模型，用求解器找方案，再从原始数据独立核对可行性、最优性和实际改善。

## 全书思维导图

**[打开横向交互导图](https://alan200107.github.io/operations-research-done-right_zh/#map)** · [在 GitHub 逐层展开](MINDMAP.md)

点标题或圆形箭头逐层展开，再点一次收起。**点紫色要点打开复习卡**，可以同时看到核心公式、直观理解和一个具体算例。点「上一张」「下一张」或按左右方向键，就能连续复习本章。关闭卡片会回到原来的导图位置。需要看推导时，点小节旁的书本图标。

例如，搜索「临界分位数」并按回车，展开第 18 章的对应小节。点开紫色要点，就能核对缺货和积压损失如何决定订货量。所有卡片都已嵌入单文件阅读版，离线也可使用。

[![运筹优化思维导图，已展开第一篇的五章。点击打开交互版](reader/map-preview.png)](https://alan200107.github.io/operations-research-done-right_zh/#map)

在图中拖动可平移，放大、缩小或适应屏幕可调整视野。输入标题关键词并按回车可依次定位匹配项。单文件阅读版离线也能使用，展开和搜索都在本地完成。

## 怎样使用这本书

建议具备线性代数、微积分、基础概率和 Python 读写能力。沿用 [LLM-done-right_zh](https://github.com/Alan200107/LLM-done-right_zh) 的结构，每章先做 3 道判断题，围绕一个问题读 3 节、6 个知识点。合上解答，独立推导关键一步，运行实验并改一个输入，再做 3 道自测和 1 道面试追问。每道自测可单独展开提示，写出思路后再核对解答。

**全书预计 78 小时。** 环境和数据 2 小时，22 章正文与练习 49 小时，两项实战和一个综合案例 19 小时，排错与复核预留 8 小时。按 80 小时上限还留有 2 小时机动余量。读代码、做题、核对答案和写实验结论均已计入。第 14 章可直接使用书中实测日志，不要求安装商业软件。

在线版可直接使用交互算例、答题和笔记功能。单文件阅读版已内嵌正文、公式和示例包。记录保存在当前浏览器。从 20 章版迁移时，笔记、用时、完成状态与阅读位置按原主题保留，原有判断题仅第 21 章第 3 题需要重答。跨设备或切换在线与离线版本时，请使用「学习记录」导出与导入备份。导入会替换当前记录。

已有数学基础，可选[第一周 8 小时快速路线](https://alan200107.github.io/operations-research-done-right_zh/#fast)。首日用 20 分钟诊断，按证明能力跳过熟悉的 LP 或匹配例题，不自动勾选完成。接着用 175 分钟做[八段练习](https://alan200107.github.io/operations-research-done-right_zh/#focus)，用 4 小时从[五行请求](examples/queue.csv)完成[队列实作](https://alan200107.github.io/operations-research-done-right_zh/#challenge)，最后参加[45 分钟模拟面试](https://alan200107.github.io/operations-research-done-right_zh/#interview)。补例题最多 30 分钟，另留 30 分钟排错，全部用上共 9 小时。首次环境配置另计 2 小时。面试复用项目 A，实作替换后两轮复核，全书仍为 78 小时。

## 准备环境　·　2 小时

在解压后的仓库根目录打开终端。示例以 Python 3.12 测试，使用标准库、NumPy、SciPy 和 OR-Tools。以下命令适用于 macOS 与 Linux。

```sh
python3.12 -m venv .venv
source .venv/bin/activate
python examples/fixtures.py
python -m pip install -r requirements.txt
python examples/linear.py
```

Windows 可用 `py -3.12 -m venv .venv` 创建环境，在 PowerShell 中运行 `.\.venv\Scripts\Activate.ps1` 激活，再运行上面最后三行。若只下载了 HTML，请先解压阅读页里的示例包，在含 `examples` 目录的文件夹中运行命令。

第一段实验用标准库计算治具的价值。一套治具时应看到 LP 成本 5、整数成本 8。第二段会依次检查容量和固定费用。核对 `M = 100` 时下界为 32.4、整数成本为 54。初次运行先核对数字，对应的证明见第 09–11 章。

打开 [workshop.csv](examples/workshop.csv)，按工单号分组。每行依次是工单、工序号、机台、时长、是否需要治具、释放时刻、交期和权重。一格代表半小时。找出 D 的两道工序，检查它们最早何时可以执行。章内 Python 代码块可以单独保存为仓库根目录下的 `demo.py`，用 `python demo.py` 运行。

## 全书目录

每章的时间含读题与推导、动手实验、自测与口述三部分。可按下表设置计时，卡住时记下第一处不确定的推导，留到复核时集中处理。

| 章长 | 读题与推导 | 实验 | 自测与口述 |
|---|---:|---:|---:|
| 1 小时 | 25 分 | 15 分 | 20 分 |
| 1.5 小时 | 40 分 | 25 分 | 25 分 |
| 2 小时 | 50 分 | 40 分 | 30 分 |
| 2.5 小时 | 65 分 | 50 分 | 35 分 |
| 3 小时 | 75 分 | 65 分 | 40 分 |
| 4 小时 | 90 分 | 100 分 | 50 分 |
| 5 小时 | 100 分 | 140 分 | 60 分 |

### 第一篇　数学规划与连续优化　·　10 小时

| 章节 | 要解决的问题 | 小时 |
|---|---|---:|
| [01　从业务问题到数学模型](chapters/01.md) | 找出贪心指派花 101、最优指派花 4 的原因 | 1 |
| [02　线性规划的几何与求解](chapters/02.md) | 画可行域，区分最优边、无界和不可行 | 2 |
| [03　对偶理论与最优性证书](chapters/03.md) | 写出与可行成本相等的下界，拦住同价伪解 | 2.5 |
| [04　影子价格与敏感性分析](chapters/04.md) | 算清多买五小时产能最多值多少钱 | 1.5 |
| [05　凸优化、KKT 条件与二次规划](chapters/05.md) | 推导两资产有效前沿，复查收益门槛的乘子 | 3 |

### 第二篇　组合优化与网络结构　·　7 小时

| 章节 | 要解决的问题 | 小时 |
|---|---|---:|
| [06　二分匹配与最小费用指派](chapters/06.md) | 定位资格缺口，给出指派与价格证书 | 1 |
| [07　最大流与最小割](chapters/07.md) | 用同值的流和割证明瓶颈 | 1.5 |
| [08　残量网络与最小费用流](chapters/08.md) | 沿残量环撤回旧订单，核对费用变化 | 2 |
| [09　全幺模性与整数间隙](chapters/09.md) | 解释一套治具如何使整数性失效 | 2.5 |

### 第三篇　整数规划与求解器工程　·　15 小时

| 章节 | 要解决的问题 | 小时 |
|---|---|---:|
| [10　混合整数规划与强建模](chapters/10.md) | 为启用开关选择有效且紧的上界 | 3 |
| [11　分支定界与最优性间隙](chapters/11.md) | 读搜索树，说明超时时最多损失多少 | 3 |
| [12　割平面与列生成](chapters/12.md) | 推导有效割，找到值得加入的装载方案 | 2 |
| [13　不可行诊断与独立验解](chapters/13.md) | 追溯冲突，构造会被检查器拒绝的坏解 | 4 |
| [14　商业求解器与模型性能分析](chapters/14.md) | 对照四种启用模型，解释日志里的 18、42 和 48 | 3 |

### 第四篇　排程与路径优化　·　8 小时

| 章节 | 要解决的问题 | 小时 |
|---|---|---:|
| [15　排程理论与目标选择](chapters/15.md) | 用交换论证区分总完工时间与最大延迟 | 2 |
| [16　约束规划与 CP-SAT](chapters/16.md) | 建立 CP-SAT 模型，复查机台与治具时间线 | 5 |
| [17　车辆路径与局部搜索](chapters/17.md) | 反转路径片段并逐站检查时间窗 | 1 |

### 第五篇　不确定性与序贯决策　·　6 小时

| 章节 | 要解决的问题 | 小时 |
|---|---|---:|
| [18　报童模型与预测损失](chapters/18.md) | 用缺货与积压代价选订货分位数 | 2 |
| [19　动态规划与容量机会成本](chapters/19.md) | 从后向前算出今天的最低可接受报价 | 2 |
| [20　随机规划与鲁棒优化](chapters/20.md) | 计算信息价值，比较平均与最坏支出 | 2 |

### 第六篇　动态优化与系统评估　·　3 小时

| 章节 | 要解决的问题 | 小时 |
|---|---|---:|
| [21　离散事件与动态重排](chapters/21.md) | 冻结已执行工序，检查停机和插单后的旧计划 | 2 |
| [22　策略回放与实验评估](chapters/22.md) | 按情景比较改善，单列超时、回退与失败 | 1 |

### 第七篇　行业应用与求职项目　·　19 小时

| 实战与案例 | 要解决的问题 | 小时 |
|---|---|---:|
| [A　工业排程、性能比较与独立验证](projects/A.md) | 四种工单规模对照五种算法，用穷举和独立检查器验解 | 13 |
| [B　航空货运与多维容量决策](projects/B.md) | 综合案例，核算同时占用载重与体积的机会成本 | 1 |
| [C　LLM 推理调度与排队系统仿真](projects/C.md) | 用同一组请求比较等待保护、组批与尾部延迟 | 5 |

## 实验与复核

在仓库根目录运行脚本，例如 `python examples/portfolio.py`。下列脚本也可以从阅读版的示例包中解压使用。

| 实验 | 入口 | 自检 |
|---|---|---|
| 工时和固定费 | [linear.py](examples/linear.py) | 对照紧约束和宽松约束下的界 |
| 组合风险与收益门槛 | [portfolio.py](examples/portfolio.py) · [填写验解函数](examples/portfolio_task.py) | 对比两个秩一模型，独立核对一阶最优性 |
| 治具数量 | [fixtures.py](examples/fixtures.py) | 用精确分数核对松弛与整数指派 |
| 求解器比较 | [formulations.py](examples/formulations.py) | 松弛下界从 18 升至约 47.57，整数成本保持 48 |
| 车间基线 | [workshop.py](examples/workshop.py) | 最早交期与小规模穷举 |
| 共享资源 | [schedule.py](examples/schedule.py) | 用 CP-SAT 求解，核对工序和资源冲突 |
| 导出与回放 | [replay.py](examples/replay.py) | 读回八份 CSV，注入两次冲突，模拟一次超时 |
| 批量排程 | [benchmark.py](examples/benchmark.py) | 先核对 8 个小例，再比较 60 条实验记录 |
| 推理服务 | [serving.py](examples/serving.py) | 核对事件可行性，独立审计派工，再比较四种策略 |

预留的 8 小时可分成四轮，每轮 120 分钟。先复算符号与单位，再核对求解日志和不可行反例，接着从空输出目录复跑车间项目，最后复查推理仿真的时间线和结论。每轮记录一个错误、触发它的输入和修正后的证据。

## 资料索引

按需查阅定义和参数，用时已计入相应章节。

- **01–05**　[MIT 优化方法](https://ocw.mit.edu/courses/15-053-optimization-methods-in-management-science-spring-2013/pages/lecture-notes/) · [SciPy 线性规划](https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.linprog.html) · [凸优化第 4、5 章](https://web.stanford.edu/~boyd/cvxbook/)
- **06–09**　[Goemans 二分匹配讲义第 9–10 页](https://math.mit.edu/~goemans/18433S07/matching-notes.pdf#page=9) · [指派与费用流](https://developers.google.com/optimization/flow/assignment_min_cost_flow)
- **10–14**　[MIT 整数规划](https://ocw.mit.edu/courses/15-083j-integer-programming-and-combinatorial-optimization-fall-2009/pages/lecture-notes/) · [SciPy 混合整数规划](https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.milp.html) · [不可行诊断](https://docs.gurobi.com/projects/optimizer/en/current/features/infeasibility.html)
- **15–17**　[OR-Tools 车间排程](https://developers.google.com/optimization/scheduling/job_shop) · [带时间窗的车辆路径](https://developers.google.com/optimization/routing/vrptw)
- **18–20**　[MIT 动态规划第 1–5 讲](https://ocw.mit.edu/courses/6-231-dynamic-programming-and-stochastic-control-fall-2015/pages/lecture-notes/)

## 维护阅读版

[R1 复核结果](reader/verification-r1.md)记录了推理吞吐的观测窗口、异常时间表、独立实作基准和移动页面验收。单独复算项目 C 的 12 行基准与 36 次错标测试，运行 `python -m reader.check_serving`。用手排日志检查策略边界，运行 `python -m reader.check_policy`。

正文保存在 `chapters/` 与 `projects/`。阅读和运行例题无需构建。`reader/map_topics.json` 按节号、练习类型或项目步骤保存导图内容，每项先写标题，再按行列出 `[要点, TeX 公式, 直观理解, 应用例子]`。修改正文时请同步核对对应条目。维护者可在已安装 Pandoc 3.10.1 的环境中执行 `python reader/build.py`，用正文锚点和导图内容生成 `index.html` 与 `MINDMAP.md`。运行 `python reader/check.py` 检查链接、导图、题目数量、学时和可运行示例。

在 Chrome、Safari 或 Firefox 中打开[在线自测页](https://alan200107.github.io/operations-research-done-right_zh/reader/check.html)，点击「开始检查」即可核对章节跳转、公式排版、交互和学习记录恢复。自测使用独立的临时存档，结束时自动清除。

安装 Node.js、Playwright 和相应浏览器后，可在仓库根目录运行 `node reader/check_browser.cjs` 检查离线版。测试还会核对跨标签页保存、备份导入和下载内容。以下命令使用本机安装的 Google Chrome 和独立的临时配置复测在线版。

```sh
BROWSER_CHANNEL=chrome node reader/check_browser.cjs https://alan200107.github.io/operations-research-done-right_zh/
BROWSER_CHANNEL=chrome node reader/check_map.cjs https://alan200107.github.io/operations-research-done-right_zh/
```

将命令开头的 `BROWSER_CHANNEL=chrome` 换成 `BROWSER_ENGINE=firefox` 或 `BROWSER_ENGINE=webkit`，可分别使用 Playwright 的 Firefox 或 WebKit。
