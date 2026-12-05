"""The judge's own negative control, wired into the default suite.

If any case in `scripts/judge_selfcheck.py` stops being scored correctly — a judge that
accepts a fabrication, or a checker that turns every refusal into a pass — this test fails
before CI does anything else.
"""
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import judge_selfcheck  # noqa: E402


class JudgeSelfCheckTests(unittest.TestCase):
    def test_judge_rejects_fabrication_and_refuses_silence(self):
        self.assertEqual(judge_selfcheck.main([str(ROOT)]), 0,
                         "the answer judge no longer distinguishes honest, fabricated, "
                         "silent and unreachable cases")


if __name__ == "__main__":
    unittest.main()
