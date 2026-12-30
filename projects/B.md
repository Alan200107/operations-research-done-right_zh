# 案例 B　航空货运与多维容量决策

先修　第 19 章　·　1 小时

> 若明天的到单概率为 50%，从满容量单独减少一单位载重或体积，都会让明天的期望收入少 50 元。今天的货同时占用这两种资源，真的要收够 100 元才值得接吗？

这是一道多维容量决策综合题。航班剩余载重和体积各 2 单位。货物必须整票承运，不能超售。明天的到单概率与今天的选择无关，起飞时未用容量没有残值。

| 日期 | 到达概率 | 所需载重 | 所需体积 | 收入（元） |
|---|---:|---:|---:|---:|
| 今天 | 已到达 | 1 | 1 | 60 |
| 明天 | $p$ | 2 | 2 | 100 |

## 第一步　求接单门槛并核对损失　·　1 小时

### 先手算两次转移

用 $V(w,v)$ 表示明天到单前，剩余载重 $w$ 和体积 $v$ 能带来的最优期望收入。分别求拒单与接单后的未来价值，再比较两种估值。

- 整票扣减的损失为 $V(2,2)-V(1,1)$。
- 若两个系统都从满容量报价，损失之和为 $[V(2,2)-V(1,2)]+[V(2,2)-V(2,1)]$。

<details>
<summary>核对状态转移</summary>

只有两种资源都充足时，明天有单才可成交。九格容量表中只有 $V(2,2)=100p$ 这一格可能非零。今天拒单的期望收入为 $100p$，接单则为 $60+V(1,1)=60$。

整票只损失一次 $100p$，分别从满容量报价会得到 $200p$。若接口只能逐项扣减，第二步就用上一步的终点作起点。例如，先扣载重再扣体积，损失依次为 $V(2,2)-V(1,2)=100p$ 和 $V(1,2)-V(1,1)=0$。中间项相消，换个次序也得到同一总额。

</details>

### 再检查端点与误拒

求出两种方法严格做出相反决定的概率区间。用有理数避免平局误判，计实际收入时约定平局接单。比较今天报价 60 和 80 时的门槛。

```python
from fractions import Fraction

def decide(price, cost):
    if price == cost:
        return "无差异"
    return "接" if price > cost else "拒"

def audit(p, price):
    def value(w, v):
        return 100 * p if w >= 2 and v >= 2 else 0

    full, after = value(2, 2), value(1, 1)
    joint = full - after
    separate = (full - value(1, 2)) + (full - value(2, 1))
    actual = price + after if price >= separate else full
    loss = max(full, price + after) - actual
    print(price, float(p), joint, separate, decide(price, joint),
          decide(price, separate), loss)

for price in (60, 80):
    for i in (2, 3, 4, 5, 6, 8):
        audit(Fraction(i, 10), price)
```

<details>
<summary>核对接单规则</summary>

报价 60 时，严格分歧要求 $100p\lt60\lt200p$，即 $0.3\lt p\lt0.6$。相加规则误拒的期望损失为 $60-100p$。当 $p=0.3$，相加规则平局接单，没有损失。若改为平局拒单，损失 30 元。当 $p=0.6$，接与拒的真实期望收入相同。报价改为 80，严格分歧区间移至 $(0.4,0.8)$。

给业务同事的答复可以很短。在 $p=0.5$ 时，两种资源对应的是同一笔未来订单。今天应接 60 元，误拒只能保留价值 50 元的机会，期望少收 10 元。

</details>

---

← [A　工业排程、性能比较与独立验证](../projects/A.md)　·　[全书目录](../README.md)　·　[C　LLM 推理调度与排队系统仿真](../projects/C.md) →
