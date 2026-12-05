"""Plan-structure tests: the process logic is a graph, and the graph is checked.

Each case is a fixture with a known defect, so a validator that stops rejecting one of them
fails here rather than in production.
"""
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import check_plan  # noqa: E402

FIXTURES = ROOT / "tests" / "fixtures"


def load(name):
    return json.loads((FIXTURES / name).read_text(encoding="utf-8"))


class PlanStructureTests(unittest.TestCase):
    def test_complete_plan_is_sound(self):
        self.assertEqual(check_plan.validate(load("plan_good.json")), [])

    def test_operation_consuming_unproduced_artifact_is_rejected(self):
        problems = check_plan.validate(load("plan_broken_handoff.json"))
        self.assertTrue(any("no earlier operation produces" in p for p in problems), problems)

    def test_criterion_without_producer_is_rejected(self):
        problems = check_plan.validate(load("plan_uncovered.json"))
        self.assertTrue(any("neither" in p or "no operation produces" in p for p in problems), problems)

    def test_operation_without_verify_is_rejected(self):
        plan = load("plan_good.json")
        plan["operations"][1]["verify"] = "  "
        self.assertTrue(any("no verify step" in p for p in check_plan.validate(plan)))

    def test_duplicate_operation_id_is_rejected(self):
        plan = load("plan_good.json")
        plan["operations"][2]["id"] = plan["operations"][0]["id"]
        self.assertTrue(any("duplicate operation id" in p for p in check_plan.validate(plan)))

    def test_empty_goal_or_criteria_is_rejected(self):
        plan = load("plan_good.json")
        plan["goal"] = ""
        plan["criteria"] = []
        problems = check_plan.validate(plan)
        self.assertTrue(any("goal is empty" in p for p in problems))
        self.assertTrue(any("criteria is empty" in p for p in problems))

    def test_blocked_status_must_match_criterion_requirement(self):
        plan = load("plan_good.json")
        plan["criteria"][3]["requires_status"] = "done"
        self.assertTrue(any("requires its producer" in p for p in check_plan.validate(plan)))


if __name__ == "__main__":
    unittest.main()
