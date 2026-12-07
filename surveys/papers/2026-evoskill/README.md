# EvoSkill: Automated Skill Discovery for Multi-Agent Systems

- **作者**: Salaheddin Alzubi, Noah Provenzano, Jaydon Bingham, Weiyuan Chen et al.(共 5 人)
- **发表**: arXiv:2603.02766 (2026-03-03)
- **链接**: https://arxiv.org/abs/2603.02766

## 一句话总结
不再手工写 Agent 技能,也不去优化跟模型强耦合的 prompt/代码,而是在"技能层"做迭代式自动发现与精炼。

## 核心方法
EvoSkill:以任务失败为信号,迭代生成候选技能(可复用工作流/代码),在多 Agent 系统中执行验证,保留有效者、精炼边界不清者,逐步形成领域技能库;优化目标是技能(模型无关的可复用单元),而非低层 prompt 或单一模型权重。

## 关键贡献
把技能确立为自进化的独立优化对象(跨模型可迁移);给出自动化"技能发现—验证—精炼"闭环;后续演化出 EvoSkill v2(状态化 evolver)与 EvoSkill-S1(遗传算子)等分支。

## 维度速查 (TAXONOMY)
```
What:   Tool(Skill, 发现与精炼)+ Architecture(多 Agent)
When:   Inter-test-time
How:    Population(候选技能迭代)+ Imitation(技能复用)· Offline · Off-policy(跨模型)
Where:  Coding(专业任务)
Eval:   Adaptivity、Generalization(跨模型/跨任务复用)
```

> 💡 **点评 / 启发**:这条线(→ 2610.25931 v2、2611.22610 S1)是 2026 年最活跃的技能方向。判断很简单:**如果你的技能是人手写的,它不会变强;如果技能能被验证,它就能被进化。**
>
> ⚠️ **局限 / 可质疑**:技能验证依赖可执行环境,纯知识型任务难验证;技能粒度与组合边界仍需人工设定;同族工作迭代极快(半年内三版),引用需注明版本。
>
> 📚 **来源**:arXiv 摘要 + 元数据(未精读全文),收录日期 2026-12-07。见 [`docs/SURVEY.md`](../../../docs/SURVEY.md) 与 [`docs/TAXONOMY.md`](../../../docs/TAXONOMY.md)。
