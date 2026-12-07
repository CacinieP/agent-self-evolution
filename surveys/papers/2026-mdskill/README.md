# MDSKILL: Learning to Internalize Skill Memory through Multi-View Distillation for Efficient Dynamic Agent Self-Evolution

- **作者**: Dian Jin, Jinluan Yang, Kairong Han, Baohong Li et al.(共 12 人)
- **发表**: arXiv:2611.05313 (2026-11-03)
- **链接**: https://arxiv.org/abs/2611.05313

## 一句话总结
技能记忆是文本,常带噪音与冗余;MDSKILL 用多视角蒸馏把它拆成可内化的细粒度监督,在有限训练预算下加速策略学习。

## 核心方法
先对技能引导的轨迹做多视角拆解(技能文本、执行步骤、结果反馈),去除功能上纠缠/冗余/冲突的知识;再以 On-Policy Self-Distillation 提供稠密监督,把清洗后的技能知识内化进策略,并与 RL 目标互补(RL 给结果奖励,OPSD 给过程监督)。

## 关键贡献
解决"技能记忆直接拿来自蒸馏会被噪音拖垮"的工程痛点;给出知识内化前的清洗流程,提升有限预算下的学习效率。

## 维度速查 (TAXONOMY)
```
What:   Model(参数内化)+ Context(技能记忆)
When:   Inter-test-time
How:    Imitation(OPSD)+ RL · On-policy
Where:  General / 推理与决策任务
Eval:   Efficiency(达到同等性能的训练预算)、Adaptivity
```

> 💡 **点评 / 启发**:与 2611.32390 是同一问题的两侧:**先筛掉坏经验(梯度对齐),或先洗掉坏知识(多视角去冗)**。落到工程:技能文本进训练前一定要做冲突检测,否则负迁移会被蒸馏放大。
>
> ⚠️ **局限 / 可质疑**:多视角拆解本身依赖 LLM 判断,可能丢信息;仅适用有训练权限的场景。
>
> 📚 **来源**:arXiv 摘要 + 元数据(未精读全文),收录日期 2026-12-07。见 [`docs/SURVEY.md`](../../../docs/SURVEY.md) 与 [`docs/TAXONOMY.md`](../../../docs/TAXONOMY.md)。
