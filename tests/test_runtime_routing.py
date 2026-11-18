import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

class RuntimeRoutingRegressionTests(unittest.TestCase):
    def read(self, name):
        return (ROOT / name).read_text(encoding="utf-8")

    def test_custom_instructions_bootstrap_canonical_index_first(self):
        ci = self.read("CHATGPT_CUSTOM_INSTRUCTIONS.md")
        self.assertIn("https://github.com/braintimebox/chatgpt-skills", ci)
        self.assertIn("fetch 00_LINKS.md first", ci)
        self.assertLess(ci.index("00_LINKS.md first"), ci.index("matching Skill"))

    def test_substantive_matching_skills_are_auto_applied(self):
        ci = self.read("CHATGPT_CUSTOM_INSTRUCTIONS.md")
        links = self.read("00_LINKS.md")
        self.assertIn("Auto-apply matching Skills", ci)
        self.assertIn("default procedures for substantive tasks", links)
        self.assertIn("not opt-in reference material", links)

    def test_intent_and_skill_routing_precede_source_capture(self):
        config = self.read("1000_SYSTEM_CONFIG.md")
        workflow = self.read("4000_WORKFLOWS.md")
        capture = self.read("2010_SKILL_SOURCE_CAPTURE.md")
        self.assertIn("## INTENT-FIRST ROUTING", config)
        self.assertNotIn("## SOURCE-FIRST GATE", config)
        self.assertLess(workflow.index("INTENT"), workflow.index("SOURCE (if needed)"))
        self.assertIn("Resolve the requested deliverable", capture)
        self.assertIn("capture does not replace downstream Skill routing", capture)

    def test_source_capture_is_conditional_and_hands_off(self):
        config = self.read("1000_SYSTEM_CONFIG.md")
        links = self.read("00_LINKS.md")
        runtime = self.read("GITHUB_RUNTIME.md")
        self.assertIn("only when source contents are needed", config)
        self.assertIn("conditional retrieval stage after intent/Skill routing", links)
        self.assertIn("retrieval stage only when the task requires source contents", runtime)

    def test_ledger_is_proportional_not_for_every_routine_task(self):
        config = self.read("1000_SYSTEM_CONFIG.md")
        runtime = self.read("GITHUB_RUNTIME.md")
        self.assertIn("For multi-step, high-risk, repository or explicitly audited work", config)
        self.assertIn("routine single-stage work", runtime)

    def test_ci_runs_on_patch_and_release_branch_pushes(self):
        ci = self.read(".github/workflows/ci.yml")
        self.assertIn("'patch/**'", ci)
        self.assertIn("'release/**'", ci)

if __name__ == "__main__":
    unittest.main()
