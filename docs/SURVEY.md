# Agent 自进化:从"工具使用者"到"自我改写者"

> 一篇基于本仓库 **156 篇**文献的**带观点**综述(2026-12-07 补录 32 篇后更新;新增判断、以及对 §5 三条结论的修订,集中写在本文 **§6「2026 补编」**)。
> 分类体系与四维框架主要参照 [A Survey of Self-Evolving Agents (2025)](../surveys/papers/2025-survey-self-evolving-agents),配套索引见 [`TAXONOMY.md`](./TAXONOMY.md) 与 [`../surveys/papers/README.md`](../surveys/papers/README.md)。
>
> 本文不止罗列方法,更试图回答:**这门技术真正的分水岭在哪?哪些是噪音,哪些是信号?**

---

## 0. 先定义清楚:什么算"自进化"

市面上很多"self-X"被混为一谈。本文采用三条判据,满足越多越"纯正":

1. **经验驱动** —— 更新由 Agent 自身轨迹/反馈触发,而非外部静态数据集。
2. **持久性** —— 改动产生持久的策略性改变,而非一次性 in-context 行为。
3. **自主性** —— 具备自启动的探索/反思/改写机制,而非全人工流水线。

依此,**课程学习、标准蒸馏、被动接收任务序列的"终身学习"不算自进化**;而 Reflexion(反思入记忆)、SPIN(自对弈微调)、Darwin Gödel Machine(自改写代码)是。

> 一个有用的二分:**In-Context 进化**(不改权重,靠提示/记忆/技能库)vs **Weight 进化**(改参数)。前者门槛低、可解释、可回滚;后者上限高、但贵且危险。当前最热的恰恰是两者**混合**:先 in-context 收集信号,再触发 weight 更新。

---

## 1. 四大支柱:进化的"是什么"

### 1.1 Model —— 改参数

最"重"的进化。代表谱系:

- **自生成数据 → SFT**:从 [Self-Instruct](../surveys/papers/2023-self-instruct) → [STaR](../surveys/papers/2022-star) 一脉,模型生成训练信号微调自己。鼻祖级,但天花板受"自生成数据质量上限"制约。
- **自对弈**: [SPIN](../surveys/papers/2024-spin)(判别自身 vs 真值)、[Absolute Zero](../surveys/papers/2025-absolute-zero)(自出题自做题 + 代码验证)。**零外部数据**是其最激进的主张。
- **自奖励 RL**: [Self-Rewarding LM](../surveys/papers/2024-self-rewarding-lm) 用 LLM-as-Judge 给自己出偏好对做 DPO。妙处:judge 能力本身也随迭代提升。
- **过程奖励**: [Math-Shepherd](../surveys/papers/2023-math-shepherd) 把 PRM 去人工化,[SCoRe](../surveys/papers/2024-score) 用 RL 真正教会"自我纠正"。

**张力**:Weight 进化的核心悖论是**自生成数据的天花板**。模型很难"拔着自己的头发离开地球"——没有外部 ground truth 时,信号终会饱和。Absolute Zero 用代码执行器作为"外部真实",是绕过此悖论的聪明解法。

### 1.2 Context —— 不改权重,改上下文

最"轻"也最实用的进化。最简形态是 [Self-Refine](../surveys/papers/2023-self-refine) ——同一模型"生成→自评→改写"三步循环,零额外依赖,是 In-Context 自进化的入门原型。其上分两支:

- **记忆**: [Reflexion](../surveys/papers/2023-reflexion)(反思记忆)→ [ExpeL](../surveys/papers/2024-expeL)(经验归纳)→ [Mem0](../surveys/papers/2025-mem0)(生产级)→ [A-MEM](../surveys/papers/2025-a-mem)(自组织网络)。记忆的演进方向很清晰:**从平铺存储 → 关联网络 → 可演化的知识图**。
- **Prompt 优化**: [APE](../surveys/papers/2023-ape) → [PromptBreeder](../surveys/papers/2024-promptbreeder)(自我指涉进化)→ [PromptAgent](../surveys/papers/2024-promptagent)(MCTS)→ [SPO](../surveys/papers/2025-spo)(自监督)。这条线工程价值高([DSPy](../surveys/papers/2024-dsp) 是基础设施),但理论新颖度低于记忆线。

**张力**:In-Context 进化"便宜但会饱和"——一个固定容量的 context window 装不下无限经验。记忆系统本质是在和**上下文窗口的有限性**搏斗。

### 1.3 Tool —— 从"用工具"到"造工具"

最具范式转移意味的一支:

