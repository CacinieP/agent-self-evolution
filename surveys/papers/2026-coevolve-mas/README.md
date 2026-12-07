# CoEvolve: Counterfactual-Guided Co-Evolution of Memory and Collaboration in Multi-Agent Systems

- **作者**: Xufei Shi, Derong Xu, Wei Chen, Yanyu Yao et al.(共 6 人)
- **发表**: arXiv:2610.33539 (2026-10-24)
- **链接**: https://arxiv.org/abs/2610.33539

## 一句话总结
多 Agent 系统里记忆与协作流程是互相依赖的,分开进化会错位:进化出的工作流要的经验记忆没给,记忆给的指导工作流用不上。

## 核心方法
CoEvolve 用反事实引导做联合进化:对一次失败协作,分别反事实地修改"记忆内容"与"协作流程",比较二者对结果的边际贡献,据此决定本轮该改哪一侧;并施加对齐约束,使新工作流所需经验与记忆能提供的经验同向。

## 关键贡献
首次系统处理"记忆—协作"两个演化组件的**对齐问题**;给出反事实归因式的更新分配,避免两边互相抵消。

## 维度速查 (TAXONOMY)
```
What:   Architecture(多 Agent 协作)+ Context(Memory)
When:   Inter-test-time
How:    Reward-based(反事实归因)+ Population · Offline
Where:  General(多 Agent 任务)
Eval:   Adaptivity、Efficiency(迭代轮数)
```

> 💡 **点评 / 启发**:这是"协同进化"从口号变成可操作归因的一步。工程含义:**别同时改两个组件**,先反事实判断瓶颈在哪一侧——否则永远不知道是哪次改动带来的涨跌。
>
> ⚠️ **局限 / 可质疑**:反事实需要可重复执行环境;组件超过两个时组合爆炸;论文规模有限。
>
> 📚 **来源**:arXiv 摘要 + 元数据(未精读全文),收录日期 2026-12-07。见 [`docs/SURVEY.md`](../../../docs/SURVEY.md) 与 [`docs/TAXONOMY.md`](../../../docs/TAXONOMY.md)。
