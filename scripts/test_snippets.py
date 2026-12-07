#!/usr/bin/env python3
"""Regression tests for practices/snippets/*.

约定:每个片段都支持 `--selftest`;这里额外做结构级断言,
避免"selftest 通过但接口被改坏"的情况。
"""

from __future__ import annotations

import importlib.util
import pathlib
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
SNIPPETS = ROOT / "practices" / "snippets"


def load(name: str, relative: str):
    path = ROOT / relative
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"无法加载: {path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


ledger = load("snippet_experience_ledger", "practices/snippets/experience_ledger.py")


class SnippetLayoutTests(unittest.TestCase):
    def test_every_snippet_has_selftest(self):
        """每个片段脚本都必须能被 --selftest 跑通(退出码 0)。"""
        scripts = sorted(p for p in SNIPPETS.glob("*.py"))
        self.assertTrue(scripts, "practices/snippets 下没有片段脚本")
        for script in scripts:
            with self.subTest(script=script.name):
                proc = subprocess.run(
                    [sys.executable, str(script), "--selftest"],
                    capture_output=True, text=True, timeout=120,
                )
                self.assertEqual(proc.returncode, 0, proc.stderr or proc.stdout)


class LedgerGateTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.path = pathlib.Path(self.tmp.name) / "ledger.jsonl"
        self.led = ledger.Ledger(self.path)

    def tearDown(self):
        self.tmp.cleanup()

    def test_rejects_thin_evidence(self):
        """样本量不足时必须拒绝,即使观测增益很大。"""
        cid = self.led.propose("skill", "可疑经验", "n=1")
        self.assertFalse(self.led.verify(cid, baseline=0.1, patched=0.9, n=1))
        self.assertEqual(self.led.active(), [])

    def test_accepts_above_threshold(self):
        cid = self.led.propose("memory", "有效经验", "配对探针")
        self.assertTrue(self.led.verify(cid, baseline=0.5, patched=0.6, n=16))
        self.assertEqual([e.id for e in self.led.active("memory")], [cid])

    def test_append_only_and_reload(self):
        """账本是只追加的:重载后事件数一致,且能回滚到历史版本。"""
        cid = self.led.propose("prompt", "a", "r")
        self.led.verify(cid, baseline=0.4, patched=0.5, n=10)
        v = self.led.version
        self.led.retire(cid, "过时")
        reloaded = ledger.Ledger(self.path)
        self.assertEqual(reloaded.version, self.led.version)
        self.assertEqual([e.id for e in reloaded.replay(v)], [cid])
        self.assertEqual(reloaded.active(), [])

    def test_reliability_drops_with_failures(self):
        cid = self.led.propose("harness", "b", "r")
        self.led.verify(cid, baseline=0.4, patched=0.6, n=12)
        for _ in range(10):
            self.led.record_outcome(cid, win=False)
        self.assertLess(self.led.active("harness")[0].reliability(), 0.4)
        self.assertEqual([e.id for e in self.led.low_confidence()], [cid])

    def test_replay_rejects_out_of_range(self):
        with self.assertRaises(ValueError):
            self.led.replay(1)


if __name__ == "__main__":
    unittest.main()
