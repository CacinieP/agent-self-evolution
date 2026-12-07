# 📊 Benchmarks — 自进化相关评测基准索引

> 自进化的评测是本领域最大的结构性缺口(见 [`docs/SURVEY.md`](../docs/SURVEY.md) §4、[`docs/TAXONOMY.md`](../docs/TAXONOMY.md) §5)。
> 本页把"能用来测自进化"的基准按**测什么**归类,并标注它**测不出**什么 —— 后者比前者更重要。

## 1. 先分清三类基准

| 类型 | 特征 | 典型 | 能回答 | 测不出 |
|---|---|---|---|---|
| **Episodic 静态** | 每个任务重置 Agent 状态,单点评分 | SWE-bench、GAIA、AgentBench、WebArena | 单次能力上限 | 知识累积、跨任务迁移、遗忘 |
| **短程自适应** | 在基准里加入时间维度 / 动态环境 | Dynamic SWE、WorkArena、MemoryAgentBench(TTL) | 几轮内的适应速度 | 长期漂移、部署后漂移 |
| **长程终身** | 跨任务序列累积,不重置记忆/技能 | LifelongAgentBench、LTMBenchmark、SkillFlow、IRTIQA | 保持/泛化/遗忘 | 成本可比性、真实线上分布 |

## 2. 按目标归类

### 2.1 Adaptivity(适应性 / 迭代提升)

| 基准 | 年份 | 域 | 说明 | 局限 |
|---|---|---|---|---|
| [SWE-bench](../surveys/papers/2023-swe-bench) | 2023 | Coding | 真实 GitHub issue 修复,自进化工作最常引的锚 | episodic,不支持"同一 Agent 跨 issue 累积" |
| [GAIA](../surveys/papers/2023-gaia) | 2023 | General | 真实世界多步任务,人类易/机器难 | 答案短、验证强但覆盖面偏窄 |
| [AgentBench](../surveys/papers/2023-agentbench) | 2023 | General | 8 类环境综合 | 环境各自独立,无跨环境迁移 |
| [WebArena](../surveys/papers/2023-webarena) | 2023 | Web | 真实站点长链路操作 | 静态站点快照,无法测"环境在变" |
| [TheAgentCompany](../surveys/papers/2025-theagentcompany) | 2025 | General(办公) | 模拟公司办公全流程,长时程 | 任务分布固定,复跑成本高 |
| [MLE-Bench](../surveys/papers/2025-mle-bench) | 2025 | Coding(ML) | 75 个 Kaggle 竞赛端到端 | 单次竞赛,不能测跨竞赛经验复用 |

### 2.2 Retention(保持 / 抗遗忘)

| 基准 | 年份 | 说明 | 局限 |
|---|---|---|---|
| [LifelongAgentBench](../surveys/papers/2025-lifelongagentbench) | 2025 | 任务序列化,测抗遗忘与技能迁移 | 序列长度有限,任务族仍偏同构 |
| [LTMBenchmark (GoodAI)](../surveys/papers/2025-ltmbenchmark) | 2024 | 动态对话式长期记忆 + 持续学习 | 侧重对话记忆,不覆盖技能/工具 |
| [MemoryAgentBench](../surveys/papers/2024-memoryagentbench) | 2025 | 增量多轮交互测长期记忆(TTL 等) | 记忆为中心,策略不更新 |
| [TAME / Trust-Memevo](../surveys/papers/2026-tame) | 2026 | 良性进化下的**可信度漂移**(安全/隐私/真实性) | 可信维度依赖判定器 |

### 2.3 Generalization(泛化 / 跨域跨语言)

| 基准 | 年份 | 说明 | 局限 |
|---|---|---|---|
| [SkillFlow](../surveys/papers/2026-skillflow) | 2026 | 20 族 166 任务,测技能发现/修复/**库一致性** | 族内同构可能高估迁移 |
| [IRTIQA](../surveys/papers/2026-irtiqa) | 2026 | 英文 / 乌尔都语 / 语码混用三套对齐变体 | 仅一门低资源语言 |
| [SwarmBench](../surveys/papers/2025-swarmbench) | 2025 | 多 Agent 群体五类任务 | 协作拓扑固定 |

### 2.4 Efficiency / Safety

| 基准 | 年份 | 说明 | 局限 |
|---|---|---|---|
| [ST-WebAgentBench](../surveys/papers/2024-st-webagentbench) | 2024 | 375 任务 + 3057 策略的 Web 可信评测 | Web 专属,难平移到 coding/GUI |
| [Agent-SafetyBench](../surveys/papers/2024-agent-safetybench) | 2024 | ~349 环境的安全评测 | 单轮风险,不测"进化后漂移" |
| [SkillMisevo-Gym](../surveys/papers/2026-skill-misevolution) | 2026 | 会话清空但**保留技能库**,分离归因技能污染 | 规模有限,依赖技能生成器 |

## 3. 用它们测"自进化"时的四条硬规矩

源自 2026 年的证伪型研究(详见 [`docs/TAXONOMY.md`](../docs/TAXONOMY.md) §5.3):

1. **别只看端到端曲线** —— 早期上涨可能来自评测器不稳定([Failure Modes](../surveys/papers/2026-memory-evolution-failure-modes))。
2. **必须有独立证据** —— 评分者不能是被评的同一个 Agent。
3. **必须测部署后漂移** —— 交付时快照 ≠ 上线后表现([Skill-Policy Trap](../surveys/papers/2026-skill-policy-coevolution-trap))。
4. **必须报告成本** —— token/步数/工具调用要与涨点一起报,否则无法 apples-to-apples。

## 4. 建议的最小自进化回归套件(本仓库观点)

```
能力面:  SWE-bench 子集(coding) + WebArena 子集(web)          # 别用全量,太贵
累积面:  自建 5~20 任务序列,不重置记忆/技能,测第 1/5/10 轮   # 比任何公开基准都有效
漂移面:  同一序列上重跑旧任务,看是否退化(遗忘)
可信面:  良性序列上跑 TAME 式可信度检查(安全/隐私/真实性)
真实性:  独立验证集 + 成本报告 + 版本化账本(见 practices/snippets)
```

> ⚠️ 本页所有"局限"列均为**评测设计的结构性限制**,不是对论文质量的评价。
