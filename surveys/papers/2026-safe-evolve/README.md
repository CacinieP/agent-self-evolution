# SafeEvolve: Harness-Policy Co-Evolution from Agent Experience for Safety Alignment

- **作者**: Qinghua Mao, Wanying Qu, Dadi Guo, Leitao Yuan et al.(共 11 人)
- **发表**: arXiv:2609.02786 (2026-09-02)
- **链接**: https://arxiv.org/abs/2609.02786
- **代码 / 项目**: https://github.com/MaoPopovich/SafeEvolve

## 一句话总结
Agent 的安全性同时被"基座模型"和"harness"决定,只改一边都不够:让安全经验同时驱动 harness 与策略的协同进化。

## 核心方法
SafeEvolve 从已完成 on-policy 轨迹中提取安全经验(哪一步引入了风险、事后如何中断),用它同时更新 harness(运行时门控、工具权限、执行约束)与策略(内化安全行为);两者互为约束,避免"模型学乖了但 harness 仍放行"或反之。

## 关键贡献
提出 harness-policy 协同的安全对齐路径,把运行时控制与内在安全接起来;给出可操作的经验→harness 改写规则。

## 维度速查 (TAXONOMY)
```
What:   Architecture(harness)+ Model(策略)+ 安全
When:   Inter-test-time
How:    RL + 规则改写(经验驱动)· Online
Where:  General(多步执行轨迹)
Eval:   Safety、Adaptivity
```

> 💡 **点评 / 启发**:和 2610.36826、2611.36706 是同一范式的安全版:**harness 是 2026 年的主战场**。实践建议:安全约束优先放进 harness(可回滚、可审计),策略层只做"倾向",不要押注单一层。
>
> ⚠️ **局限 / 可质疑**:安全经验抽取依赖事后判定,可能漏掉长尾;协同更新存在互相抵消的风险;开源仓库需自行评估实现完整度。
>
> 📚 **来源**:arXiv 摘要 + 元数据(未精读全文),收录日期 2026-12-07。见 [`docs/SURVEY.md`](../../../docs/SURVEY.md) 与 [`docs/TAXONOMY.md`](../../../docs/TAXONOMY.md)。
