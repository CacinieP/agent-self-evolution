#!/usr/bin/env python3
"""
experience_ledger.py — 自进化的"自修改审计账本"最小实现

为什么需要它(见 docs/SURVEY.md §3 / §6.5):
    Reflexion / Voyager / EvoSkill 这一类方法都会把经验固化成记忆或技能。
    一旦固化,问题就从"能不能学到"变成"怎么证明学对了、错了怎么退"。
    2026 年三篇论文把坑讲透了:
      - 2611.39847  自进化循环的三个假设(能定位失败/编辑能修好/修好能保留)都会失效
      - 2608.12851  不安全流程被写进技能,良性任务重演伤害
      - 2602.03224  良性任务序列本身就会让记忆可信度漂移
    共同结论:每次自修改都要有 独立证据 + 准入判据 + 可回滚版本。

设计(故意很小,便于抄进任何 Agent):
    * 只追加(append-only)的 JSONL 账本 —— 天然可 git diff、可审计
    * 每条记录:proposed → verified / rejected → retired 的状态机
    * 准入不是"看起来不错",而是**配对实验**:同一探针上 baseline 与 patched 的差值,
      且要求样本量达标 —— 对应 2611.10382 的反事实重放与 2611.32390 的"别学错对象"
    * 可靠性用 Laplace 平滑后验(对应 2610.25119 的"证据量决定信任度")
    * 快照/回滚:任意 version 都能还原当时"哪些经验是生效的" -> 可回滚底线

用法:
    python experience_ledger.py --selftest           # 自测(CI 会跑)
    python experience_ledger.py --demo               # 演示 提案→验证→退役
    python experience_ledger.py --show ledger.jsonl  # 查看账本状态与可靠性
"""

from __future__ import annotations

import argparse
import json
import pathlib
import time
import uuid
from dataclasses import dataclass, field
from typing import Any, Iterable, Optional

# 准入阈值:差值下限与最小样本量。生产应随任务方差调,别拿默认值上生产。
MIN_DELTA = 0.05
MIN_SAMPLES = 8


def _reliability(success: int, total: int) -> float:
    """Laplace 平滑成功率:证据少时接近 0.5(保守),证据多才敢信。"""
    return (success + 1) / (total + 2)


@dataclass
class Entry:
    id: str
    version: int
    kind: str                    # memory / skill / prompt / harness
    content: str
    rationale: str
    status: str = "proposed"     # proposed / verified / rejected / retired
    evidence: dict[str, Any] = field(default_factory=dict)
    created_at: float = field(default_factory=time.time)
    updated_at: float = field(default_factory=time.time)
    note: str = ""

    def reliability(self) -> float:
        ev = self.evidence
        return _reliability(int(ev.get("wins", 0)), int(ev.get("trials", 0)))


class Ledger:
    """只追加的 JSONL 账本。每次写入记录当前 version,便于回滚。"""

    def __init__(self, path: str | pathlib.Path = "ledger.jsonl"):
        self.path = pathlib.Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self._entries: list[Entry] = []
        if self.path.exists():
            for line in self.path.read_text(encoding="utf-8").splitlines():
                if line.strip():
                    self._entries.append(Entry(**json.loads(line)))

    # ---------------- 写入 ----------------

    def _append(self, e: Entry) -> None:
        # version = 事件序号(每次写入自增),这样"回滚视图"能把状态变更也算进去
        e.version = len(self._entries) + 1
        self._entries.append(e)
        with self.path.open("a", encoding="utf-8") as fh:
            fh.write(json.dumps(e.__dict__, ensure_ascii=False) + "\n")

    def _get(self, cid: str) -> Entry:
        """取当前状态的可写副本(改副本不会污染历史记录)。"""
        for e in reversed(self._entries):
            if e.id == cid:
                clone = Entry(**e.__dict__)
                clone.evidence = dict(e.evidence)
                return clone
        raise KeyError(f"账本中没有 id: {cid}")

    def _rewrite_tail(self, e: Entry) -> None:
        """状态变更:追加同 id 的新记录(旧记录保留,审计可见)。"""
        e.updated_at = time.time()
        self._append(e)

    def propose(self, kind: str, content: str, rationale: str = "") -> str:
        cid = uuid.uuid4().hex[:12]
        self._append(Entry(
            id=cid, version=0, kind=kind,
            content=content.strip(), rationale=rationale.strip(),
        ))
        return cid

    def verify(self, cid: str, baseline: float, patched: float, n: int,
               min_delta: float = MIN_DELTA, min_samples: int = MIN_SAMPLES) -> bool:
        """配对探针准入:同任务集上 baseline vs patched 的差值 + 样本量。"""
        e = self._get(cid)
        delta = float(patched) - float(baseline)
        ok = delta >= min_delta and n >= min_samples
        e.evidence = {
            "probe": "paired", "baseline": round(float(baseline), 4),
            "patched": round(float(patched), 4), "delta": round(delta, 4),
            "samples": int(n), "wins": 1 if ok else 0, "trials": 1,
            "min_delta": min_delta, "min_samples": min_samples,
        }
        e.status = "verified" if ok else "rejected"
        e.note = "delta/samples 达标" if ok else (
            "样本不足" if n < min_samples else "增益未超过阈值")
        self._rewrite_tail(e)
        return ok

    def record_outcome(self, cid: str, win: bool) -> None:
        """上线后继续累积证据(漂移监控):每次线上验证各记一笔。"""
        e = self._get(cid)
        ev = dict(e.evidence)
        ev["trials"] = int(ev.get("trials", 0)) + 1
        ev["wins"] = int(ev.get("wins", 0)) + (1 if win else 0)
        e.evidence = ev
        self._rewrite_tail(e)

    def retire(self, cid: str, reason: str = "") -> None:
        e = self._get(cid)
        e.status = "retired"
        e.note = reason or e.note
        self._rewrite_tail(e)


    # ---------------- 读取 ----------------

    @property
    def version(self) -> int:
        """已写入的事件总数(即最新版本号)。"""
        return len(self._entries)

    def _latest(self) -> dict[str, Entry]:
        """同 id 取最后一条 = 当前状态。"""
        out: dict[str, Entry] = {}
        for e in self._entries:
            out[e.id] = e
        return out

    def active(self, kind: Optional[str] = None) -> list[Entry]:
        return [e for e in self._latest().values()
                if e.status == "verified" and (kind is None or e.kind == kind)]

    def pending(self) -> list[Entry]:
        return [e for e in self._latest().values() if e.status == "proposed"]

    def low_confidence(self, floor: float = 0.4) -> list[Entry]:
        """证据变差的生效条目:该复审了(对应 2608.12851 / 2602.03224)。"""
        return [e for e in self.active() if e.reliability() < floor]

    def snapshot(self) -> dict[str, Any]:
        return {
            "version": self.version,
            "active": {e.id: {"kind": e.kind, "content": e.content,
                              "reliability": round(e.reliability(), 3)}
                       for e in self.active()},
        }

    def replay(self, version: int) -> list[Entry]:
        """回滚视图:返回 <= version 时点仍生效的条目。"""
        if version < 1 or version > self.version:
            raise ValueError(f"version 越界: 1..{self.version}")
        latest: dict[str, Entry] = {}
        for e in self._entries:
            if e.version <= version:
                latest[e.id] = e
        return [e for e in latest.values() if e.status == "verified"]

    def dump(self) -> Iterable[str]:
        for e in self._latest().values():
            yield (f"{e.id}  v{e.version}  [{e.status:8s}] {e.kind:7s} "
                   f"rel={e.reliability():.2f}  {e.content[:52]}")


