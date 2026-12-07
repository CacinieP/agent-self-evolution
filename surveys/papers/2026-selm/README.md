# Selm: Self-Evolving Library Management for Multi-Skill Agent Optimization

- **作者**: Mengxi Hu, Yuxuan Hu, Jinbo Su, Ke Wang et al.(共 9 人)
- **发表**: arXiv:2610.24630 (2026-10-17)
- **链接**: https://arxiv.org/abs/2610.24630

## 一句话总结
技能进化的问题不在"能不能生成技能",而在"库没人管":Selm 把技能进化当图书馆管理——检索、更新、合并、淘汰一起做。

## 核心方法
SELM 把技能进化形式化为库级管理问题:统一决策技能检索(按任务条件)、更新(合并同类、拆分过粗)、归档淘汰(长期无效/重复);维护技能间关系以避免同一能力的多份冲突版本;在跨域任务序列上测试库的累积与复用能力。

## 关键贡献
指出碎片化的单技能进化会导致"库越大越难用";给出库级操作集合与评价方式,为技能库提供可运维的生命周期。

## 维度速查 (TAXONOMY)
```
What:   Tool(Skill)+ Architecture(库管理)
When:   Inter-test-time
How:    Population(技能合并/淘汰)+ Imitation(复用)· Offline
Where:  General(多域技能库)
Eval:   Adaptivity、Efficiency(库规模增长下的检索成本)、Generalization
```

> 💡 **点评 / 启发**:凡是"技能库"最后都会撞上同三个问题:重复、冲突、腐化。SELM 的价值在于把它们定义成显式的库操作而不是靠 prompt 兜。配合 2610.19386 的分层经验图看,技能库需要的是**结构 + 运维**,不是更大的向量表。
>
> ⚠️ **局限 / 可质疑**:合并/淘汰策略依赖相似度与使用统计,误删风险存在;论文未给出库规模上限的工程建议。
>
> 📚 **来源**:arXiv 摘要 + 元数据(未精读全文),收录日期 2026-12-07。见 [`docs/SURVEY.md`](../../../docs/SURVEY.md) 与 [`docs/TAXONOMY.md`](../../../docs/TAXONOMY.md)。
