# 🧰 Resources — 清单、仓库、可视化

> 只收录**能点开、维护中**的资源。链接核验日期:2026-12-07。

## 1. 论文清单(Awesome Lists)

| 资源 | 内容 | 与本仓库的关系 |
|---|---|---|
| [EvoAgentX/Awesome-Self-Evolving-Agents](https://github.com/EvoAgentX/Awesome-Self-Evolving-Agents) | 《A Comprehensive Survey of Self-Evolving AI Agents》配套清单 | 该综述的"反馈闭环四组件"被本仓库 [TAXONOMY §1.5](../docs/TAXONOMY.md) 采用 |
| [CharlesQ9/Self-Evolving-Agents](https://github.com/CharlesQ9/Self-Evolving-Agents) | 《A Survey of Self-Evolving Agents》(arXiv:2507.21046) 配套清单 | 本仓库四维骨架(What/When/How/Where)来源 |
| [XMUDeepLIT/Awesome-Self-Evolving-Agents](https://github.com/XMUDeepLIT/Awesome-Self-Evolving-Agents) | 论文/基准清单(偏评测) | 与 [`benchmarks/`](../benchmarks/README.md) 互补 |
| [LuckyGirl-XU/Awesome-Agent-Dynamic-Graphs](https://github.com/LuckyGirl-XU/Awesome-Agent-Dynamic-Graphs) | 动态图视角的自进化清单 | [动态图综述](../surveys/papers/2026-dynamic-graph-survey)配套,看"结构如何变" |

## 2. 关键开源实现

| 项目 | 说明 |
|---|---|
| [jennyzzt/dgm](https://github.com/jennyzzt/dgm) | Darwin Gödel Machine 官方实现(自我改写代码 + 开放式进化),**只在沙箱里跑** |
| [MaoPopovich/SafeEvolve](https://github.com/MaoPopovich/SafeEvolve) | [SafeEvolve](../surveys/papers/2026-safe-evolve) 的 harness-policy 协同安全对齐实现 |
| 本仓库 [`practices/prototypes/`](../practices/prototypes) | 4 个最小原型:Self-Refine / Reflexion / Voyager 技能库 / A-MEM,均可 `--selftest` |
| 本仓库 [`practices/snippets/experience_ledger.py`](../practices/snippets/experience_ledger.py) | 自修改审计账本:准入闸门 + 版本回滚,标准库实现 |

## 3. 工程实践文章(附"该抄什么")

见 [`surveys/articles/`](../surveys/articles/README.md)。已收录:

- Anthropic《Building effective agents》—— 先用工作流、别急着上自主 Agent;"evaluator-optimizer" 就是生产版 Self-Refine
- Anthropic《Effective context engineering for AI agents》—— 上下文是有限资源,JIT 检索 + 压缩 + 子 Agent
- Anthropic《Equipping agents for the real world with Agent Skills》—— 技能=文件夹 + `SKILL.md`,渐进披露;这与 2026 年"技能库进化"论文直接对得上
- Sakana《Darwin Gödel Machine》项目页 —— 自改写的公开演示与安全讨论

## 4. 可视化 / 图谱

| 资源 | 用途 |
|---|---|
| [Star History](https://star-history.com/#CacinieP/agent-self-evolution&Date) | 本仓库增长趋势 |
| [Papers Index](../surveys/papers/README.md) | 按支柱的可检索表格(替代图) |

> 说明:本页不放视频/播客,除非有稳定的公开链接与文字稿 —— 无法核验的内容不收录(与 CI 外链检查一致)。
