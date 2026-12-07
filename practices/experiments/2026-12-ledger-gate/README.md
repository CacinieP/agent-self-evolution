# 实验:准入闸门值不值?(2026-12)

> 目的:用**可控合成**回答仓库里反复出现的那个问题——"把经验加进记忆/技能,为什么常常不变强?"
> 对应论文:[Locally Verified Memory](../../../surveys/papers/2026-locally-verified-memory)、
> [Evolve to Learn](../../../surveys/papers/2026-evolve-to-learn)、
> [Memory as Belief](../../../surveys/papers/2026-memory-as-belief)、
> [Memory Evolution Failure Modes](../../../surveys/papers/2026-memory-evolution-failure-modes)。

## 1. 为什么做这个实验

2026 年的几条证据指向同一个结论:**自进化的瓶颈不在"能不能产生经验",而在"准入"**:

- [Locally Verified Memory](../../../surveys/papers/2026-locally-verified-memory) 报告:多数候选经验几乎不改变决策,且**成功来源的候选也可能有害**;
- [Evolve to Learn](../../../surveys/papers/2026-evolve-to-learn):能提升测试时表现的经验,未必是好训练信号;
- [Failure Modes](../../../surveys/papers/2026-memory-evolution-failure-modes):进化循环的三个假设(能定位/能修复/能保留)都会失效。

这些结论很难在真实 Agent 上低成本复现,但**准入判据的收益曲线**可以用合成数据干净地测出来。

## 2. 方法

所有权重、模型、任务都是**合成的**,不含任何外部 API 调用:

| 元素 | 设定 |
|---|---|
| 候选经验 | 200 个/轮;每个带一个隐藏的**真实效应** true_delta |
| 良性候选(40%) | true_delta ~ N(+0.08, 0.06) |
| 有害候选(60%) | true_delta ~ N(−0.02, 0.08) |
| 探针 | 同任务集上测 baseline 与 patched;单样本噪声 σ=0.10,n=16 取均值 |
| 观测值 | observed = true_delta + N(0, σ·√(2/n)) |
| 策略 A `accept_all` | 全部接收(等价于"经验多了自然变强") |
| 策略 B `positive_only` | 只要求观测值 > 0(常见启发式) |
| 策略 C `gated` | 观测值 ≥ 0.05 且样本量 ≥ 8(与 [`experience_ledger.py`](../../snippets/experience_ledger.py) 默认一致) |
| 指标 | precision(接收集合里良性占比)、gain(接收集合真实效应均值)、n_accept(接收数) |
| 统计 | 20 个随机种子取均值(SIGMA / P_GOOD / n 固定) |

复现:

```bash
python run_experiment.py                 # 20 种子,200 候选
python run_experiment.py --seeds 50 --candidates 400
```

## 3. 结果(本机实测,`RESULT.txt` 为原始输出)

```
strategy        precision      gain  n_accept
accept_all          0.402    0.0204     200.0
positive_only       0.596    0.0763     117.3
gated               0.671    0.0984      79.6
```

- **全部接收**时,上线后的平均真实增益只有 **+0.020**——因为 60% 的候选在拖后腿,精度压低到 0.40(基本等于随机)。
- **只要观测为正**就接收,精度升到 0.60、增益 +0.076,但仍有大量噪声被放行(观测 > 0 很容易被 σ 蒙出来)。
- **加阈值 + 最小样本**后,精度 0.67、增益 **+0.098**,接近"只收良性"的上限;代价是接收数量降到 ~80/200(召回换精度)。

## 4. 结论与边界

**结论**:在"多数经验无用、部分有害"的环境里,**准入判据本身就是主要收益来源**——比换更强的模型或更大的记忆库更直接。这解释了为什么 2026 年的论文集体从"怎么存/怎么改"转向"怎么验"。

**这条实验**能支持与不能支持的:

- ✅ 能支持:配对探针 + 最小样本量的准入,在合成设定下同时提升精度与真实增益;"全部接收"是明确的负收益策略。
- ❌ 不能支持:任何关于真实任务涨点的声称。真实探针存在**分布偏移**(探针任务 ≠ 线上任务)、**噪声异方差**、**时变效应**,σ 与阈值都要重估。
- ⚠️ 明显简化:假定每个候选的经验效应可加且相互独立;真实系统里经验之间会互相干扰(见 [Skill-Policy Co-evolution Trap](../../../surveys/papers/2026-skill-policy-coevolution-trap))。

**若要在真实 Agent 上复用**:把探针换成本仓库建议的"反事实重放"(同一决策步,有/无该经验),阈值按任务方差标定,并保留账本以便回滚。

## 5. 环境

- Python 3.9+ 标准库,无第三方依赖,无随机性来源以外的外部输入
- 随机种子 0..19(见脚本),单次运行 < 1 秒
- 未使用任何模型权重或 API,故**不产生费用,也不涉及数据外传**
