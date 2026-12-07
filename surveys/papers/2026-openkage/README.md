# OpenKAGE: Open-Ended Lifelong Learning in the Open World via Knowledge-Sharing Agent-Group Evolution

- **作者**: Wenhao Yuan, Longhui Yuan, Zexi Jia, Ningzhe Shi et al.(共 9 人)
- **发表**: arXiv:2611.24302 (2026-11-18)
- **链接**: https://arxiv.org/abs/2611.24302

## 一句话总结
把终身学习从"单个 Agent 自己攒经验"扩展成"Agent 群体共享知识"的开放式进化:群体在开放世界里探索,知识在组内流动。

## 核心方法
OpenKAGE:多 Agent 自主探索开放环境,各自积累能力与知识,并通过 agent-group 机制在组间共享/复用知识(而非仅个体自我改进);组级选择与知识传播共同驱动能力涌现,任务边界由群体探索而非预设课程定义。

## 关键贡献
把自进化的单位从个体上移到"组":解决了单 Agent 在开放世界里样本效率低、易局部收敛的问题;给出知识共享的组织形态与失效控制。

## 维度速查 (TAXONOMY)
```
What:   Architecture(多 Agent 组织)+ Context(共享知识)
When:   Inter-test-time(开放式持续)
How:    Population(组级选择)+ Imitation(知识共享)· Online
Where:  Open-world(通用)
Eval:   Adaptivity、Generalization、Efficiency(组级样本效率)
```

> 💡 **点评 / 启发**:对照 2610.33539(多 Agent 记忆与协作协同进化)看:多 Agent 自进化的真问题是**共享什么、按什么规则传播**——传播错误知识的代价比单 Agent 大一个量级。
>
> ⚠️ **局限 / 可质疑**:开放式几乎没有收敛保证;知识污染的扩散风险高(与 2611.10542 的技能后门叠加更危险);评测难以复现。
>
> 📚 **来源**:arXiv 摘要 + 元数据(未精读全文),收录日期 2026-12-07。见 [`docs/SURVEY.md`](../../../docs/SURVEY.md) 与 [`docs/TAXONOMY.md`](../../../docs/TAXONOMY.md)。
