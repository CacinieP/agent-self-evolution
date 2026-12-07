# IRTIQA: Evolving in English, Evaluated in Urdu -- Does Agent Self-Evolution Transfer from English to Urdu and Code-Switched Input?

- **作者**: Abdullah Hashmat, Danish Javed, Agha Ali Raza, Usman Naseem
- **发表**: arXiv:2611.34303 (2026-11-25) · Findings of EACL 2027
- **链接**: https://arxiv.org/abs/2611.34303

## 一句话总结
自进化几乎都在英文任务上学、在英文上评;换到乌尔都语和语码混用输入后,进化收益是否还在?答案是不能想当然。

## 核心方法
发布 IRTIQA 基准:对 DROP、SNIPS、AppWorld、SkillsBench 构造对齐的英文 / 乌尔都语翻译 / 乌尔都语语码混用三套变体(矩阵式语码切换流水线 + 人工校验);用同一批任务对比三个自进化框架(Tool-R0 自对弈 RL、AgentEvolver 经验引导 RL、Autogenesis 协议级进化)与未进化基线的差距。

## 关键贡献
首次系统测量自进化的**跨语言迁移**;给出"英文进化 → 低资源语言收益衰减"的量化证据,并把"语码混用"这一真实使用形态纳入评测。

## 维度速查 (TAXONOMY)
```
What:   评测 + Context/Tool(经验与技能的迁移性)
When:   Inter-test-time
How:    对 Imitation/RL 两类进化做跨语言评估
Where:  多语言(Urdu / code-switched)
Eval:   Generalization(跨语言)、Adaptivity
```

> 💡 **点评 / 启发**:这条对中文场景直接相关:**别默认英文进化的经验能平移到中文**。自建评测时至少加一个"中英混排"变体,否则线上真实流量会打脸——本仓库读者多为中文使用场景,这条尤其该抄。
>
> ⚠️ **局限 / 可质疑**:仅一门低资源语言;翻译质量对结论影响大(虽有校验);未覆盖权重级进化。
>
> 📚 **来源**:arXiv 摘要 + 元数据(未精读全文),收录日期 2026-12-07。见 [`docs/SURVEY.md`](../../../docs/SURVEY.md) 与 [`docs/TAXONOMY.md`](../../../docs/TAXONOMY.md)。
