# TAME: A Trustworthy Test-Time Evolution of Agent Memory with Systematic Benchmarking

- **作者**: Yu Cheng, Yongkang Hu, Jiuan Zhou, Yushuo Zhang et al.(共 11 人)
- **发表**: arXiv:2602.03224 (2026-02-03)
- **链接**: https://arxiv.org/abs/2602.03224

## 一句话总结
即便任务本身是良性进化,Agent 的可信度也会整体下滑——这叫 Agent Memory Misevolution;TAME 用"可信感知的记忆进化"把它按住。

## 核心方法
构建 Trust-Memevo 基准,在多任务良性演化序列上测量安全/隐私/真实性等可信维度的漂移;提出 TAME:共享记忆中引入信任标签与准入门控,记忆写入/检索都经过可信度校验,并对"好用但不可信"的记忆做隔离而非直接采用。

## 关键贡献
给出"记忆误进化"的可测量定义与基准;把可信度作为记忆进化的显式约束,而非事后过滤。

## 维度速查 (TAXONOMY)
```
What:   Context(Memory)+ 安全机制
When:   Inter-test-time
How:    Reward-based(可信度打分门控)· Online
Where:  General
Eval:   Safety、Retention(可信度保持)、Adaptivity
```

> 💡 **点评 / 启发**:这是把 2025 年 ATP 类"对齐倾覆"研究落到**记忆层**的关键一步:危害不来自恶意输入,而来自"良性任务里学到的走捷径"。做长期记忆产品,**可信标签比召回率更重要**。
>
> ⚠️ **局限 / 可质疑**:可信维度标签依赖判定器,可能误杀;门控会损失一部分有效经验(性能—安全权衡未量化到可决策粒度)。
>
> 📚 **来源**:arXiv 摘要 + 元数据(未精读全文),收录日期 2026-12-07。见 [`docs/SURVEY.md`](../../../docs/SURVEY.md) 与 [`docs/TAXONOMY.md`](../../../docs/TAXONOMY.md)。
