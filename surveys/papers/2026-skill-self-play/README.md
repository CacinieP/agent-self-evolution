# Skill Self-Play: Pushing the Frontier of LLM Capability with Co-Evolving Skills

- **作者**: Siyuan Huang, Pengyu Cheng, Haotian Liu, Tao Chen et al.(共 13 人)
- **发表**: arXiv:2607.22529 (2026-07-24)
- **链接**: https://arxiv.org/abs/2607.22529

## 一句话总结
用"技能"解决自进化的老两难:环境内自对弈反馈可靠但领域窄,开放自生成任务多样但无法验证——技能既能深验证又能组合扩展。

## 核心方法
Skill Self-Play:把技能作为自对弈的"任务发生器 + 验证器"。每个技能绑定一个可验证的执行场景;技能之间互相组合生成新任务,任务难度随技能库共同成长(policy 与 skill 共同进化),失败任务反过来触发新技能生成或旧技能修正。

## 关键贡献
提出让"任务多样性"与"验证可靠性"同时成立的机制;给出技能库与策略共同进化的训练协议,缓解开放自生成的奖励污染问题。

## 维度速查 (TAXONOMY)
```
What:   Model(策略)+ Tool(技能)+ Architecture(自对弈课程)
When:   Inter-test-time(自对弈训练)兼 Intra(技能组合)
How:    Population/Self-Play + 可验证奖励 · Online · On-policy
Where:  General / Coding(可执行验证场景)
Eval:   Adaptivity、Generalization(未见任务)
```

> 💡 **点评 / 启发**:这是 Absolute Zero(自出题)在**技能层**的续作:出题器不再是原始 LLM,而是"技能组合",天然带可执行验证。对照 2603.02766(EvoSkill,技能发现)一起看,能看清"技能既是能力也是课程"的双重身份。
>
> ⚠️ **局限 / 可质疑**:技能组合爆炸需要剪枝策略;奖励仍依赖技能内嵌的验证器,若技能本身写错(见 2608.12851 skill misevolution),错误会被自对弈放大。
>
> 📚 **来源**:arXiv 摘要 + 元数据(未精读全文),收录日期 2026-12-07。见 [`docs/SURVEY.md`](../../../docs/SURVEY.md) 与 [`docs/TAXONOMY.md`](../../../docs/TAXONOMY.md)。
