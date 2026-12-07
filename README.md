# 🧬 Agent Self-Evolution

> 一个公开收集、整理 Agent(智能体)自进化相关**调研与实践**的仓库。
>
> A public repository for collecting and organizing **research and practice** on Agent Self-Evolution.

[![License: MIT + CC BY 4.0](https://img.shields.io/badge/License-MIT%20code%20%2B%20CC%20BY%204.0%20docs-blue)](./LICENSE)
[![Papers](https://img.shields.io/badge/Papers-156-9cf)](./surveys/papers)
[![Prototypes](https://img.shields.io/badge/Prototypes-4%20%2B%201%20snippet-green)](./practices)
[![Last Commit](https://img.shields.io/github/last-commit/CacinieP/agent-self-evolution)](https://github.com/CacinieP/agent-self-evolution/commits/main)
[![Stars](https://img.shields.io/github/stars/CacinieP/agent-self-evolution?style=social)](https://github.com/CacinieP/agent-self-evolution)

本仓库致力于系统性地归档与"Agent 自进化(Self-Evolution)"相关的论文、综述、文章、实验、原型与代码片段,方便研究者与工程师追踪该方向的最新进展,并复现/扩展其中的方法。

## 🧭 快速导航

| 我想要… | 去这里 |
|---|---|
| 看领域全貌 / 分类体系 | 🧭 [`docs/TAXONOMY.md`](docs/TAXONOMY.md)(对齐 2025 综述 What/When/How/Where) |
| 读一篇**带观点**的综述 | 📝 [`docs/SURVEY.md`](docs/SURVEY.md)(基于 156 篇,含 **2026 补编**:哪些 2025 的判断被推翻) |
| 按支柱找论文 | 📚 [`surveys/papers/`](surveys/papers/README.md)(156 篇 + 覆盖体检表) |
| 跑一个自进化原型 | 🧪 [`practices/prototypes/`](practices/prototypes)(Self-Refine / Reflexion / Voyager / A-MEM,均可运行) |
| 抄一个工程组件 | 🧩 [`practices/snippets/`](practices/snippets/README.md)(自修改审计账本:准入 + 回滚) |
| 挑评测基准 | 📊 [`benchmarks/`](benchmarks/README.md)(按目标归类,并标注"测不出什么") |
| 看工程实践文章 | 📰 [`surveys/articles/`](surveys/articles/README.md)(Anthropic / Sakana,附"该抄什么") |
| 了解仓库怎么用 | 📖 [`docs/REPO_GUIDE.md`](docs/REPO_GUIDE.md) |
| 贡献一篇论文 / 一个想法 | 🤝 [`CONTRIBUTING.md`](CONTRIBUTING.md) · [发起讨论](https://github.com/CacinieP/agent-self-evolution/discussions) |

---

## 📖 Why this repo?

大模型驱动的 Agent 正从"被动执行工具调用"走向"主动改进自身"。围绕**自我学习、自我改进、自我对弈、自我反思**等能力的自进化方向正在快速演进,但相关工作分散在顶会、arXiv、技术博客与开源项目中。本仓库希望成为这一方向的:

- 📚 **索引站** — 论文、综述、关键文章一站式检索
- 🧪 **复现场** — 关键方法的可运行原型与实验记录
- 🧭 **路标牌** — 梳理技术脉络、分类体系与开放问题

---

## 🗂️ Repository Structure

```
agent-self-evolution/
├── surveys/              # 调研:论文、综述、文章
│   ├── papers/           #   论文条目(156 篇,核心内容)
│   ├── articles/         #   工程实践文章摘要(含"该抄/别抄")
│   └── notes/            #   个人阅读笔记(欢迎贡献,暂空)
├── practices/            # 实践:实验、原型、片段
│   ├── experiments/      #   正式实验(合成对照 + 可复现脚本 + 原始输出)
│   ├── prototypes/       #   可运行的最小原型(4 个:Self-Refine/Reflexion/Voyager/A-MEM)
│   └── snippets/         #   可直接抄的组件(审计账本:准入闸门 + 回滚)
├── benchmarks/           # 评测基准索引(按目标归类 + 标注"测不出什么")
├── resources/            # 论文清单、关键实现、可视化资源
├── docs/                 # 长文档:技术综述(SURVEY)、分类体系(TAXONOMY)、使用指南
├── scripts/              # 校验脚本(论文模板/原型 selftest/片段回归/链接检查)
└── assets/               # 图片、图表等资源(暂空,欢迎贡献)
```

详细说明见 [`docs/REPO_GUIDE.md`](docs/REPO_GUIDE.md)。

---

## 🚀 Quick Start

1. **浏览**:从 [`surveys/`](surveys) 开始了解领域全貌。
2. **检索**:在仓库内搜索关键词(如 `self-refine`、`self-play`、`skill library`)。
3. **复现**:进入 [`practices/prototypes/`](practices/prototypes) 运行最小原型。
4. **抄工程**:[`practices/snippets/experience_ledger.py`](practices/snippets/experience_ledger.py) 可直接嵌进你的 Agent 循环(准入闸门 + 版本回滚)。
5. **贡献**:欢迎通过 Issue / PR 补充论文、修正笔记、提交复现。详见 [`CONTRIBUTING.md`](CONTRIBUTING.md)。

---

## 📌 Topics Covered

完整分类体系见 [`docs/TAXONOMY.md`](docs/TAXONOMY.md)(对齐 2025 综述 [arXiv:2507.21046](https://arxiv.org/abs/2507.21046))。速览:

**What to Evolve(进化什么)**
- 🧠 模型(Model):Self-Rewarding LM, SCA, TextGrad, RAGEN · **2026**:Evolve to Learn(经验要按梯度对齐筛)、Skill Self-Play
- 📝 上下文(Context):Memory(Mem0, A-MEM, Workflow Memory) · Prompt 优化(DSPy, PromptBreeder, SPO) · **2026**:Memory as Belief(贝叶斯估值)、STRATA(分层经验图)、Mem-∞(记忆进参数)
- 🔧 工具(Tool):Voyager, SkillWeaver, ToolGen · **2026**:EvoSkill / Skill-V / Selm(技能库的发现—验证—治理)
- 🏗 架构(Arch):ADAS, GPTSwarm, Darwin Gödel Machine, AFlow · **2026**:harness 成为一等进化对象(RuHarness / MemRSI / SafeEvolve)
- 🛡 安全(Safety):ATP, Agent-SafetyBench · **2026**:Skill Misevolution(技能固化危害)、Experience Backdoor、TAME(记忆可信漂移)

**When / How / Where to Evolve** — 详见 TAXONOMY 第 2–4 节;2026 新增 [§1.5 harness 支柱](docs/TAXONOMY.md) 与 [§5.3 真实性校验](docs/TAXONOMY.md)

---

## 🤝 Contributing

欢迎贡献!无论是补充一篇新论文、提交一份复现笔记,还是修正一个错别字。

- 报告问题 / 提建议:[Open an Issue](https://github.com/CacinieP/agent-self-evolution/issues/new)
- 提交内容:[Open a PR](https://github.com/CacinieP/agent-self-evolution/compare)
- 具体流程与规范见 [`CONTRIBUTING.md`](CONTRIBUTING.md)

---

## 📄 License(双协议 / Dual License)

本仓库按内容类型采用**双协议**:

| 内容 | 协议 | 文件 |
|---|---|---|
| **代码**(`*.py/js/ts/sh`、脚本、配置) | **MIT License** | [`LICENSE-CODE`](LICENSE-CODE) |
| **文档**(`*.md`、笔记、综述、README、图表) | **CC BY 4.0** | [`LICENSE-DOC`](LICENSE-DOC) |

总览见 [`LICENSE`](LICENSE)。

> 论文 PDF 等第三方材料的版权归原作者所有,本仓库仅用于学习研究目的。

---

## ⭐ Star History

如果这个仓库对你有帮助,欢迎点个 Star 支持一下!⭐

[![Star History Chart](https://api.star-history.com/svg?repos=CacinieP/agent-self-evolution&type=Date)](https://star-history.com/#CacinieP/agent-self-evolution&Date)
