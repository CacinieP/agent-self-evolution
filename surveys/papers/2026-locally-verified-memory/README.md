# From Reflection to Co-Evolution: Self-Evolving Agents with Locally Verified Memory

- **作者**: Xinxiang Yin, Xinglang Zhang, Haodong Chen, Zhiqing Cui et al.(共 10 人)
- **发表**: arXiv:2611.10382 (2026-11-07) · 31 pages, 9 figures, 6 tables
- **链接**: https://arxiv.org/abs/2611.10382

## 一句话总结
给记忆加一道"局部验证"闸门:抽出候选经验后,回到它来源的那一步决策,在有/无该经验的同一上下文中重放,看它是否真的改变并改善了决策,再决定留不留。

## 核心方法
三步:(1) 定位轨迹中"有后果"的关键步;(2) 从这些步抽取候选记忆;(3) 以同一上下文重放该步决策,对比有/无候选记忆时的概率分布与结果。实证发现多数候选几乎不改变决策(冗余),且成功与失败来源的候选都可能有害,因此用局部重放作为准入测试;并通过"反思 → 协同进化"把验证通过的记忆与策略一起迭代。

## 关键贡献
把"记忆准入"从"看起来合理"变成**可测的反事实检验**;揭示"成功经验也有害"这一反直觉现象,与 2611.32390 的梯度对齐结论互相印证。

## 维度速查 (TAXONOMY)
```
What:   Context(Memory, 准入验证)+ Model(协同迭代)
When:   Inter-test-time
How:    Reward-based(反事实重放)+ 复盘式 ICL · Online · On-policy
Where:  Coding / 数学推理
Eval:   Adaptivity、Retention(有害记忆清除率)
```

> 💡 **点评 / 启发**:这是我在 2026 年看到的最"可工程化"的记忆质量方案:**准入要能回答"没有它会不会不一样"**。代价是每步重放,成本高;但它给出了一个可裁剪的近似——只对"高后果步"重放。
>
> ⚠️ **局限 / 可质疑**:重放需要可控的决策概率(黑盒 API 只能多数投票近似);关键步定位本身可能漏检;31 页里实验域集中在 coding/math,泛化未验证。
>
> 📚 **来源**:arXiv 摘要 + 元数据(未精读全文),收录日期 2026-12-07。见 [`docs/SURVEY.md`](../../../docs/SURVEY.md) 与 [`docs/TAXONOMY.md`](../../../docs/TAXONOMY.md)。
