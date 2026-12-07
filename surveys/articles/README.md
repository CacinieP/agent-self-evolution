# 📰 Articles — 工程实践文章摘要(只留"能抄的")

> 论文告诉你"能做什么",工程文章告诉你"代价是多少"。本页只收录**公开、稳定、且含可操作细节**的文章,并明确写出**该抄什么 / 别抄什么**。

---

## 1. Building effective agents — Anthropic

- **链接**:https://www.anthropic.com/engineering/building-effective-agents
- **一句话**:先把问题做成**工作流**,只在真需要时才上自主 Agent;复杂度的每一层都要用评测证明值得。
- **可操作要点**:
  - 模式谱系:prompt chaining(串行分解)、routing(分流)、parallelization(并行/投票)、orchestrator-workers(编排-执行)、**evaluator-optimizer(生成-评审循环)**。
  - **evaluator-optimizer 就是生产版 Self-Refine**:有明确评价标准、且迭代确实能改进时才用。
  - 工具设计(ACI)与提示设计同等重要:接口清晰、错误信息可读、参数少而明确。
- **该抄什么**:先用最简单方案拿基线,再按"评测缺口"逐层加复杂度 —— 这与 [Skill-Policy Trap](../../surveys/papers/2026-skill-policy-coevolution-trap) 的"先有评测再谈进化"同源。
- **别抄什么**:把"多 Agent 编排"当默认答案。文章本身也强调多数任务不需要。

## 2. Effective context engineering for AI agents — Anthropic

- **链接**:https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
- **一句话**:上下文是**有限且会退化**的资源,目标是"用最少的高信号 token 换最好的结果",而不是把所有东西都塞进去。
- **可操作要点**:
  - 三种长程手段:**压缩**(compaction,总结后重开上下文)、**结构化笔记**(外部持久化状态)、**子 Agent**(隔离上下文、只回传结论)。
  - 检索要 **just-in-time**:保留轻量标识(文件路径、查询、链接),运行时再取内容。
  - 明确反对"上下文越长越好":注意力预算有限,长上下文里中段信息最易被忽略。
- **该抄什么**:**把记忆当成"索引 + 按需取"而不是"全文塞入"** —— 这正是 [STRATA](../../surveys/papers/2026-strata) 分层经验图与 [Memory as Belief](../../surveys/papers/2026-memory-as-belief) 估值机制的工程直觉来源。
- **别抄什么**:把 compression 当成"免费"——压缩本身会丢信息,需要独立的回归集验证(见 [Failure Modes](../../surveys/papers/2026-memory-evolution-failure-modes))。

## 3. Equipping agents for the real world with Agent Skills — Anthropic

- **链接**:https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills
- **一句话**:技能是**带 `SKILL.md` 的文件夹**(说明 + 脚本 + 参考资料),用**渐进披露**(先给元数据、按需加载正文/脚本)把"能力"变成可组合、可版本化的资产。
- **可操作要点**:
  - 结构:`SKILL.md`(何时用/怎么用)+ 可选脚本 + 参考文档;模型先读摘要,需要时再展开。
  - 技能可由 Agent 自己编写,但**要能被审阅**——这正是"技能即一等公民"的工程形态。
  - 组合优先于巨型单体:小技能 + 明确触发条件,比一个万能 prompt 更稳。
- **该抄什么**:把技能存成**文件 + 元数据 + 可执行脚本**。它天然支持 2026 年技能治理三件套:入库验证([Skill-V](../../surveys/papers/2026-skill-v))、库级管理([Selm](../../surveys/papers/2026-selm))、污染隔离([Skill Misevolution](../../surveys/papers/2026-skill-misevolution))。
- **别抄什么**:假设"Agent 自己写技能就一定安全"。同一形态已被证明可被固化成后门([Experience Backdoor](../../surveys/papers/2026-experience-backdoor))。

## 4. Darwin Gödel Machine — Sakana AI(项目页)

- **链接**:https://sakana.ai/dgm/
- **一句话**:让编码 Agent 改写**自己的代码**,用基准成绩做实证筛选,并保留一个进化 archive 做开放式探索。
- **可操作要点**:
  - 关键设计不是"自改写",而是**用外部基准投票**:改得更好才有资格成为新基线。
  - 保留多样化的历史版本(archive),避免早熟收敛。
  - 论文/项目页均强调沙箱与可审计性。
- **该抄什么**:**"改完必须跑基准 + 保留历史版本"** 两条,可直接用在任何自修改系统上(对应本仓库 [审计账本](../../practices/snippets/experience_ledger.py))。
- **别抄什么**:无沙箱自改写。Gödel 类做到生产级的前提是审计、回滚、红线告警三件齐全 —— 这也是 [SURVEY §6.6](../../docs/SURVEY.md) 修订后仍保留的判断。

---

## 收录标准

1. 有**公开稳定链接**(CI 会检查);
2. 讲的是**工程取舍**,不是新闻稿;
3. 能明确写出"该抄/别抄",否则不收;
4. 与仓库内论文条目**互相引用**,避免成为孤岛。
