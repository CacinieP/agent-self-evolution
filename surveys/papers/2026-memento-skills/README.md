# Memento-Skills: Let Agents Design Agents

- **作者**: Huichi Zhou, Siyuan Guo, Anjie Liu, Zhongwei Yu et al.(共 17 人)
- **发表**: arXiv:2603.18743 (2026-03-19) · Memento-Skills Technical Report
- **链接**: https://arxiv.org/abs/2603.18743

## 一句话总结
让 Agent 自己设计 Agent:技能以结构化 markdown 文件形式作为"可演化的状态化提示",既能被选择、也能被在线编写与扩容。

## 核心方法
Memento-Skills 构建"会设计 Agent 的 Agent":以 stateful prompts 承载技能(每条技能=结构化的行为+上下文,存为 markdown);一个可行为训练的路由器负责技能选择,同时允许在线写入新技能、扩展技能库,使"选技能"与"写技能"协同进化——全程不改模型参数。

## 关键贡献
用文件级技能实现无需参数更新的持续学习;把"技能选择"作为可训练的行为层,缓解纯检索式选择的失配;给出 skills-as-artifacts 的具体工程形态。

## 维度速查 (TAXONOMY)
```
What:   Context(技能即状态化上下文)+ Tool(技能库)+ Architecture(自设计)
When:   Inter-test-time
How:    Imitation(技能复用)+ 路由行为训练 · Online · On-policy
Where:  General(Web/终端等基础技能起步)
Eval:   Adaptivity、Generalization
```

> 💡 **点评 / 启发**:与 2603.02766 同期的另一条技能路线:一个偏"自动发现"(EvoSkill),一个偏"Agent 自设计 + 行为对齐路由"(Memento)。若你只能做无训练部署,**这条最可抄**:技能=markdown 文件,路由=小模型或规则,库=git。
>
> ⚠️ **局限 / 可质疑**:markdown 技能的规模上限与冲突管理未解;路由训练仍需数据;"Agent 设计 Agent"的失败模式(设计出无法验证的技能)缺少护栏。
>
> 📚 **来源**:arXiv 摘要 + 元数据(未精读全文),收录日期 2026-12-07。见 [`docs/SURVEY.md`](../../../docs/SURVEY.md) 与 [`docs/TAXONOMY.md`](../../../docs/TAXONOMY.md)。