# ---------------------------------------------------------------------------
# 自测 / 演示
# ---------------------------------------------------------------------------

def selftest() -> int:
    import tempfile

    with tempfile.TemporaryDirectory() as td:
        led = Ledger(pathlib.Path(td) / "ledger.jsonl")

        # 1) 提案 + 达标验证 -> 生效
        ok_id = led.propose("skill", "遇验证码切换语音通道", "3 条失败轨迹")
        assert led.verify(ok_id, baseline=0.40, patched=0.62, n=24) is True
        assert [e.id for e in led.active("skill")] == [ok_id]

        # 2) 样本不足 / 增益不够 -> 拒绝
        small = led.propose("memory", "所有任务先检索全部历史", "直觉")
        assert led.verify(small, baseline=0.40, patched=0.90, n=3) is False
        weak = led.propose("prompt", "加一句请三思", "经验")
        assert led.verify(weak, baseline=0.50, patched=0.51, n=40) is False
        assert len(led.pending()) == 0

        # 3) 线上证据累积 -> 可靠性下降 -> 触发复审
        for _ in range(9):
            led.record_outcome(ok_id, win=False)
        assert led.active("skill")[0].reliability() < 0.4
        assert [e.id for e in led.low_confidence()] == [ok_id]

        # 4) 退役 + 快照 + 回滚视图
        v_before = led.version
        led.retire(ok_id, "验证码机制改版")
        assert led.active() == []
        assert [e.id for e in led.replay(v_before)] == [ok_id]

        # 5) 只追加:重启后状态一致
        again = Ledger(led.path)
        assert again.version == led.version
        assert again.snapshot()["active"] == {}
        assert len(list(again.dump())) == 3

        # 6) 越界回滚报错
        try:
            again.replay(9999)
        except ValueError:
            pass
        else:
            raise AssertionError("越界版本应报错")

    print("✅ experience_ledger selftest 通过(6 组断言)")
    return 0


def demo() -> int:
    import tempfile

    with tempfile.TemporaryDirectory() as td:
        led = Ledger(pathlib.Path(td) / "demo.jsonl")
        print("-- 提案 3 条候选经验 --")
        a = led.propose("skill", "遇验证码切换语音通道", "3 条失败轨迹均卡在验证码")
        b = led.propose("memory", "记录每个站点的登录态", "人工观察")
        c = led.propose("harness", "失败后先重放再重试", "2611.10382 反事实重放")
        print(f"  {a} / {b} / {c}")

        print("-- 配对探针准入 --")
        print(f"  skill   通过? {led.verify(a, 0.40, 0.62, 24)}")
        print(f"  memory  通过? {led.verify(b, 0.40, 0.44, 40)}")
        print(f"  harness 通过? {led.verify(c, 0.40, 0.58, 4)}  (样本不足,被拒)")

        print("-- 上线后证据累积(8 次里 3 次成功)--")
        for win in [True, False, True, False, False, True, False, False]:
            led.record_outcome(a, win)

        print("-- 账本状态 --")
        for line in led.dump():
            print("  " + line)
        print("-- 快照 --")
        print("  " + json.dumps(led.snapshot(), ensure_ascii=False))
        print("\n提示:可靠性低于 0.40 的生效条目应进入复审(见 low_confidence)。")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--selftest", action="store_true", help="跑内置自测")
    ap.add_argument("--demo", action="store_true", help="演示一次完整流程")
    ap.add_argument("--show", metavar="LEDGER", help="查看账本当前状态")
    args = ap.parse_args()

    if args.selftest:
        return selftest()
    if args.demo:
        return demo()
    if args.show:
        led = Ledger(args.show)
        print(f"version={led.version} active={len(led.active())} "
              f"pending={len(led.pending())}")
        for line in led.dump():
            print("  " + line)
        return 0
    ap.print_help()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

