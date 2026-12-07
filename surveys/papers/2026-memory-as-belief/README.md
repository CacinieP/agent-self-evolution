# Memory as Belief: Bayesian Evolution of Memory for Self-Evolving LLM Agents

- **作者**: Yiming Xu, Qian Yang, Zihan Chen, Yuefei Wu et al.(共 7 人)
- **发表**: arXiv:2610.25119 (2026-10-18)
- **链接**: https://arxiv.org/abs/2610.25119

## 一句话总结
别再按"历史检索成功率"给记忆打分:借鉴贝叶斯大脑假说,把每条记忆当作关于"它在当前上下文是否有效"的信念,用证据量决定信任度。

## 核心方法
把记忆的价值评估建模为后验:记忆条目携带"在当前任务上下文下有用"的概率信念,检索成功/失败作为证据做贝叶斯更新;证据越少后验越接近先验(保守使用),证据越多才快速提升/下降信任。检索时按后验而非频次排序,并在跨任务上下文迁移时重新评估。

## 关键贡献
指出历史成功率忽略了**上下文依赖**与**证据量差异**;给出可落地的记忆估值公式,提升跨任务迁移时的记忆复用准确率。

## 维度速查 (TAXONOMY)
```
What:   Context(Memory, 记忆估值)
When:   Inter-test-time(信念随交互更新)· 推理时按后验检索
How:    Reward-based(证据累积而非梯度)· Online · On-policy
Where:  General(对话式长期记忆)
Eval:   Retention、Generalization(跨上下文迁移)
```

> 💡 **点评 / 启发**:这是"记忆系统为什么会负迁移"的一个干净答案:不是检索算法差,而是**信任度估计没有考虑证据量**。工程上很容易抄——给你的记忆条目加一个带 Beta/正态先验的 reliability 字段,先验偏保守即可(本仓库 snippet 里的 ledger 就是这么做的)。
>
> ⚠️ **局限 / 可质疑**:假设"记忆价值在上下文内近似稳定",对一次性、强时效记忆可能过于保守;需要显式失败信号才能更新,静默无效的记忆不会被降权。
>
> 📚 **来源**:arXiv 摘要 + 元数据(未精读全文),收录日期 2026-12-07。见 [`docs/SURVEY.md`](../../../docs/SURVEY.md) 与 [`docs/TAXONOMY.md`](../../../docs/TAXONOMY.md)。
