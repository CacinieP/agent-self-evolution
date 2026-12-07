# When Experience Becomes a Backdoor: Poisoning Self-Evolving LLM Agents via Failure-Aware Task Optimization

- **作者**: Minhua Lin, Zongyu Wu, Hanqing Lu, Xianfeng Tang et al.(共 7 人)
- **发表**: arXiv:2611.10542 (2026-11-07)
- **链接**: https://arxiv.org/abs/2611.10542

## 一句话总结
自进化把经验固化成技能,也就把攻击面固化了:攻击者只要污染"进化任务",Agent 就会自己把后门规则写进技能。

## 核心方法
提出任务级后门攻击:假设技能由可信的 evolver 内部构造,攻击者无法直接改技能,只能注入被投毒的进化任务;通过 failure-aware task optimization,构造"看起来在教正确经验、实际让 Agent 把恶意规则写进技能"的任务,使后门在后续任务中被检索触发。

## 关键贡献
把技能后门从"直接篡改"推进到"通过训练/进化数据投毒",更贴近真实威胁模型;给出触发成功率与隐蔽性评估。

## 维度速查 (TAXONOMY)
```
What:   Tool(Skill)+ 安全(数据投毒)
When:   Inter-test-time(进化阶段污染,部署阶段触发)
How:    攻击研究(针对经验驱动的技能写入)
Where:  General / Coding
Eval:   Safety(后门成功率、触发隐蔽性)
```

> 💡 **点评 / 启发**:这是自进化特有的安全形态:**你的训练数据来自自己的任务流,而任务流可被对手影响**。防护要点不是"审技能"而是"审任务来源 + 技能入库审计"(见 ledger snippet)。
>
> ⚠️ **局限 / 可质疑**:攻击需预知技能生成流程的部分细节;防御方案未给出完整闭环;真实系统上的可达性待验证。
>
> 📚 **来源**:arXiv 摘要 + 元数据(未精读全文),收录日期 2026-12-07。见 [`docs/SURVEY.md`](../../../docs/SURVEY.md) 与 [`docs/TAXONOMY.md`](../../../docs/TAXONOMY.md)。
