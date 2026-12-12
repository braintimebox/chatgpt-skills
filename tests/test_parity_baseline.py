import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]

class ParityBaselineTests(unittest.TestCase):
    def test_baseline_fixture_is_complete_and_not_live_evidence(self):
        data = json.loads((ROOT / "tests/fixtures/parity_v323.json").read_text(encoding="utf-8"))
        self.assertEqual(len(data["cases"]), 28)
        self.assertEqual(len({case["id"] for case in data["cases"]}), 28)
        self.assertEqual(data["status"], "NOT_RUN")

    def test_x_route_contract(self):
        source = (ROOT / "2010_SKILL_SOURCE_CAPTURE.md").read_text(encoding="utf-8")
        section = source.split("### Public X/Twitter status capture", 1)[1].split("## 4.", 1)[0]
        for requirement in ("api.fxtwitter.com/2/status/{status_id}", "up to one credit",
                            "Free-only overrides", "Do not add metered operations or automatic paid repeats",
                            "verify exact post ID", "actual credit receipt"):
            self.assertIn(requirement, section)

if __name__ == "__main__":
    unittest.main()
