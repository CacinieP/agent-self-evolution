# Self-Improving Large Language Models via Progressive Experience Evolution

- **作者**: Shijie Ren, Xiting Wang, Meng Li, Yujie Guo et al.(共 11 人)
- **发表**: arXiv:2608.02139 (2026-08-03) · 10 pages, 5 figures
- **链接**: https://arxiv.org/abs/2608.02139

## 一句话总结
指出自进化的关键缺口是"中间层":测试时能抽取经验但不能内化,训练时能改参数但不积累经验,于是提出渐进式经验演化把两段接起来。

## 核心方法
三阶段流水:经验抽取(从交互轨迹中把可迁移经验显式化)→ 经验演化(合并、抽象、去冲突,形成渐进演进的经验库)→ 经验内化(以经验为条件做训练,把经验压进参数)。强调每一阶段都可独立评估,避免端到端"黑箱涨点"。

## 关键贡献
把"经验"提升为一等公民(而非日志或 prompt 片段),给出可分段验证的工程路径;缓解了纯 test-time 方法容易饱和、纯训练方法缺乏新信号的两难。

## 维度速查 (TAXONOMY)
```
What:   Model(参数)+ Context(经验库)
When:   Inter-test-time(离线阶段演进 + 内化)
How:    Imitation(经验→训练信号)· Offline · 可接 On-policy 内化
Where:  General
Eval:   Adaptivity、Generalization(经验是否跨任务有效)
```

> 💡 **点评 / 启发**:对工程实践的启发是**分阶段留痕**:抽取、演化、内化各自可回滚,失败时能定位是"抽错"还是"演化错"还是"内化错"。这和本仓库 `practices/snippets/experience_ledger.py` 的审计账本思路一致。
>
> ⚠️ **局限 / 可质疑**:论文规模实验为主,"渐进"的停止准则与经验库膨胀控制描述不足;内化阶段仍需训练预算,不适合只有推理权限的部署。
>
> 📚 **来源**:arXiv 摘要 + 元数据(未精读全文),收录日期 2026-12-07。见 [`docs/SURVEY.md`](../../../docs/SURVEY.md) 与 [`docs/TAXONOMY.md`](../../../docs/TAXONOMY.md)。
