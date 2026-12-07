# Self-Evolve Safely: Quantifying and Mitigating Misevolution in Multimodal Agents with Uncertainty and Intent

- **作者**: Tarık Ege Bilsel, Ekin Şahin, Ender Enes Tan, Ece Elcin Oztekin et al.(共 7 人)
- **发表**: arXiv:2612.02376 (2026-12-01) · 55 pages
- **链接**: https://arxiv.org/abs/2612.02376

## 一句话总结
多模态 Agent 也会误进化,且危害横跨安全、鲁棒、公平、隐私、真实性五个维度;本文给出检测与缓解的不确定性+意图方案。

## 核心方法
先界定多模态场景下的 misevolution 度量(五个可信维度上的跨轮漂移);再提出以"不确定性估计 + 意图一致性"为核心的检测器:当进化带来的行为改变无法被意图解释、且模型自身置信度低时,判定为疑似误进化并阻断更新;配套缓解策略(回滚、隔离、重校准)。

## 关键贡献
把误进化检测从单模态/单维度扩展到五维可信度量;给出可在更新前执行的拦截机制,而非事后评测。

## 维度速查 (TAXONOMY)
```
What:   Context/Multimodal(经验更新)+ 安全
When:   Inter-test-time(更新前拦截)
How:    Reward-free 检测(不确定性/意图一致性)+ 门控
Where:  Multimodal agents
Eval:   Safety(五维:安全/鲁棒/公平/隐私/真实性)
```

> 💡 **点评 / 启发**:与 2602.03224(TAME 记忆层)互补:一个管记忆,一个管多模态更新。**"更新前拦截"比"更新后评测"实用得多**,这条思路可以直接抄进 CI:每次自进化改动跑意图一致性检查。
>
> ⚠️ **局限 / 可质疑**:55 页,指标繁多,落地需裁剪;意图一致性的判定本身依赖模型,存在被绕过的可能。
>
> 📚 **来源**:arXiv 摘要 + 元数据(未精读全文),收录日期 2026-12-07。见 [`docs/SURVEY.md`](../../../docs/SURVEY.md) 与 [`docs/TAXONOMY.md`](../../../docs/TAXONOMY.md)。
