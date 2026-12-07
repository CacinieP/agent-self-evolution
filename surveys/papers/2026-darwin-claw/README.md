# Darwin-Claw: Environment-Adaptive Experience Consolidation for Recursively Self-Evolving Agents

- **作者**: Mingze Yin, Xiaohan Wang, Dian Li, Longfei Luo et al.(共 7 人)
- **发表**: arXiv:2610.23574 (2026-10-16)
- **链接**: https://arxiv.org/abs/2610.23574

## 一句话总结
不再把原始轨迹无脑灌进记忆/技能,而是按环境特征做"经验整合":先辨出可复用的行为模式,再可控地更新。

## 核心方法
Darwin-Claw:对历史交互做分环境聚类与模式抽取,把"环境条件 → 有效行为"作为整合单元写入经验/技能模块(而非逐条轨迹);更新过程带可控性约束(先影子验证再切换),并针对"基座模型越来越强 → 瓶颈从知识积累转向经验管理"这一趋势设计整合粒度。

## 关键贡献
指出 indiscriminate injection 会导致行为模式被淹没、更新不可控;给出"环境自适应经验整合"的可控更新路径,属于递归自进化在工程侧的收敛版。

## 维度速查 (TAXONOMY)
```
What:   Architecture(经验/技能模块)+ Context(Memory)
When:   Inter-test-time
How:    Population(模式整合/筛选)+ Imitation · Offline→Online
Where:  General
Eval:   Adaptivity、Efficiency(更新可控性)
```

> 💡 **点评 / 启发**:名字里的 Darwin 不是噱头:**它把"进化"从"生成更多"收缩成"整合更好"**。这与 2610.19386、2610.24630 的结论一致——2026 年的共识是"经验管理 > 经验积累"。
>
> ⚠️ **局限 / 可质疑**:环境聚类依赖环境可表征,跨环境迁移的阈值不明确;影子验证需要双跑成本。
>
> 📚 **来源**:arXiv 摘要 + 元数据(未精读全文),收录日期 2026-12-07。见 [`docs/SURVEY.md`](../../../docs/SURVEY.md) 与 [`docs/TAXONOMY.md`](../../../docs/TAXONOMY.md)。
