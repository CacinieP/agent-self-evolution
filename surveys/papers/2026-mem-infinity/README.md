# Mem-∞: Test-time Evolving Memory Embedding Models

- **作者**: Guibin Zhang, Chuanrui Hu, Yafeng Deng, Shuicheng Yan
- **发表**: arXiv:2612.05129 (2026-12-03)
- **链接**: https://arxiv.org/abs/2612.05129

## 一句话总结
把长期记忆从"手工写的 scaffolds"搬到模型参数里:训练一族记忆嵌入模型,用可学习的参数更新器把经验累积成会重塑自身参数的联想状态。

## 核心方法
Mem-∞ (1B / 4B):记忆的形成、修订、保留、召回不再交给外部脚手架,而是由"演化中的情景状态"端到端完成——参数更新器持续把新经验累积进联想状态(associative state),该状态再通过条件化重塑记忆生成器的参数,形成"印象式生成记忆"(impressionistic generative memory)。

## 关键贡献
把记忆进化从 prompt/检索工程推进到**参数级记忆**;给出 1B/4B 两个规模的可扩展替代方案,减少对手工 harness 的依赖。

## 维度速查 (TAXONOMY)
```
What:   Context(Memory, 但以参数化形式实现)+ Model(参数)
When:   Inter-test-time(记忆写入/修订发生在任务间)· 推理时召回
How:    Imitation/自监督(经验→参数)· Online(持续写入)· On-policy
Where:  General(跨会话长期记忆)
Eval:   Retention、Adaptivity、Efficiency(去脚手架后的延迟/成本)
```

> 💡 **点评 / 启发**:方向很关键:**记忆正在从"检索外部文件"变成"改自己的权重"**,与 2610.25119(贝叶斯记忆估值)、2602.03224(TAME 可信记忆进化)构成"怎么存、值多少、可不可信"三件套。若你在做产品级记忆,这类工作决定了三年后的默认架构。
>
> ⚠️ **局限 / 可质疑**:参数化记忆的可解释性与可删除性差(GDPR 式"忘掉某个用户"很难保证);仍需训练资源,黑盒部署不适用;论文发表极新(2026-12),社区复现证据尚少。
>
> 📚 **来源**:arXiv 摘要 + 元数据(未精读全文),收录日期 2026-12-07。见 [`docs/SURVEY.md`](../../../docs/SURVEY.md) 与 [`docs/TAXONOMY.md`](../../../docs/TAXONOMY.md)。
