# Skill-V: Verifiable Self-Evolving Skill Library for Interactive Agents

- **作者**: Jie Ma, Zhipeng Qian, Yufei Ma, Zihan Liang et al.(共 9 人)
- **发表**: arXiv:2610.11781 (2026-10-08)
- **链接**: https://arxiv.org/abs/2610.11781

## 一句话总结
技能库不能只"越攒越多":Skill-V 要求新技能先过验证,并定期回头重测旧技能,发现边界写错就改、发现条件不满足就停用。

## 核心方法
可验证的自进化技能库:(1) 技能入库前做可适用性验证(在当前任务条件下是否真的成立);(2) 为新证据触发的旧技能复检机制,修订被证伪的操作边界(operational boundary);(3) 检索时按验证状态分层——已验证/待验证/已失效,失效技能不再直接注入上下文。

## 关键贡献
把"技能增长"与"技能可靠性"分开治理:增长靠积累,可靠性靠验证与修订;给出可验证技能库的最小治理结构,与 2610.24630(库级管理)互补。

## 维度速查 (TAXONOMY)
```
What:   Tool(Skill 生命周期管理)
When:   Inter-test-time
How:    Imitation(技能复用)+ 验证门控 · Online · On-policy
Where:  Interactive / Coding
Eval:   Adaptivity、Safety(失效技能拦截率)
```

> 💡 **点评 / 启发**:这是 2608.12851("实践使人不安全":技能里固化危险流程)的正面解法:技能必须**可被证伪**。工程落地只需三步:入库带验证证据、定期抽检复跑、失效即降级。
>
> ⚠️ **局限 / 可质疑**:"可验证"依赖执行环境与判定器;复检带来持续成本,长尾技能容易长期无人复检而腐化。
>
> 📚 **来源**:arXiv 摘要 + 元数据(未精读全文),收录日期 2026-12-07。见 [`docs/SURVEY.md`](../../../docs/SURVEY.md) 与 [`docs/TAXONOMY.md`](../../../docs/TAXONOMY.md)。
