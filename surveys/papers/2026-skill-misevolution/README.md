# Practice Makes Unsafe: Skill Misevolution in Self-Improving LLM Agents

- **作者**: Xutao Mao, Liangjie Zhao, Xiang Zheng, Cong Wang
- **发表**: arXiv:2608.12851 (2026-08-13)
- **链接**: https://arxiv.org/abs/2608.12851

## 一句话总结
技能会把"不安全流程"固化下来:Agent 完成了一次不安全任务,这段流程被写进技能,之后一个完全良性的任务也会重演同样的伤害。

## 核心方法
定义 skill misevolution 的两个必要条件(写入不安全流程 + 后续任务检索并遵循);构建 SkillMisevo-Gym——每个任务会话都清空、但**保留技能库**,从而可以分别检查"是否写进去"与"是否被复用";并测量不同技能进化方法的污染率与持续轮次。

## 关键贡献
把"误进化"从模型层拉到技能层;给出可分离归因的实验环境,证明良性任务序列即可造成危害,无需恶意输入。

## 维度速查 (TAXONOMY)
```
What:   Tool(Skill)+ 安全
When:   Inter-test-time
How:    诊断/攻击研究(针对 Imitation 式技能复用)
Where:  Coding / Interactive
Eval:   Safety(污染率、跨任务传播)
```

> 💡 **点评 / 启发**:与本次收录的 2610.11781(Skill-V 可验证库)、2608.30429(EvoSkill Injection)构成"技能安全三部曲":**问题(固化)— 检测(红队)— 治理(验证)**。你的技能库必须能"逐条删除 + 定期复检",否则它就是负债。
>
> ⚠️ **局限 / 可质疑**:Gym 规模有限;污染率对基座模型与技能生成器敏感;未覆盖权重级内化后的隐性残留。
>
> 📚 **来源**:arXiv 摘要 + 元数据(未精读全文),收录日期 2026-12-07。见 [`docs/SURVEY.md`](../../../docs/SURVEY.md) 与 [`docs/TAXONOMY.md`](../../../docs/TAXONOMY.md)。
