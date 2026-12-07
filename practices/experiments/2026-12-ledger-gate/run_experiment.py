#!/usr/bin/env python3
"""
准入闸门值不值?—— 用合成候选经验做一次可复现的对照实验。

背景(见 docs/SURVEY.md §6.3 / §6.4):
    2026 年的证据表明"把经验加进记忆/技能"本身不保证变强:
    多数候选几乎不改变决策,一部分还是有害的(2611.10382),
    所以真正的差别在**准入机制**。

实验设计(全合成,不涉及任何外部模型):
    * 生成 N 个候选经验,每个带一个"真实效应" true_delta:
        良性候选 ~ N(+0.08, 0.06);有害候选 ~ N(-0.02, 0.08);良性比例 P_GOOD
      注意:真实效应**观测者不可见**,只能通过探针估计。
    * 探针:在同一批样本上测 baseline 与 patched,单样本噪声 sigma=0.10,
      用 n 个样本求均值 -> 观测 delta 带估计噪声 sigma*sqrt(2/n)。
    * 三种策略:
        accept_all     全部接收(等价于"经验多了自然变强")
        positive_only  只要求观测 delta > 0(常见启发式)
        gated          paired probe + 阈值 0.05 + 最小样本 8(本仓库 snippet 的判据)
    * 指标:
        precision  接收集合里"良性"的比例(越高说明越少把有害经验上线)
        gain       接收集合的真实效应均值(越高说明上线后越强)
        n_accept   接收数量(反映召回/成本)

运行:
    python run_experiment.py            # 20 个随机种子,打印汇总
    python run_experiment.py --seeds 50 --candidates 400
"""

from __future__ import annotations

import argparse
import random
import statistics

SIGMA = 0.10          # 单样本探针噪声
P_GOOD = 0.40         # 候选里良性比例(经验通常多数无害但也多数无用)
N_SAMPLES = 16        # 每次探针的样本量
GATE_DELTA = 0.05     # 准入阈值(与 snippet 默认一致)
GATE_MIN_N = 8        # 最小样本量


def make_candidates(rng: random.Random, n: int) -> list[tuple[float, bool]]:
    out = []
    for _ in range(n):
        good = rng.random() < P_GOOD
        delta = rng.gauss(0.08, 0.06) if good else rng.gauss(-0.02, 0.08)
        out.append((delta, good))
    return out


def observe(rng: random.Random, true_delta: float, n: int = N_SAMPLES) -> float:
    """探针观测值 = 真实效应 + 均值噪声。"""
    return true_delta + rng.gauss(0.0, SIGMA * (2.0 / n) ** 0.5)


def run_once(seed: int, n_candidates: int) -> dict[str, dict[str, float]]:
    rng = random.Random(seed)
    cands = make_candidates(rng, n_candidates)
    rows = [(true, good, observe(rng, true)) for true, good in cands]

    strategies = {
        "accept_all": lambda obs: True,
        "positive_only": lambda obs: obs > 0.0,
        "gated": lambda obs: obs >= GATE_DELTA,
    }

    out: dict[str, dict[str, float]] = {}
    for name, keep in strategies.items():
        accepted = [(t, g) for t, g, o in rows if keep(o) and N_SAMPLES >= GATE_MIN_N]
        n_acc = len(accepted)
        if n_acc == 0:
            out[name] = {"precision": 0.0, "gain": 0.0, "n_accept": 0.0}
            continue
        out[name] = {
            "precision": sum(1 for _, g in accepted if g) / n_acc,
            "gain": statistics.fmean(t for t, _ in accepted),
            "n_accept": float(n_acc),
        }
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--seeds", type=int, default=20)
    ap.add_argument("--candidates", type=int, default=200)
    args = ap.parse_args()

    per_seed = [run_once(s, args.candidates) for s in range(args.seeds)]
    names = ["accept_all", "positive_only", "gated"]

    print(f"# 合成实验:{args.candidates} 候选 × {args.seeds} 种子 "
          f"(sigma={SIGMA}, P_GOOD={P_GOOD}, n={N_SAMPLES})")
    print(f"{'strategy':14s} {'precision':>10s} {'gain':>9s} {'n_accept':>9s}")
    for name in names:
        p = statistics.fmean(r[name]["precision"] for r in per_seed)
        g = statistics.fmean(r[name]["gain"] for r in per_seed)
        c = statistics.fmean(r[name]["n_accept"] for r in per_seed)
        print(f"{name:14s} {p:10.3f} {g:9.4f} {c:9.1f}")

    gate = statistics.fmean(r["gated"]["gain"] for r in per_seed)
    base = statistics.fmean(r["accept_all"]["gain"] for r in per_seed)
    gp = statistics.fmean(r["gated"]["precision"] for r in per_seed)
    bp = statistics.fmean(r["accept_all"]["precision"] for r in per_seed)
    print("\n# 结论(合成设定内成立,不代表真实任务)")
    print(f"  准入闸门把\"上线后的平均真实增益\"从 {base:+.4f} 提到 {gate:+.4f}")
    print(f"  接收集合良性率 {bp:.2f} -> {gp:.2f};代价是接收数量下降(召回换精度)")
    print("  对应论文:2611.10382(反事实准入) / 2611.32390(别学错对象) / 2610.25119(证据量)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
