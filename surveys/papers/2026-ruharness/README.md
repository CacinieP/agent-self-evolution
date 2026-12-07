# When the Critic Falls Behind: Co-Evolving Rubrics and Harnesses for Continual Agent Self-Improvement

- **作者**: Hao Chen, Yukun Yan, Ziyu Han, Ye He et al.(共 10 人)
- **发表**: arXiv:2610.36826 (2026-10-27)
- **链接**: https://arxiv.org/abs/2610.36826

## 一句话总结
自进化的"评委"会落后于选手:当 harness 一轮轮变强,静态评分标准就测不出新的弱点,于是让 rubric 与 harness 一起进化。

## 核心方法
RuHarness:每轮从执行经验中自动发现并重估"行为准则(rubric)"——哪些维度不再有区分度、哪些新的失败模式需要新准则;用更新后的 rubric 指导 harness(交互/记忆/工具/执行编排)改写,形成 rubric↔harness 协同进化,并抑制准则漂移(避免越评越松)。

## 关键贡献
把"监督信号也会过期"显式化:持续自进化必须有**持续被重新校准的评委**;给出准则发现与重估流程,提升对未见任务的泛化。

## 维度速查 (TAXONOMY)
```
What:   Architecture(harness)+ 自评准则(rubric 进化)
When:   Inter-test-time(多轮)
How:    Reward-based(rubric 打分)+ Population(候选 harness)· Offline→Online
Where:  General
Eval:   Adaptivity、Generalization
```

> 💡 **点评 / 启发**:这条直接呼应 2611.39847(进化循环三大假设的失效)与 2609.02786:**评委与被评对象必须同速进化**,否则循环会"早期涨、随后平台化"。工程上等价于:评测集与评分卡要定期重写,而不是冻结。
>
> ⚠️ **局限 / 可质疑**:rubric 自动重写有"自我放宽"风险(评测通胀),论文给的抑制手段有限;多轮成本高。
>
> 📚 **来源**:arXiv 摘要 + 元数据(未精读全文),收录日期 2026-12-07。见 [`docs/SURVEY.md`](../../../docs/SURVEY.md) 与 [`docs/TAXONOMY.md`](../../../docs/TAXONOMY.md)。