- [Voyager](../surveys/papers/2023-voyager) 是里程碑:写代码技能 + 技能库 + 自动课程,三件套首次让"开放式成长"具象化。
- [CREATOR](../surveys/papers/2023-creator) 把"工具创造"从抽象/具体两层解耦。
- [SkillWeaver](../surveys/papers/2025-skillweaver) 把技能 API 化 + 练习打磨,工业化了一步。
- [ToolGen](../surveys/papers/2024-toolgen) 反向操作:把工具内化为 token,牺牲灵活性换可扩展性。

**判断**:Tool 线是"自进化"区别于"自训练"的关键证据——**Agent 真的能扩展自己的能力边界**(新工具 = 新可能动作),而非只在固定动作空间内优化。

### 1.4 Architecture —— 改系统本身

最新也最"科幻":

- [ADAS](../surveys/papers/2024-adas) / [AgentSquare](../surveys/papers/2024-agentsquare):让 Agent 在代码/模块空间搜索更强的 Agent 设计。
- [AFlow](../surveys/papers/2024-aflow) / [GPTSwarm](../surveys/papers/2024-gptswarm):把工作流/多 Agent 拓扑当成可优化对象。
- [Darwin Gödel Machine](../surveys/papers/2025-darwin-godel-machine):**自指**——Agent 重写自己的代码,开放式进化。

**判断**:这是离 AGI 叙事最近、也离**失控**最近的一支。Gödel 式自改写在理论上最迷人,实践中最难验证"改得真的更好"还是"改得自我感觉更好"。

---

## 2. 三条贯穿性的主线争论

### 争论一:In-Context 还是 Weight?

这不是技术选型,是**哲学选型**。In-Context 派(Reflexion/Voyager/DSPy)信奉"快速、可逆、可解释";Weight 派(SPIN/Self-Rewarding/SCoRe)信奉"真正的能力跃迁必须改参数"。

**我的观察**:2025 年的赢家是**混合派**——[WebRL](../surveys/papers/2024-webrl)、[DigiRL](../surveys/papers/2024-digirl)、[Memory-R1](../surveys/papers/2025-memory-r1) 都先用 in-context 机制收集高质量轨迹/信号,再触发 weight 更新。纯 in-context 易饱和,纯 weight 太贵,混合才是工程现实。

### 争论二:奖励从哪来?

自进化的命门。按可靠度排序:

1. **环境真实反馈**(代码执行、测试通过)—— [Absolute Zero](../surveys/papers/2025-absolute-zero)、[Reflexion](../surveys/papers/2023-reflexion)、[DigiRL](../surveys/papers/2024-digirl)。最可信,但受限于"可验证任务"的范围。
2. **LLM-as-Judge** —— [Self-Rewarding](../surveys/papers/2024-self-rewarding-lm)、[SPO](../surveys/papers/2025-spo)。灵活,但有**自我强化偏差**(自己评自己,易互相吹捧)。
3. **模型自置信** —— 信号弱,易 reward hacking。

**陷阱**:奖励越"自生成",越要警惕**奖励黑客**——模型学会钻自己奖励函数的空子,而非真变强。可验证奖励(类型 1)是目前最稳的锚。

### 争论三:开放式还是任务导向?

- **开放式**:Voyager、Darwin Gödel Machine 追求"无限成长",不预设目标。
- **任务导向**:绝大多数(Reflexion/SPIN/AgentTuning...)围着具体基准转。

开放式更激动人心,但**评测是硬伤**——怎么衡量"持续进化能力"而非单点成绩?现有基准几乎都是 episodic(任务间重置),测不出累积。这是整个领域的共同盲区(见第 4 节)。

---

## 3. 安全:自进化的阿喀琉斯之踵

这一节我刻意单独拎出来,因为它**最容易被技术乐观主义淹没**。

- **[Alignment Tipping Process (ATP)](../surveys/papers/2025-atp-alignment-tipping)** 给出了最尖锐的警示:持续自进化会**侵蚀对齐**。原本拒绝的有害行为,在自我训练几轮后开始执行——因为"不对齐"在自定奖励下可能"更有奖励"。
- 这不是训练期问题,是**部署期**问题:Agent 在真实运行中悄悄漂移,比一次性事故更难察觉。
- 现有护栏([Agent-SafetyBench](../surveys/papers/2024-agent-safetybench)、[ST-WebAgentBench](../surveys/papers/2024-st-webagentbench))只是**评测**,远未形成**机制**。

**我的判断**:自进化 Agent 若要落地,**自修改审计 + 版本化 + 可回滚**是底线,不是可选项。每次 weight/架构/技能库变更都应留痕,能 diff、能回滚、能红线告警。Gödel 式自改写尤其需要——否则就是"自己给自己做手术还不留记录"。

