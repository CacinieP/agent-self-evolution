# Privacy Protection in Self-Evolving Personal Agents: Persistent Memory and Cross-Carrier Transfer

- **作者**: Zibin Lin, Taotao Wang, Shengli Zhang
- **发表**: arXiv:2611.26983 (2026-11-20)
- **链接**: https://arxiv.org/abs/2611.26983

## 一句话总结
个人 Agent 会把隐私经验带进后续决策,这篇主题综述用"变更—观察者—验证"三要素统一梳理记忆的准入、维护、释放与撤回。

## 核心方法
按"被保护的变更"(写入/更新/删除)、"观察者"(用户、第三方、模型自身)、"验证设定"(如何证明已生效)三个维度比较记忆工作流;用三个案例(预约、反馈驱动学习、撤回)贯穿一条隐私事实,说明 prompt 修订与记忆读取何时复合、技能如何继承隐私约束的下界,以及"读者不再使用某记忆"并不等于"已清除学习到的状态"。

## 关键贡献
把"删除权"这类合规要求映射到自进化系统的具体机制;指出可清理性与学习耦合之间的结构性张力。

## 维度速查 (TAXONOMY)
```
What:   Context(Memory)+ 安全/隐私
When:   Inter-test-time
How:    综述 + 诊断实验(以治理为主)
Where:  Personal agents
Eval:   Safety/Legality(可验证的删除与撤回)
```

> 💡 **点评 / 启发**:对做 C 端 Agent 的人最关键的一句:**"模型没再用" ≠ "已忘记"**。若记忆被内化进参数(2612.05129 路线),撤回成本会陡然上升——这决定了你的架构选型要提前考虑合规。
>
> ⚠️ **局限 / 可质疑**:主题综述,证据来自受控工作流;三个案例的结论外推需谨慎;不提供可直接落地的工程实现。
>
> 📚 **来源**:arXiv 摘要 + 元数据(未精读全文),收录日期 2026-12-07。见 [`docs/SURVEY.md`](../../../docs/SURVEY.md) 与 [`docs/TAXONOMY.md`](../../../docs/TAXONOMY.md)。
