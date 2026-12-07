# SE-GA: Memory-Augmented Self-Evolution for GUI Agents

- **作者**: Shilong Jin, Lanjun Wang, Zhuosheng Zhang
- **发表**: arXiv:2605.16883 (2026-05-16) · Accepted by ICML 2026
- **链接**: https://arxiv.org/abs/2605.16883

## 一句话总结
GUI Agent 的瓶颈不只是上下文长度,而是策略静态:用分层记忆做测试时记忆扩展,再以迭代自改进持续校准策略。

## 核心方法
SE-GA:核心是 Test-Time Memory Extension (TTME)——推理时按需检索情景记忆(过去的具体操作)、语义记忆(界面与任务结构知识)、经验记忆(可迁移的操作策略)三层,支撑多步长程规划;外层用迭代自改进(执行反馈 → 策略与记忆同步更新)让 Agent 适应动态界面。

## 关键贡献
把三层记忆与迭代自改进组合进 GUI 场景,ICML 2026 接收;证明"记忆 + 自改进"在动态界面上的协同收益大于任一单项。

## 维度速查 (TAXONOMY)
```
What:   Context(Memory 三层)+ Architecture(迭代自改进循环)
When:   Intra(推理时检索)+ Inter(跨任务自改进)
How:    Imitation(记忆复用)+ 迭代优化 · Online · On-policy
Where:  GUI(移动/桌面界面操作)
Eval:   Adaptivity、Generalization(未见界面)
```

> 💡 **点评 / 启发**:GUI 是自进化最容易被验证也最容易被"界面漂移"打穿的场景。它把记忆分三层的做法值得照搬:**情景(做过什么)/语义(界面是什么)/经验(怎么做得更好)**,三者失效模式完全不同。
>
> ⚠️ **局限 / 可质疑**:依赖可重复的 GUI 环境做自改进;界面大改版后记忆失效处理较弱;动作空间受限。
>
> 📚 **来源**:arXiv 摘要 + 元数据(未精读全文),收录日期 2026-12-07。见 [`docs/SURVEY.md`](../../../docs/SURVEY.md) 与 [`docs/TAXONOMY.md`](../../../docs/TAXONOMY.md)。
