# Where Self-Evolving Memory Systems Lose Their Gains: Failure Modes of the Evolution Loop

- **作者**: Bowen Fang, Xiaobin Wang, Tianshu Xiao, Kangning Zhang et al.(共 9 人)
- **发表**: arXiv:2611.39847 (2026-11-29) · 52 pages. Minor revision
- **链接**: https://arxiv.org/abs/2611.39847

## 一句话总结
拆掉自进化记忆循环的三个隐含假设:评测能定位失败、编辑能修好失败、修好能被保留——并证明三者都会失效。

## 核心方法
用与 Agent 无关的 question-level 证据(独立标注)作为裁判,在三个对话记忆基准上检验多种自进化记忆方法,定位失败模式:(1) 评测反馈不稳定——同一系统被重复评测得到不一致判定;(2) 编辑不修复——改动与目标能力无因果关联;(3) 接受的修复不持久——后续轮次被覆盖或遗忘。

## 关键贡献
给出"为什么自进化记忆系统早期涨、随后平台化"的机制性解释;提出以独立证据校验循环每一步的诊断方法,而非只看端到端曲线。

## 维度速查 (TAXONOMY)
```
What:   Context(Memory)+ 评测方法论
When:   Inter-test-time
How:    诊断性研究(对 Reward-based 循环做失效分析)
Where:  General(对话记忆)
Eval:   Retention、Adaptivity(并质疑现有指标的有效性)
```

> 💡 **点评 / 启发**:**这是我建议所有做自进化记忆的人先读的一篇**——它告诉你涨点可能是假的。工程落地:每轮改动都要有"与系统无关"的独立验证集,否则你在给自己的错误打分。
>
> ⚠️ **局限 / 可质疑**:诊断为主,不给完整解法;52 页篇幅与三个基准的结论外推需谨慎。
>
> 📚 **来源**:arXiv 摘要 + 元数据(未精读全文),收录日期 2026-12-07。见 [`docs/SURVEY.md`](../../../docs/SURVEY.md) 与 [`docs/TAXONOMY.md`](../../../docs/TAXONOMY.md)。
