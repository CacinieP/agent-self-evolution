# Next-Generation Agentic Reinforcement Learning Systems Enable Self-Evolving Agents

- **作者**: Ran Yan, Wei Fu, Jiale Li, Shusheng Xu et al.(共 24 人)
- **发表**: arXiv:2607.01120 (2026-07-01)
- **链接**: https://arxiv.org/abs/2607.01120

## 一句话总结
从系统角度看自进化:企业里部署的 Agent 权重、prompt、工具、harness 全部冻结,要进步只能靠"Agentic RL 系统"把数据采集—训练—评测—再部署这条人工回路自动化。

## 核心方法
提出下一代 Agentic RL 系统需具备的四项能力:(1) 轨迹级数据自动闭环(采集、过滤、去重);(2) 环境规模化与可复现(沙箱、模拟器);(3) 训练—评测—部署的连续管道(而非一次性离线);(4) 权重与 harness 协同更新。并以生产级 coding / 客服 / 科研助手场景说明改造点。

## 关键贡献
把"自进化"从算法问题变成**基础设施问题**:大多数团队卡住的不是没有方法,而是没有可循环的数据与评测管道;同时以 OpenClaw 一类个人 Agent 为例说明消费级与生产级路径差异。

## 维度速查 (TAXONOMY)
```
What:   Model(权重)+ Architecture(harness)
When:   Inter-test-time(离线批式闭环,近似持续训练)
How:    RL(agentic RL)+ 系统级自动化 · Offline→Online
Where:  Coding / 客服 / 科研助手(生产部署)
Eval:   Efficiency(闭环吞吐/成本)、Adaptivity
```

> 💡 **点评 / 启发**:这是给做平台的人写的论文:**先建管道,再谈算法**。若你只有一个固定 API 模型且无训练权限,可借鉴的是它的"harness 协同更新"部分(等价于本仓库的记忆/技能/工具层自进化)。
>
> ⚠️ **局限 / 可质疑**:偏系统与展望,缺少统一对照实验;生产环境的安全/合规闭环(谁能批准一次权重上线)几乎未展开。
>
> 📚 **来源**:arXiv 摘要 + 元数据(未精读全文),收录日期 2026-12-07。见 [`docs/SURVEY.md`](../../../docs/SURVEY.md) 与 [`docs/TAXONOMY.md`](../../../docs/TAXONOMY.md)。
