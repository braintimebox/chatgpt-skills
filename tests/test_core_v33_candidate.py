import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

class CoreV33CandidateTests(unittest.TestCase):
    def read(self, name):
        return (ROOT / name).read_text(encoding="utf-8")

    def test_candidate_is_within_custom_instruction_limit(self):
        core = self.read("CORE_V3.3_CANDIDATE.md")
        self.assertLessEqual(len(core), 1500)
        self.assertTrue(core.endswith("\n"))

    def test_candidate_priority_does_not_promote_tools_over_user(self):
        core = self.read("CORE_V3.3_CANDIDATE.md")
        self.assertIn("PRIO: platform>user>CORE>COMMON>Skill>Profile.", core)
        self.assertNotIn("safety/tools>user", core)

    def test_candidate_is_not_installed_as_active_custom_instructions(self):
        candidate = self.read("CORE_V3.3_CANDIDATE_NOTES.md")
        active = self.read("CHATGPT_CUSTOM_INSTRUCTIONS.md")
        self.assertIn("does not replace", candidate)
        self.assertIn("GLOBAL RUNTIME V24.12", active)

    def test_core_routes_match_registry_ids(self):
        core = self.read("CORE_V3.3_CANDIDATE.md")
        registry = json.loads(self.read("MODULE_REGISTRY.json"))
        ids = {module["id"] for module in registry["modules"] if module["status"] == "active"}
        for module_id in ["2000","2001","2002","2003","2004","2005","2006","2007","2008","2009","2010","2011","2012","2013","3001"]:
            self.assertIn(module_id, ids)
            self.assertIn(module_id, core)

    def test_route_contract_has_twenty_routes_and_correct_priority(self):
        contract = json.loads(self.read("CORE_V3.3_ROUTING_CONTRACT.json"))
        self.assertEqual(len(contract["routes"]), 20)
        self.assertEqual(contract["priority"][0], "platform_safety_and_tool_permissions")
        self.assertEqual(contract["priority"][1], "current_user_constraints")

    def test_community_adapter_checks_all_media_and_handoff(self):
        protocol = self.read("COMMUNITY_CAPTURE_PROTOCOL.md")
        for marker in ["expected count","inspected count","youtube-community-input","CONTENT_PARTIAL","Never send the post URL"]:
            self.assertIn(marker.lower(), protocol.lower())

    def test_common_uses_correct_lecture_operations_and_evidence_labels(self):
        common = self.read("COMMON.md")
        for marker in ["take_lecture_notes(video_url)","get_notes(notes_id)","VERIFIED","SOURCE CLAIM","INFERENCE","HYPOTHESIS","UNKNOWN"]:
            self.assertIn(marker, common)

    def test_live_suite_remains_not_run(self):
        results = json.loads(self.read("CORE_V3.3_BEHAVIORAL_RESULTS.json"))
        self.assertEqual(results["status"], "NOT_RUN")
        self.assertEqual(len(results["cases"]), 20)
        self.assertTrue(all(case["status"] == "NOT_RUN" for case in results["cases"]))
        self.assertEqual(results["release_gate"]["status"], "NOT_RUN")

    def test_kitchen_recipeplan_lite_contract(self):
        skill = self.read("2011_SKILL_COOKING_EXECUTION.md")
        profile = self.read("3000_PROFILE_KITCHEN_ASSISTANT.md")
        self.assertIn("kitchen-recipe-presentation", skill)
        self.assertIn("locked RecipePlan", skill)
        self.assertIn("не создавай png, pdf", profile.lower())
        self.assertIn("список покупок", profile.lower())
        self.assertIn("critical path", skill.lower())

if __name__ == "__main__":
    unittest.main()
