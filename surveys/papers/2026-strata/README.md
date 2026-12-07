# STRATA: Self-Maintaining Structured Experience Graphs for Self-Evolving Language Agents

- **作者**: Guanhua Zhu, Hanwen Li, Zhi Wei, Mengnan Du et al.(共 5 人)
- **发表**: arXiv:2610.19386 (2026-10-14) · 19 pages
- **链接**: https://arxiv.org/abs/2610.19386

## 一句话总结
把经验库从"一个 embedding 池"改成有类型、有层级的结构:轨迹/工作流/推理条目分层抽象,并支持遗忘、去重,专治负迁移。

## 核心方法
STRATA 构建自维护的结构化经验图:按抽象层级(原始轨迹 → 蒸馏工作流 → 推理条目)分层存储并标注类型;检索时按层级决策——高层给策略、底层给步骤;内置去重与遗忘机制(相似但方向相反的经验不会被逐字复制),并对"检索到的经验被逐字照抄导致反向错误"做专门抑制。

## 关键贡献
把"单一平铺池 + 余弦相似度"的三个已知病灶(无层级、不遗忘、负迁移)逐条解决;提出可自动维护(而非手工策展)的经验图更新流程。

## 维度速查 (TAXONOMY)
```
What:   Context(Memory)+ Architecture(经验图结构)
When:   Inter-test-time(试后写回)· Intra(行动前检索)
How:    Imitation(复用经验)· Online · On-policy
Where:  General
Eval:   Adaptivity、Retention、Generalization(负迁移率)
```

> 💡 **点评 / 启发**:和 2608.18104 的动态图综述是"理论—实现"配对:经验不是等权条目,抽象层级决定它是被当"策略"还是"步骤"用。做记忆系统的工程师最该抄的是它的**去重与遗忘**——大多数自建记忆库只增不减,三个月后必然变差。
>
> ⚠️ **局限 / 可质疑**:层级划分依赖 LLM 判别,本身可能出错并污染图;分层带来的额外判定开销未充分报告。
>
> 📚 **来源**:arXiv 摘要 + 元数据(未精读全文),收录日期 2026-12-07。见 [`docs/SURVEY.md`](../../../docs/SURVEY.md) 与 [`docs/TAXONOMY.md`](../../../docs/TAXONOMY.md)。
