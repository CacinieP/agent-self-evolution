# Evolving Together, Failing Apart: The Skill-Policy Co-evolution Trap in Self-Improving Agents

- **作者**: Yujie Feng, Xiaobin Wang, Jinluan Yang, Xiaonan Shi et al.(共 8 人)
- **发表**: arXiv:2610.20845 (2026-10-14) · Under Review
- **链接**: https://arxiv.org/abs/2610.20845

## 一句话总结
技能与策略共同训练看似双赢,但部署后技能被改得比策略重训快,策略就在"漂移的技能库"上运行——现有评测完全测不到这个陷阱。

## 核心方法
先用理论与实证说明协同进化的脆弱性:策略在训练时的技能库(delivered bank)上表现好,但部署后技能增删改频率高于策略重训频率,技能—策略错配导致性能崩塌;再提出以"技能库漂移下的鲁棒性"为目标的评测协议与缓解训练(结构扰动、技能版本条件化)。

## 关键贡献
指出协同进化评测的系统性偏差(只测交付时快照);给出可复现的漂移评测协议,把"部署后维护"纳入设计目标。

## 维度速查 (TAXONOMY)
```
What:   Tool(Skill)+ Model(策略)协同
When:   Inter-test-time(训练与部署双阶段)
How:    诊断 + 鲁棒训练 · Offline→Online
Where:  General
Eval:   Retention(漂移鲁棒性)、Generalization
```

> 💡 **点评 / 启发**:这是本次收录里最"工程现实主义"的一篇:**你的技能库会持续变,而模型不会**。要么给策略做版本条件化,要么把技能库当不可变发布物 + 策略同步重训。
>
> ⚠️ **局限 / 可质疑**:缓解手段的代价(重训频率、版本条件化开销)未充分对比;理论假设偏强。
>
> 📚 **来源**:arXiv 摘要 + 元数据(未精读全文),收录日期 2026-12-07。见 [`docs/SURVEY.md`](../../../docs/SURVEY.md) 与 [`docs/TAXONOMY.md`](../../../docs/TAXONOMY.md)。