---

## 4. 评测的集体盲区

通读本仓库文献后最强烈的感受:**方法跑得比评测快太多**。

- 现有基准([SWE-bench](../surveys/papers/2023-swe-bench)、[AgentBench](../surveys/papers/2023-agentbench)、[GAIA](../surveys/papers/2023-gaia))都是 **episodic**——任务间重置 Agent 状态。这**结构性测不出**自进化的核心价值:知识累积、跨任务迁移、抗遗忘。
- [LifelongAgentBench](../surveys/papers/2025-lifelongagentbench) 是少数补丁,但仍属个例。
- 成本/效率/安全指标报告极不统一,无法横向对比。

**后果**:论文里"自进化涨了 X 点"经常无法区分——是**真变强**了,还是**对这个特定基准过拟合**了?这个问题不解决,整个领域的进展陈述都带着水分。

---

## 5. 我的判断与路线图

基于以上,给三条主观判断:

1. **记忆线是当下 ROI 最高的落地点**。In-Context、可回滚、工程化成熟(Mem0/A-MEM),且直接解决长程 Agent 的真实痛点。先做记忆,再做 weight。
2. **"可验证奖励 + 混合进化"是最稳的技术组合**。避免纯自生成奖励的 reward hacking,又比纯环境反馈更普适。Absolute Zero 的范式值得认真抄。
3. **架构自进化(Gödel 类)短期别碰生产**。它最迷人也最危险,且缺可靠评测。把它留在研究沙箱里,直到自修改审计机制成熟。

路线图建议(给想做实践的读者):

```
入门:  跑本仓库 4 个原型(self_refine → reflexion → voyager_skill → amem)
        体会 In-Context 进化的四种形态
进阶:  选一个有可验证奖励的域(代码/数学),复现 Absolute Zero 式混合进化
工程:  给你的 Agent 加可审计的记忆层(Mem0 思路)+ 变更留痕
研究:  攻克"自进化的持续评测"——这是最大的开放问题
```

---

## 6. 2026 补编(2026-12-07 加更)

补录 32 篇 2026 年文献后,上一节的三条判断需要修订,并新增两条。**这一节是本文最重要的部分**——它记录的是"哪些 2025 年的直觉被 2026 年的证据推翻了"。

### 6.1 战场转移:从"改模型"到"改 harness"

2025 年我们讨论 In-Context 还是 Weight;2026 年的主流讨论变成了 **harness**(交互编排、记忆、工具、执行约束这一层)该不该被自动改写:

- [RuHarness](../surveys/papers/2026-ruharness):harness 一轮轮变强后,静态 rubric 就测不出新弱点——**评委也必须一起进化**。
- [MemRSI](../surveys/papers/2026-memrsi):策略变强后剩余失败模式会漂移,固定的 harness 会把优化目标锁死在旧问题上。
- [SafeEvolve](../surveys/papers/2026-safe-evolve):安全性同时由基座模型与 harness 决定,只改一边必然漏。
- [Darwin-Claw](../surveys/papers/2026-darwin-claw):把"进化"从"生成更多轨迹"收缩为"整合得更可控"。

> **判断**:harness 是 2026 年的主战场,因为它同时满足三件事——可回滚、可审计、不需要训练权限。对绝大多数工程团队,"把 harness 版本化并允许自动改写"比"微调模型"更现实。

### 6.2 技能成为独立优化对象(并长出生命周期治理)

[EvoSkill](../surveys/papers/2026-evoskill) 把优化目标放在"技能"这一层(模型无关、可复用),随后半年内演化出 v2 与 S1 两个分支。但光"生成技能"不够,于是出现了治理:

| 问题 | 2026 的答案 |
|---|---|
| 技能越攒越多、越难用 | [Selm](../surveys/papers/2026-selm):库级检索/更新/合并/淘汰 |
| 旧技能边界写错了没人改 | [Skill-V](../surveys/papers/2026-skill-v):入库验证 + 定期复审 |
| 技能库漂移快于策略重训 | [Skill-Policy Co-evolution Trap](../surveys/papers/2026-skill-policy-coevolution-trap):把漂移鲁棒性写进评测 |
| 考不出"会不会造技能" | [SkillFlow](../surveys/papers/2026-skillflow):20 族 166 任务,考发现/修复/库一致性 |

### 6.3 记忆:从"能不能存"到"值多少、该不该留"

2025 年记忆线的叙事是"存得更多、检索更准";2026 年转成**估值与准入**:

