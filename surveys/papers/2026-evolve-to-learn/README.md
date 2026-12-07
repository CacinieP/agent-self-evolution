# Evolve to Learn: Gradient-aligned experience evolution for model self-improvement

- **作者**: Haoyuan Li, Gangyi Zhang, Dong Wang, Yang Liu et al.(共 10 人)
- **发表**: arXiv:2611.32390 (2026-11-24)
- **链接**: https://arxiv.org/abs/2611.32390

## 一句话总结
打掉"能提升测试时表现的经验就值得学"这一默认假设:很多经验对推理有用、对训练有害,必须按"与梯度的对齐度"筛过再内化。

## 核心方法
在 On-Policy Self-Distillation (OPSD) 框架下系统分析经验的可学习性,提出以梯度方向对齐度(gradient-aligned)为核心的筛选准则:比较"该经验在测试时带来的收益"与"把它作为蒸馏目标时的梯度信号"是否同向,据此把经验分为可内化、中性、有害三类,只对第一类做自蒸馏。

## 关键贡献
把"经验筛选"从启发式(看测试通过率、看自评分数)推进到**训练信号层面**的判据;给出"测试时提升 ≠ 参数化提升"的实证证据,解释了自进化常见的"越训越差"。

## 维度速查 (TAXONOMY)
```
What:   Model(参数级内化)+ Context(经验池)
When:   Inter-test-time(先测试时积累经验,再离线/半在线内化)
How:    Imitation(自蒸馏)+ RL 邻接 · Off-policy 经验、On-policy 蒸馏
Where:  General(推理任务)
Eval:   Adaptivity、Retention(内化后是否退化)
```

> 💡 **点评 / 启发**:这是 2026 年我认为最该被工程界吸收的一条:**自进化的失败常常不是"没学到",而是"学错了对象"**。和 2611.05313(MDSKILL 多视角蒸馏去噪)是同一问题的两种解法:一个在梯度侧筛,一个在数据侧去冗。
>
> ⚠️ **局限 / 可质疑**:依赖对梯度/蒸馏过程的访问,黑盒 API 模型用不上;筛选本身要额外前向成本,"对齐度"阈值是否跨任务可迁移仍待验证。
>
> 📚 **来源**:arXiv 摘要 + 元数据(未精读全文),收录日期 2026-12-07。见 [`docs/SURVEY.md`](../../../docs/SURVEY.md) 与 [`docs/TAXONOMY.md`](../../../docs/TAXONOMY.md)。
