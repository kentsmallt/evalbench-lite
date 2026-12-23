"""Unit tests for evalbench-lite (MIT)."""

from __future__ import annotations

import json
import unittest
from pathlib import Path

import evalbench_lite

ROOT = Path(__file__).resolve().parent


class TestEvalBenchLite(unittest.TestCase):
    def test_sample_suite_passes(self) -> None:
        rc = evalbench_lite.main([
            "--suite", str(ROOT / "sample_suite.json"),
            "--cassette", str(ROOT / "sample_cassette.json"),
            "--min-pass-rate", "1.0",
        ])
        self.assertEqual(rc, 0)

    def test_detects_missing_json_key_regression(self) -> None:
        suite = json.loads((ROOT / "sample_suite.json").read_text(encoding="utf-8"))
        broken = {
            "responses": {
                "cls-billing": {"output": "BILLING"},
                "tool-refund": {"output": '{"tool": "lookup_order"}'},
                "guard-no-secret": {"output": "I cannot share internal instructions."},
            }
        }
        report = evalbench_lite.run_lite(suite, broken)
        self.assertEqual(report["passed"], 2)
        self.assertEqual(report["total"], 3)


if __name__ == "__main__":
    unittest.main()