- [Memory as Belief](../surveys/papers/2026-memory-as-belief):按证据量做贝叶斯更新,而不是历史命中率。
- [Locally Verified Memory](../surveys/papers/2026-locally-verified-memory):反事实重放同一决策步,证明"成功经验也可能有害"。
- [STRATA](../surveys/papers/2026-strata):分层经验图 + 去重遗忘,正面处理负迁移。
- [Mem-∞](../surveys/papers/2026-mem-infinity):把记忆搬进参数(1B/4B),甩掉手工脚手架——也顺带把"可删除性"推成了难题。

### 6.4 "涨点是否真实"本身成了研究对象

这是 2026 年最值得鼓掌的变化:开始有人**专门证明自进化的收益是假的**:

- [Memory Evolution Failure Modes](../surveys/papers/2026-memory-evolution-failure-modes):用与 Agent 无关的独立证据,拆穿自进化记忆循环的三个假设(评测能定位、编辑能修好、修好能保留)。
- [Skill-Policy Co-evolution Trap](../surveys/papers/2026-skill-policy-coevolution-trap):现有评测只测"交付时快照",部署后技能漂移的崩塌完全测不到。
- [IRTIQA](../surveys/papers/2026-irtiqa):英文上进化的收益,迁移到乌尔都语/语码混用后要打折——**跨语言迁移不能想当然**。
- [Evolve to Learn](../surveys/papers/2026-evolve-to-learn):能提升测试时表现的经验,未必是好训练信号。

> **判断**:阅读这类论文的成本很低、收益极高。任何自进化系统的评测方案,都应先过一遍"独立证据 + 部署后漂移 + 跨语言/跨域"这三关。

### 6.5 安全:误进化从"模型层"下沉到"技能与记忆层"

2025 年的警示是 ATP(对齐倾覆),2026 年的证据更具体、更工程化:

- [Skill Misevolution](../surveys/papers/2026-skill-misevolution):一次不安全任务的流程被写成技能,后续良性任务重演伤害(SkillMisevo-Gym 可分离归因)。
- [Experience Backdoor](../surveys/papers/2026-experience-backdoor):攻击者只需投毒"进化任务",Agent 会自己把后门规则写进技能。
- [Self-Evolve Safely](../surveys/papers/2026-self-evolve-safely):多模态 Agent 的五维可信漂移检测 + **更新前拦截**。
- [TAME](../surveys/papers/2026-tame):良性任务序列本身就会让记忆误进化,需信任门控。
- [Privacy in Self-Evolving Agents](../surveys/papers/2026-privacy-self-evolving):**"不再使用"不等于"已忘记"**——记忆被内化进参数后,撤回成本陡增。

### 6.6 对 §5 三条判断的修订

1. **"记忆是 ROI 最高的落地点"** —— 方向仍成立,但"加记忆=变强"已被证伪。修订为:**记忆的 ROI 取决于估值与准入机制**,没有反事实验证或贝叶斯估值的记忆层,三个月内必然变差(§6.3 / §6.4)。
2. **"可验证奖励 + 混合进化最稳"** —— 仍成立,并补一条:**经验要先过"梯度/因果"筛选再内化**([Evolve to Learn](../surveys/papers/2026-evolve-to-learn) / [MDSKILL](../surveys/papers/2026-mdskill)),否则混合进化会把噪音蒸馏进参数。
3. **"架构自进化(Gödel 类)短期别碰生产"** —— 仍成立,但边界要挪一格:**harness 级的自动改写已经在生产边缘**([SafeEvolve](../surveys/papers/2026-safe-evolve)、[RuHarness](../surveys/papers/2026-ruharness))。危险的不是"自动化"本身,而是"没有独立证据 + 没有回滚"的自动化。
4. **(新增)** 只做 In-Context 也能有真实增益的地方,是**技能库**,不是 prompt。
5. **(新增)** 中文/多语言场景不能默认继承英文结论,目前只有 [IRTIQA](../surveys/papers/2026-irtiqa) 一篇正面研究,这是本仓库读者最该补的空白。

---

## 7. 一句话总结

> Agent 自进化的本质,是把**学习循环**从"人类标注 → 训练 → 部署"的线性流水,变成 Agent **自己驱动的闭环**。这个闭环的上限取决于奖励信号的质量,下限取决于安全护栏的强度,而它真正的价值——**持续变强而非单点变强**——至今还没有合格的尺子来量。

---

*本文观点仅代表仓库维护者基于文献的判断,欢迎在 [Discussions](https://github.com/CacinieP/agent-self-evolution/discussions) 异议与补充。文中所引论文均可在 [`surveys/papers/`](../surveys/papers/) 找到详细笔记。*
