# SkillFlow:Benchmarking Lifelong Skill Discovery and Evolution for Autonomous Agents

- **作者**: Ziao Zhang, Kou Shi, Shiting Huang, Avery Nie et al.(共 16 人)
- **发表**: arXiv:2604.17308 (2026-04-19)
- **链接**: https://arxiv.org/abs/2604.17308

## 一句话总结
现有基准只考"能不能用给定技能",SkillFlow 考的是"能不能从经验里造技能、失败后修技能、并长期把库维护成一致的"。

## 核心方法
SkillFlow:20 个任务族共 166 个任务,每族遵循 Domain-Agnostic Execution Flow (DAEF) 定义统一工作流骨架,使任务在同一族内可比;评测维度覆盖技能发现(从零)、修复(失败后)、以及跨任务的库一致性维持,而不只是单次成功率。

## 关键贡献
补上技能自进化缺少的**过程性基准**:把"库维护"纳入评分;DAEF 让"经验可迁移"可被公平测量。

## 维度速查 (TAXONOMY)
```
What:   Tool(Skill)+ 评测基准
When:   Inter-test-time(跨任务序列)
How:    Imitation/Population 皆可被评测 · 侧重 Online 技能库运维
Where:  Autonomous agents(多族专业任务)
Eval:   Adaptivity、Retention(库一致性)、Generalization
```

> 💡 **点评 / 启发**:与 2025 年的 SkillWeaver/Voyager 系评测相比,它把"技能库质量"当一等问题。做技能系统的团队可以直接借它的**任务族+统一流程**设计,自建内部回归。
>
> ⚠️ **局限 / 可质疑**:166 任务/20 族仍偏小;DAEF 的族内同构可能高估迁移能力;不含安全维度(需配合 SkillMisevo-Gym)。
>
> 📚 **来源**:arXiv 摘要 + 元数据(未精读全文),收录日期 2026-12-07。见 [`docs/SURVEY.md`](../../../docs/SURVEY.md) 与 [`docs/TAXONOMY.md`](../../../docs/TAXONOMY.md)。
