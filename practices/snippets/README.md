# 🧩 Snippets — 可直接抄走的工程片段

放"小到能读一遍、大到能省一周"的东西:prompt、评测脚本、审计组件。
每个片段必须**自带 selftest**,CI 会跑 `scripts/test_snippets.py` 与 `--selftest`。

## 📦 已有片段

### 1. `experience_ledger.py` — 自修改审计账本

自进化最容易被忽略的一环:**变更留痕 + 准入 + 回滚**。Reflexion/Voyager/EvoSkill 都会把经验固化成记忆或技能,一旦固化,就必须能回答三个问题:

1. 这条经验**凭什么**进来?(独立证据,而不是"看起来合理")
2. 它现在**还成立**吗?(上线后证据持续累积,可靠性下降要复审)
3. 出问题**怎么退**?(按 version 回滚到任意时点的生效集合)

```bash
python experience_ledger.py --selftest            # 6 组断言,CI 会跑
python experience_ledger.py --demo                # 提案→验证→退役 全流程
python experience_ledger.py --show ledger.jsonl   # 查看当前生效集合与可靠性
```

API 只有 6 个动作,可嵌进任何 Agent 循环:

```python
from experience_ledger import Ledger

led = Ledger("ledger.jsonl")
cid = led.propose("skill", "遇验证码切换语音通道", "3 条失败轨迹均卡在验证码")
led.verify(cid, baseline=0.40, patched=0.62, n=24)   # 配对探针准入(阈值 0.05 / 样本 8)
led.record_outcome(cid, win=False)                    # 上线后累积证据
led.retire(cid, "验证码机制改版")                      # 失效退出
led.snapshot()                                        # 版本号 + 生效集合
led.replay(12)                                        # 回滚视图:version<=12 的生效集合
```

**设计取舍(重要)**:

- **只追加 JSONL**:每次状态变更写一条新记录,旧记录不删 → 天然可 `git diff`、可审计、可追责。
- **可靠性用 Laplace 平滑**:`(wins+1)/(trials+2)`,证据少时接近 0.5(保守),避免"试了 1 次成功就永久生效"。
- **准入是配对实验,不是自评**:自评给分属于 [2611.39847](../../surveys/papers/2026-memory-evolution-failure-modes) 证明会失效的那类反馈;必须用与 Agent 无关的探针。
- **故意不做**:跨进程锁、并发写、加密、分布式。这一段要在你自己的存储上重做,别拿 demo 上生产。

**对应论文**:[Locally Verified Memory](../../surveys/papers/2026-locally-verified-memory)(反事实准入)、[Memory as Belief](../../surveys/papers/2026-memory-as-belief)(证据量→信任度)、[Skill Misevolution](../../surveys/papers/2026-skill-misevolution)(需要能逐条删除技能)、[Privacy in Self-Evolving Agents](../../surveys/papers/2026-privacy-self-evolving)(撤回与"已忘记"的差别)。

**量化效果**:见 [`practices/experiments/2026-12-ledger-gate`](../experiments/2026-12-ledger-gate) —— 同一准入判据在合成设定下把上线后的真实增益从 +0.020 提到 +0.098。

## ➕ 如何补充片段

1. 单文件、标准库优先,零第三方依赖;
2. 必须支持 `--selftest`;
3. 在 `scripts/test_snippets.py` 里加一条断言(或让 selftest 覆盖);
4. 在本文件加一节:解决什么问题 / 怎么用 / 设计取舍 / 对应哪篇论文。
