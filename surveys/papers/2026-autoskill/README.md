# AutoSkill: Experience-Driven Lifelong Learning via Skill Self-Evolution

- **作者**: Yutao Yang, Junsong Li, Qianjun Pan, Bihao Zhan et al.(共 12 人)
- **发表**: arXiv:2603.01145 (2026-03-01)
- **链接**: https://arxiv.org/abs/2603.01145

## 一句话总结
把用户反复提的稳定偏好(少幻觉、按机构文风、别太术语)从对话里沉淀成可复用技能,让 Agent 跨会话真正记住"这个人要什么"。

## 核心方法
AutoSkill:从对话与交互轨迹中抽象技能 → 用支持(support)/适用条件标注技能 → 在后续会话中按需检索并注入 → 依据使用效果反向修订技能。强调"个性化能力"的累积而非通用能力,并处理技能与用户偏好的冲突消解。

## 关键贡献
把个性化从"记忆片段"提升为"可复用技能";给出经验驱动的终身学习框架,使 Agent 跨会话具备用户级能力积累。

## 维度速查 (TAXONOMY)
```
What:   Context(Memory)+ Tool(Skill)
When:   Inter-test-time
How:    Imitation(经验→技能)· Online · On-policy
Where:  General(个人助手 / 写作)
Eval:   Adaptivity、Retention(偏好保持)
```

> 💡 **点评 / 启发**:这是"记忆 vs 技能"边界的一个清晰案例:偏好是记忆(事实),"按偏好写"是技能(过程)。产品里两者混在一起做,常常记忆对了但行为没变——因为没把过程固化。
>
> ⚠️ **局限 / 可质疑**:偏好抽取可能过拟合单次对话;用户偏好漂移时技能是否同步更新描述不足;隐私(见 2611.26983)未展开。
>
> 📚 **来源**:arXiv 摘要 + 元数据(未精读全文),收录日期 2026-12-07。见 [`docs/SURVEY.md`](../../../docs/SURVEY.md) 与 [`docs/TAXONOMY.md`](../../../docs/TAXONOMY.md)。
