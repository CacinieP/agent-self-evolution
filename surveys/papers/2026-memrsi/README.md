# MemRSI: Learning Self-Improving Memory Agents via Recursive Policy-Harness Evolution

- **作者**: Litong Liu, Tianxin Wei, Yuanchen Bei, Sikai Cheng et al.(共 21 人)
- **发表**: arXiv:2611.36706 (2026-11-26)
- **链接**: https://arxiv.org/abs/2611.36706

## 一句话总结
指出记忆策略与"训练/交互用的 harness"必须一起进化:策略变强后剩余失败模式会变,固定的 harness 会把优化目标锁死在旧问题上。

## 核心方法
MemRSI 做递归的"策略—harness"协同进化:每一轮用当前 harness 训练记忆策略(RL),再从新策略的失败模式中诊断出 harness 的失配点(反馈组织方式、奖励口径、上下文组装),据此改写 harness,进入下一轮;形成嵌套的自我改进循环。

## 关键贡献
把 harness(而非模型)确认为持续进化的第一等对象;给出"策略提升 → 失败模式漂移 → harness 重写"的可操作闭环,解释了单点调优后收益停滞的原因。

## 维度速查 (TAXONOMY)
```
What:   Architecture(harness)+ Model(记忆策略 RL)
When:   Inter-test-time(多轮递归)
How:    RL + Population(harness 候选重写)· Offline→Online
Where:  General(个性化长期记忆)
Eval:   Adaptivity、Efficiency
```

> 💡 **点评 / 启发**:与 2610.36826(RuHarness:rubric 与 harness 协同)、2609.02786(SafeEvolve:harness-policy 协同)指向同一结论:**2026 年的自进化主战场从"改模型"移到了"改 harness"**。做平台的话,harness 版本化 + 可回滚比微调更值钱。
>
> ⚠️ **局限 / 可质疑**:递归嵌套带来明显的训练与评审成本;harness 自动改写缺乏形式化保证,可能引入难以定位的行为回退。
>
> 📚 **来源**:arXiv 摘要 + 元数据(未精读全文),收录日期 2026-12-07。见 [`docs/SURVEY.md`](../../../docs/SURVEY.md) 与 [`docs/TAXONOMY.md`](../../../docs/TAXONOMY.md)。
