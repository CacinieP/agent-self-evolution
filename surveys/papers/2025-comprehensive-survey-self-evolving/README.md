# A Comprehensive Survey of Self-Evolving AI Agents: A New Paradigm Bridging Foundation Models and Lifelong Agentic Systems

- **作者**: Jinyuan Fang, Yanwen Peng, Xi Zhang, Yingxu Wang et al.(共 15 人)
- **发表**: arXiv:2508.07407 (2025-08-10) · Github Repo: https://github.com/EvoAgentX/Awesome-Self-Evolving-Agents
- **链接**: https://arxiv.org/abs/2508.07407
- **代码 / 项目**: https://github.com/EvoAgentX/Awesome-Self-Evolving-Agents

## 一句话总结
把"自进化 Agent"统一成"系统输入 → Agent 系统 → 环境 → 优化器"的反馈闭环,并据此组织全部已有方法,是 2026 年被引用最多的领域地图之一。

## 核心方法
提出四段式统一框架:(1) System Inputs(任务/用户反馈/环境信号);(2) Agent System(模型+上下文+工具+架构);(3) Environment(执行与结果);(4) Optimisers(人类/LLM/RL/规则——谁根据反馈改 Agent 的哪个组件)。再按"优化器作用对象"与"反馈来源"两个轴切分文献,并与终身学习、模型编辑等相邻范式划界。

## 关键贡献
给出自进化 Agent 的正式定义与判据;把散落在 Prompt 优化、记忆、技能、架构搜索、Agentic RL 的工作映射到同一闭环;提出部署期安全/可审计/评测三大开放问题。

## 维度速查 (TAXONOMY)
```
What:   综述(覆盖 Model / Context / Tool / Arch 四支柱)
When:   覆盖 Intra-test-time 与 Inter-test-time
How:    覆盖 Reward-based / Imitation / Population 三族 + 优化器视角
Where:  General + Coding / Web / Science 等专属域
Eval:   提出评测三层次(静态、短程自适应、长程终身),并指出 episodic 基准的结构性缺陷
```

> 💡 **点评 / 启发**:读它的最大收益不是"多知道几篇论文",而是拿到一个**可操作的责任划分**:任何自进化系统都要回答"谁(优化器)根据什么反馈改哪个组件"。本仓库 TAXONOMY 的骨架即来源于此,建议与 2608.18104 的动态图视角对读——前者按组件切,后者按"图结构变化"切。
>
> ⚠️ **局限 / 可质疑**:综述性质,不含新实验;对 2026 年涌现的 harness 协同进化、技能库生命周期管理只覆盖到雏形。作为索引很好,作为技术判断需配合具体方法论文。
>
> 📚 **来源**:arXiv 摘要 + 元数据(未精读全文),收录日期 2026-12-07。见 [`docs/SURVEY.md`](../../../docs/SURVEY.md) 与 [`docs/TAXONOMY.md`](../../../docs/TAXONOMY.md)。
