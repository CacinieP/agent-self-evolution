# Self-Evolving Agents as Dynamic Graph Transformation: A Survey and New Perspective

- **作者**: Yuanyuan Xu, Wenjie Zhang, Yin Chen, Xuemin Lin et al.(共 5 人)
- **发表**: arXiv:2608.18104 (2026-06-10)
- **链接**: https://arxiv.org/abs/2608.18104
- **代码 / 项目**: https://github.com/LuckyGirl-XU/Awesome-Agent-Dynamic-Graphs

## 一句话总结
换一个切口看自进化:把 Agent 的记忆、工具、技能、工作流、协作关系统一看成"随时间演化的图",进化=节点/边/子图的增删改与跨组件协同。

## 核心方法
将 Agent 状态形式化为动态图:节点(记忆条目、技能、工具、子任务)带属性,边表示依赖/因果/调用/协作关系;把已有方法归类为四类演化操作——节点与特征演化、边与拓扑演化、子图按任务激活、跨组件协同演化。并讨论该视角下的表示、更新时机与稳定性问题。

## 关键贡献
补上"组件视角"看不到的空白:同一能力在记忆里和在技能库里会形成不同的拓扑,进而影响检索与迁移;为"组合式失效"(见 2609.33123)提供结构化解释。

## 维度速查 (TAXONOMY)
```
What:   Architecture(系统级)+ Context(Memory)+ Tool(Skill),以图结构为统一表示
When:   Inter-test-time(跨会话累积)为主,兼及 Intra-test-time 的子图激活
How:    结构演化 + 检索/激活策略(偏 Imitation/检索复用,不含权重更新)
Where:  General(含多 Agent 协作)
Eval:   提出图级指标设想:节点有效率、边一致性、子图命中率,而非单点任务分
```

> 💡 **点评 / 启发**:与 2508.07407 互补性极强:后者回答"改哪个组件",前者回答"改完之后结构长什么样、会不会互相打架"。若你要给自己的 Agent 加记忆/技能层,**先画图再写代码**——很多"加了记忆反而变差"的问题(负迁移、冲突召回)在这个视角下是拓扑问题,不是 prompt 问题。
>
> ⚠️ **局限 / 可质疑**:综述+新视角,缺少统一实验;图表示在工程上代价不低(需要维护关系抽取),对中小规模 Agent 可能过度设计。
>
> 📚 **来源**:arXiv 摘要 + 元数据(未精读全文),收录日期 2026-12-07。见 [`docs/SURVEY.md`](../../../docs/SURVEY.md) 与 [`docs/TAXONOMY.md`](../../../docs/TAXONOMY.md)。
