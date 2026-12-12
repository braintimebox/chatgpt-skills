import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LIFECYCLE = "UNDERSTAND → BOOTSTRAP → PLAN → EXECUTE → VERIFY → COMPLETE"

class RuntimeRoutingRegressionTests(unittest.TestCase):
    def read(self, name):
        return (ROOT / name).read_text(encoding="utf-8")

    def test_custom_instructions_bootstrap_core_before_route_map(self):
        ci = self.read("CHATGPT_CUSTOM_INSTRUCTIONS.md")
        self.assertIn("https://github.com/braintimebox/chatgpt-skills", ci)
        self.assertLess(ci.index("1000_SYSTEM_CONFIG.md"), ci.index("00_LINKS.md"))
        self.assertLess(ci.index("00_LINKS.md"), ci.index("matching Skill"))
        self.assertLessEqual(len(ci), 1500)

    def test_one_normative_user_task_lifecycle(self):
        core = self.read("1000_SYSTEM_CONFIG.md")
        self.assertIn(LIFECYCLE, core)
        for path in ["00_LINKS.md","1001_PROJECT_ROUTER.md","4000_WORKFLOWS.md","GITHUB_RUNTIME.md"]:
            self.assertNotIn(LIFECYCLE, self.read(path))
        self.assertIn("sole normative contract", core)

    def test_lifecycle_has_stage_gates_and_stop_conditions(self):
        core = self.read("1000_SYSTEM_CONFIG.md")
        for stage in ["UNDERSTAND","BOOTSTRAP","PLAN","EXECUTE","VERIFY","COMPLETE"]:
            self.assertIn(stage, core)
        for marker in ["Transition:","Stop:","Purpose:","Required actions:"]:
            self.assertIn(marker, core)

    def test_task_outcomes_are_separate_from_module_evidence(self):
        core = self.read("1000_SYSTEM_CONFIG.md")
        for status in ["SUCCESS","PARTIAL","BLOCKED","FAILED","NOT_APPLICABLE"]:
            self.assertIn(status, core)
        for status in ["DISCOVERED","FETCHED","READ","APPLIED","VERIFIED"]:
            self.assertIn(status, core)
        self.assertIn("Task outcome and module application evidence are separate",core)

    def test_context_continuity_preserves_constraints_and_completed_work(self):
        core = self.read("1000_SYSTEM_CONFIG.md").lower()
        self.assertIn("for a continuation, retain the established goal",core)
        self.assertIn("preserve established constraints",core)
        self.assertIn("do not repeat retrieval",core)

    def test_multi_task_orchestration_and_failure_isolation(self):
        core = self.read("1000_SYSTEM_CONFIG.md").lower()
        self.assertIn("decompose compound requests into explicit subtasks",core)
        self.assertIn("independent subtasks in parallel",core)
        self.assertIn("a failure must not cancel unrelated independent subtasks",core)
        self.assertIn("mandatory dependency failure blocks its dependent work",core)

    def test_failure_taxonomy_is_owned_by_core(self):
        core = self.read("1000_SYSTEM_CONFIG.md").lower()
        for failure in ["routing failure","module retrieval failure","dependency failure","tool discovery failure","operation failure","access failure","authorization failure","provider limit","verification failure"]:
            self.assertIn(failure,core)

    def test_component_responsibilities_are_distinct(self):
        core = self.read("1000_SYSTEM_CONFIG.md")
        for component in ["00_LINKS.md","MODULE_REGISTRY.json","Skill","Profile","Reference","Workflow","Tool Adapter","Tool / Connector"]:
            self.assertIn(component,core)
        self.assertIn("Core Runtime makes the routing decision",core)
        self.assertIn("Registry supplies metadata",core)

    def test_registry_is_metadata_only_and_compatibility_is_explicit(self):
        registry = json.loads(self.read("MODULE_REGISTRY.json"))
        self.assertEqual(registry["schema_version"],3)
        self.assertNotIn("skillrun",registry)
        for module in registry["modules"]:
            self.assertNotIn("route_when",module)
            self.assertEqual(module["compatibility"]["status"],"unverified")

    def test_semantic_route_map_is_the_only_route_index(self):
        links = self.read("00_LINKS.md")
        router = self.read("1001_PROJECT_ROUTER.md")
        self.assertIn("Semantic Route Map",links)
        self.assertIn("Compatibility pointer only",router)
        self.assertIn("Do not add independent route rules",router)

    def test_food_photo_domain_route_precedes_generic_capture(self):
        links = self.read("00_LINKS.md")
        self.assertIn("Food photo, including a photo-only message → Profile 3001",links)
        self.assertIn("Generic image/source handling must not supersede it",self.read("5000_EVALUATION_TESTS.md"))

    def test_source_capture_is_conditional_and_youtube_handoff_is_preserved(self):
        links = self.read("00_LINKS.md")
        self.assertIn("source-only input triggers default capture by type",links.lower())
        self.assertIn("A YouTube URL by itself triggers transcript retrieval",links)
        self.assertIn("2010 first",links)
        self.assertIn("2010 → 2003",links)
        self.assertIn("youtube-analysis-input",self.read("2010_SKILL_SOURCE_CAPTURE.md"))

    def test_architect_profile_is_an_overlay_not_a_retriever(self):
        links = self.read("00_LINKS.md").lower()
        profile = self.read("3004_PROFILE_SEMANTIC_BURNING_ARCHITECT.md").lower()
        self.assertIn("cross-source",links)
        self.assertIn("not a retrieval engine",links)
        self.assertIn("не заменяет получение источников",profile)

    def test_tool_and_module_routing_are_independent(self):
        core = self.read("1000_SYSTEM_CONFIG.md").lower()
        reminder = self.read("docs/ARCHITECTURE_REMINDER.md").lower()
        self.assertIn("tool routing and module routing are independent",core)
        self.assertIn("a skill is a method",reminder)
        self.assertIn("tools do not grant permissions",core)

    def test_execution_plan_contract_covers_fit_gaps_and_verification(self):
        core = self.read("1000_SYSTEM_CONFIG.md")
        for phrase in ["Substantive execution plan contract","Outcome and acceptance","Method and context","Operation fit","Sequence","Gaps and recovery","Verification","Keep this plan internal and proportional"]:
            self.assertIn(phrase,core)

    def test_repository_change_lifecycle_is_separate_from_runtime(self):
        core = self.read("1000_SYSTEM_CONFIG.md")
        change = self.read("1002_DEPENDENCY_CHANGE_PROTOCOL.md")
        self.assertIn("UNDERSTAND → AUDIT → IMPACT ANALYSIS → DESIGN → IMPLEMENT → VALIDATE → REVIEW → RELEASE",change)
        self.assertIn("not execution of user tasks",change)
        self.assertIn("Repository change routing",core)

    def test_core_only_acceptance_scenarios_exist(self):
        tests = self.read("5000_EVALUATION_TESTS.md")
        self.assertIn("ARCH-FIX-13",tests)
        self.assertIn("zero Skills and Profiles",tests)

    def test_provider_failure_recovery_is_general_and_bounded(self):
        core = self.read("1000_SYSTEM_CONFIG.md").lower()
        self.assertIn("provider failure is not a task failure",core)
        self.assertIn("not limited to youtube",core)
        self.assertIn("source retrieval, file parsing, browsing and integrations",core)
        self.assertIn("do not repeat an identical failed operation",core)

    def test_ci_runs_on_patch_and_release_branch_pushes(self):
        ci = self.read(".github/workflows/ci.yml")
        self.assertIn("'patch/**'",ci)
        self.assertIn("'release/**'",ci)


    def test_feedback_loop_reuses_lifecycle_without_duplicate_handoff_matrix(self):
        core = self.read("1000_SYSTEM_CONFIG.md")
        self.assertIn("## 3A. Verification feedback loop", core)
        self.assertIn("**PASS:**", core)
        self.assertIn("**FAIL:**", core)
        self.assertIn("return to the earliest repairable stage", core)
        self.assertIn("Preserve every passing criterion and valid output", core)
        self.assertNotIn("| Stage | Required input | Output passed forward |", core)

    def test_primary_skill_and_profile_output_contract_rules_are_consistent(self):
        core = self.read("1000_SYSTEM_CONFIG.md")
        schema = self.read("SKILL_SCHEMA.md")
        custom = self.read("CHATGPT_CUSTOM_INSTRUCTIONS.md")
        tests = self.read("5000_EVALUATION_TESTS.md")
        self.assertIn("one primary Skill", core)
        self.assertIn("task-specific output contracts", schema)
        self.assertIn("Profile-only routes may use bounded procedures", custom)
        self.assertIn("ARCH-FIX-20", tests)
        self.assertIn("ARCH-FIX-21", tests)

    def test_verification_feedback_loop_routes_to_earliest_repairable_stage(self):
        core = self.read("1000_SYSTEM_CONFIG.md")
        self.assertIn("## 3A. Verification feedback loop", core)
        loop = core.split("## 3A. Verification feedback loop", 1)[1].split("## 4.", 1)[0]
        self.assertIn("Transition: all required checks pass → COMPLETE. If any criterion fails, follow the single verification feedback loop in §3A.", core)
        for mapping in [
            "misunderstood intent → UNDERSTAND",
            "missing or stale required context → BOOTSTRAP",
            "wrong route, method or sequence → PLAN",
            "failed operation or defective output → EXECUTE",
            "invalid check or evidence → VERIFY",
        ]:
            self.assertIn(mapping, loop)
        for phrase in [
            "preserve every passing criterion",
            "material change",
            "Never repeat an identical failed operation",
            "Missing essential user input or authorization is a BLOCKED stop",
            "Stop when all criteria pass",
        ]:
            self.assertIn(phrase.lower(), loop.lower())

    def test_verification_feedback_loop_has_one_canonical_recovery_rule(self):
        core = self.read("1000_SYSTEM_CONFIG.md")
        verify = core.split("### VERIFY", 1)[1].split("### COMPLETE", 1)[0]
        recovery = core.split("## 7. Unified recovery contract", 1)[1].split("## 8.", 1)[0]
        self.assertIn("follow the single verification feedback loop in §3A", verify)
        self.assertNotIn("A correction is valid only", verify)
        self.assertIn("Follow the single verification feedback loop in §3A", recovery)
        self.assertIn("does not create a second verification loop", recovery)
        acceptance = self.read("5000_EVALUATION_TESTS.md")
        self.assertIn("ARCH-FIX-31", acceptance)

    def test_feedback_loop_is_not_a_second_lifecycle_and_has_acceptance_cases(self):
        core = self.read("1000_SYSTEM_CONFIG.md")
        self.assertEqual(core.count(LIFECYCLE), 1)
        tests = self.read("5000_EVALUATION_TESTS.md")
        for case in ["ARCH-FIX-24", "ARCH-FIX-25", "ARCH-FIX-26", "ARCH-FIX-27", "ARCH-FIX-28", "ARCH-FIX-29", "ARCH-FIX-30"]:
            self.assertIn(case, tests)

    def test_repository_process_is_nested_and_returns_to_outer_runtime(self):
        core = self.read("1000_SYSTEM_CONFIG.md")
        change = self.read("1002_DEPENDENCY_CHANGE_PROTOCOL.md")
        contract = self.read("REPOSITORY_CONTRACT.md")
        self.assertIn("nested procedure inside the outer Runtime chain", core)
        self.assertIn("Runtime handoff mapping", change)
        self.assertIn("release disposition feeds COMPLETE", contract)

    def test_workflows_define_concrete_producer_consumer_handoff(self):
        workflow = self.read("4000_WORKFLOWS.md")
        self.assertIn("producer → concrete output → consumer → next action → acceptance check", workflow)
        self.assertIn("must use the producer's returned artifact/evidence", workflow)

    def test_removed_runtime_prototype_is_not_an_active_acceptance_gate(self):
        tests = self.read("5000_EVALUATION_TESTS.md")
        self.assertIn("Historical runtime prototype scenarios (inactive)", tests)
        self.assertIn("are **not** Runtime acceptance criteria", tests)

if __name__ == "__main__":
    unittest.main()
