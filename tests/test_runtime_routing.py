import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LIFECYCLE = "UNDERSTAND → BOOTSTRAP → PLAN → EXECUTE → VERIFY → COMPLETE"

class RuntimeRoutingRegressionTests(unittest.TestCase):
    def read(self, name):
        return (ROOT / name).read_text(encoding="utf-8")

    def test_recorded_history_and_news_survive_updates(self):
        import hashlib
        history = self.read("docs/SYSTEM_HISTORY.md")
        protected = {"CAPTURE": 4, "LOAD": 2, "NEWS": 8}
        rows = []
        for prefix, end in protected.items():
            for n in range(1, end + 1):
                key = f"| {prefix}-{n:02} |"
                matches = [r for r in history.splitlines() if r.startswith(key)]
                self.assertEqual(len(matches), 1, key)
                rows.extend(matches)
        # Corrections append a superseding event. Changing prior evidence requires review.
        self.assertEqual(hashlib.sha256("\n".join(sorted(rows)).encode()).hexdigest(),
                         "79f56bf58ddf4879726b8407944d0c9e150447041fe9e84ff96bb3da97821237")
        catalog = self.read("4000_WORKFLOWS.md")
        self.assertIn("## NEWS — collection and assessment", catalog)
        section = catalog.split("## NEWS — collection and assessment")[1].split("\n## ")[0]
        for rule in ("2000 as primary", "2010", "coverage", "upstream", "evidence",
                     "observe_github", "Journal", "confirmed receipt"):
            self.assertIn(rule, section)
        self.assertIn("use the NEWS composition", self.read("1000_SYSTEM_CONFIG.md"))

    def test_history_is_on_demand_and_preserves_evidence(self):
        path = "docs/SYSTEM_HISTORY.md"
        self.assertIn(path, self.read("README.md"))
        self.assertNotIn(path, self.read("CHATGPT_CUSTOM_INSTRUCTIONS.md"))
        core = self.read("1000_SYSTEM_CONFIG.md")
        for rule in (path, "only on demand", "never grants permission",
                     "append a dated event", "do not claim a save"):
            self.assertIn(rule, core)
        history = self.read(path)
        tracks = history.split("\n## ")[1:]
        names = [t.splitlines()[0] for t in tracks]
        self.assertEqual(len(names), len(set(names)))
        self.assertTrue({"Content Capture", "NEWS", "CORE loading"} <= set(names))
        seen = set()
        for track in tracks:
            for field in ("Goal", "Acceptance", "Next"):
                self.assertRegex(track, rf"(?m)^\*\*{field}\*\* +\S")
            rows = [r for r in track.splitlines() if r.startswith("| ")][1:]
            self.assertTrue(rows)
            for row in rows:
                cells = [x.strip() for x in row.strip("|").split("|")]
                self.assertEqual(len(cells), 6, row)
                self.assertTrue(all(cells), row)
                event, date, state, result, why, evidence = cells
                self.assertNotIn(event, seen)
                seen.add(event)
                self.assertRegex(date, r"^\d{4}-\d{2}-\d{2}$")
                self.assertIn(state, {"PROPOSED", "NOT RUN", "PARTIAL", "BLOCKED",
                                      "VERIFIED", "REGRESSED", "SUPERSEDED"})
                self.assertRegex(why, r"^(Observed|Hypothesis|Unknown) — .+")
                self.assertIn("](", evidence)

    def test_release_and_stability_cases_are_distinct(self):
        cases = self.read("5000_EVALUATION_TESTS.md").splitlines()
        for prefix in ("REL", "STAB"):
            for number in range(1, 5):
                case = f"{prefix}-{number:02}"
                self.assertEqual(sum(row.startswith((f"| {case} |", f"- {case}:"))
                                     for row in cases), 1, case)

    def test_recovery_has_one_owner_and_blind_spots_stay_visible(self):
        common = self.read("COMMON.md")
        core = self.read("1000_SYSTEM_CONFIG.md")
        recovery = core.split("## 7. Unified recovery contract")[1].split("## 8.")[0]
        self.assertNotIn("LADDER", common)
        self.assertIn("1000_SYSTEM_CONFIG.md §7", common)
        self.assertIn("use a tool or mark UNVERIFIED", common)
        for requirement in ("Access stop takes precedence", "one exact input",
                            "cheapest permitted unblock", "baseline", "independent check",
                            "UNKNOWN", "No paid retry", "Reconcile uncertain writes"):
            self.assertIn(requirement, recovery)

    def test_bootstrap_partial_work_does_not_imply_load(self):
        ci = self.read("CHATGPT_CUSTOM_INSTRUCTIONS.md")
        for rule in ("BLOCKED for dependent work", "Continue independent work",
                     "no imitation", "max PARTIAL", "No paid fallback"):
            self.assertIn(rule, ci)
        self.assertIn("Never infer permission to create notes", self.read("4000_WORKFLOWS.md"))

    def test_required_read_failure_is_diagnostic(self):
        template = self.read("CHATGPT_CUSTOM_INSTRUCTIONS.md")
        core = self.read("1000_SYSTEM_CONFIG.md")
        self.assertIn("BLOCKED for dependent work", template)
        self.assertIn("Show failed path and error", template)
        self.assertIn("actual complete read at the pinned revision", core)
        self.assertIn("first unresolved path and observed error or unknown", core)
        self.assertIn("never claim a verified route", core)

    def test_video_brief_evidence_boundaries(self):
        capture = self.read("2010_SKILL_SOURCE_CAPTURE.md")
        design = self.read("2008_SKILL_RESPONSE_DESIGN.md")
        self.assertIn("description alone is at most CONTENT_PARTIAL", capture)
        self.assertIn("Metadata alone is CONTENT_BLOCKED for requested speech", capture)
        self.assertIn("verified same-video thumbnail", design)
        self.assertIn("source-provided timestamps only", design)
        self.assertIn("only for an authorized new note after CAP-01", self.read("COMMON.md"))
        self.assertIn("No duplicate acquisition", self.read("4000_WORKFLOWS.md"))

    def test_quick_method_and_full_recipe_are_distinct(self):
        cooking = self.read("2011_SKILL_COOKING_EXECUTION.md")
        profile = self.read("3000_PROFILE_KITCHEN_ASSISTANT.md")
        cases = self.read("5000_EVALUATION_TESTS.md")
        self.assertIn("For any recipe or cooking method, load Profile 3000", cooking)
        self.assertIn("компактный способ", profile)
        self.assertIn("По умолчанию рассчитай на две порции", profile)
        self.assertIn("no forced separate shopping", cases.split("| COOK-01 |")[1].splitlines()[0])
        full = cases.split("| KITCHEN-30-02 |")[1].splitlines()[0]
        self.assertIn("full recipe", full)
        self.assertIn("all four blocks", full)

    def test_linked_evidence_contract(self):
        capture = self.read("2010_SKILL_SOURCE_CAPTURE.md").split("### Linked evidence")[1].split("## 4.")[0]
        for rule in ("sharing one allowance", "stop cycles", "Never forward a private link",
                     "membership alone is insufficient", "Do not run or install",
                     "Never mark video coverage complete from a file"):
            self.assertIn(rule, capture)
        analysis = self.read("2003_SKILL_YOUTUBE_INTELLIGENCE.md")
        self.assertIn("Never claim that a reconstruction is the original Skill", analysis)
        cases = self.read("5000_EVALUATION_TESTS.md")
        for index in range(1, 7):
            self.assertEqual(cases.count(f"LINK-{index:02}:"), 1)

    def test_saved_source_cases(self):
        import re
        from urllib.parse import urlsplit

        catalog = "5000_EVALUATION_TESTS.md"
        self.assertIn(catalog, self.read("1000_SYSTEM_CONFIG.md"))
        rows = re.findall(r"^\| ([A-Z]+-\d+) \| (https://[^ ]+) \|$", self.read(catalog), re.M)
        cases = dict(rows)
        self.assertEqual(len(rows), len(cases))
        self.assertEqual(len(rows), len(set(cases.values())))
        for kind, count in {"WEB": 2, "X": 3, "VIDEO": 2, "SHORTS": 1, "COMMUNITY": 3}.items():
            for n in range(1, count + 1):
                self.assertIn(f"{kind}-{n:02}", cases)
        for key, url in rows:
            parsed = urlsplit(url)
            self.assertTrue(parsed.hostname and parsed.path)
            self.assertFalse(parsed.query or parsed.fragment or parsed.username)
            kind = key.split("-")[0]
            pattern = {
                "X": r"x[.]com/\w+/status/\d+",
                "VIDEO": r"youtu[.]be/[\w-]{11}",
                "SHORTS": r"youtube[.]com/shorts/[\w-]{11}",
                "COMMUNITY": r"youtube[.]com/post/[\w-]+",
                "WEB": r"(?!(?:youtube[.]com|x[.]com|youtu[.]be)/).+/.+",
            }[kind]
            self.assertRegex(parsed.netloc + parsed.path, "^" + pattern + "$")

    def test_access_stop_precedes_retry(self):
        rows = self.read("5000_EVALUATION_TESTS.md").splitlines()
        for case in ("RUN-03", "ACCESS-03"):
            row, = [line for line in rows if line.startswith("| " + case + " |")]
            self.assertIn("Stop automated access", row)
            self.assertIn("No retry", row)
        for file in ("CHATGPT_CUSTOM_INSTRUCTIONS.md", "1000_SYSTEM_CONFIG.md"):
            rule, = [line for line in self.read(file).splitlines() if "429" in line]
            for signal in ("stop", "captcha"):
                self.assertIn(signal, rule.lower())
        self.assertIn("§7", self.read("COMMON.md"))

    def test_long_file_boundaries(self):
        for name in ("1000_SYSTEM_CONFIG.md", "2010_SKILL_SOURCE_CAPTURE.md"):
            body = self.read(name).rstrip()
            marker = f"<!-- END FILE {name} -->"
            self.assertTrue(body.endswith(marker))
            self.assertEqual(body.count(marker), 1)
        self.assertIn("same-blob line ranges", self.read("CHATGPT_CUSTOM_INSTRUCTIONS.md"))

    def test_installed_revision_and_composition_dispatch(self):
        ci = self.read("CHATGPT_CUSTOM_INSTRUCTIONS.md")
        self.assertEqual(ci.count("{SHA}"), 1)
        self.assertLessEqual(len(ci.replace("{SHA}", "a"*40)), 1500)
        for filename in ("COMMON.md", "4000_WORKFLOWS.md"):
            self.assertIn(filename, ci)
            self.assertIn(filename, self.read("1000_SYSTEM_CONFIG.md"))
        catalog = self.read("4000_WORKFLOWS.md")
        self.assertIn("Never invoke video notes on a post", catalog)
        self.assertIn("@Lecture Notes for YouTube and COMMON.md POST", catalog)
        self.assertIn("2010 → 2003 → 2008", catalog)

    def test_custom_instructions_bootstrap_core_before_route_map(self):
        ci = self.read("CHATGPT_CUSTOM_INSTRUCTIONS.md")
        self.assertIn("https://github.com/braintimebox/chatgpt-skills", ci)
        self.assertLess(ci.index("1000_SYSTEM_CONFIG.md"), ci.index("00_LINKS.md"))
        self.assertLess(ci.index("00_LINKS.md"), ci.index("matching Skill"))
        self.assertIn("00_LINKS.md together. Read fully in order.", ci)
        self.assertIn("dependencies before drafting", ci)
        self.assertLessEqual(len(ci), 1500)

    def test_one_normative_user_task_lifecycle(self):
        core = self.read("1000_SYSTEM_CONFIG.md")
        self.assertIn(LIFECYCLE, core)
        for path in ["00_LINKS.md","4000_WORKFLOWS.md","GITHUB_RUNTIME.md"]:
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

    def test_module_records_exclude_routes_and_compatibility_is_explicit(self):
        registry = json.loads(self.read("MODULE_REGISTRY.json"))
        self.assertEqual(registry["schema_version"],3)
        self.assertNotIn("skillrun",registry)
        for module in registry["modules"]:
            self.assertNotIn("route_when",module)
            self.assertEqual(module["compatibility"]["status"],"unverified")

    def test_semantic_route_map_is_the_only_route_index(self):
        links = self.read("00_LINKS.md")
        self.assertIn("Semantic Route Map", links)
        self.assertFalse((ROOT / "1001_PROJECT_ROUTER.md").exists())
        maps = [p.name for p in ROOT.rglob("*.md")
                if any(line.startswith("# ") and "Semantic Route Map" in line
                       for line in p.read_text(encoding="utf-8").splitlines())]
        self.assertEqual(maps, ["00_LINKS.md"])

    def test_youtube_exceptions_precede_generic_capture(self):
        conditions = json.loads(self.read("MODULE_REGISTRY.json"))["routes"]["conditions"]
        generic = next(i for i, c in enumerate(conditions) if c.startswith("Source-only input"))
        for trigger, route in (("Community /post/", "2010 → 2003 → 2008"),
                               ("/shorts/", "2010 → 2003 → 2008")):
            matches = [i for i, c in enumerate(conditions) if trigger in c and route in c]
            self.assertEqual(len(matches), 1, trigger)
            self.assertLess(matches[0], generic)
        self.assertIn("lb=", conditions[next(
            i for i, c in enumerate(conditions) if "Community /post/" in c)])

    def test_food_photo_domain_route_precedes_generic_capture(self):
        links = self.read("00_LINKS.md")
        self.assertIn("Food photo, including a photo-only message → Profile 3001",links)
        self.assertIn("Generic image/source handling must not supersede it",self.read("5000_EVALUATION_TESTS.md"))

    def test_source_capture_is_conditional_and_youtube_handoff_is_preserved(self):
        links = self.read("00_LINKS.md")
        self.assertIn("source-only input triggers default capture by type",links.lower())
        self.assertRegex(links, r"Standalone YouTube video URLs .*→ 2010 → 2003 → 2008 for a knowledge brief")
        cases = self.read("5000_EVALUATION_TESTS.md")
        self.assertNotIn("A YouTube URL by itself triggers transcript retrieval", links)
        self.assertIn("Community /post/", links)
        for key in ("SRC-01", "SRC-08"):
            row, = [line for line in cases.splitlines() if line.startswith("| " + key + " |")]
            self.assertIn("2010 → 2003 → 2008 for a knowledge brief", row)
            self.assertIn("No duplicate retrieval or automatic note creation", row)
        self.assertIn("Explicit @Lecture requests use COMMON POST under CAP-01", links)
        self.assertNotIn("→ @Lecture and COMMON POST", links)
        for key in ("SRC-01", "SRC-14"):
            self.assertIn("YouTube video URL", cases.split("| " + key + " |")[1].split("|")[0])
        for key, expected in (("SRC-33", "Never send the post URL"), ("SRC-34", "CONTENT_PARTIAL"),
                              ("SRC-37", "CONTENT_BLOCKED")):
            self.assertIn(expected, cases.split("| " + key + " |")[1].splitlines()[0])
        self.assertIn("2010 first",links)
        self.assertIn("2010 → 2003",links)
        self.assertIn("youtube-analysis-input",self.read("2010_SKILL_SOURCE_CAPTURE.md"))

    def test_video_capture_cache_and_native_panel_contract(self):
        capture = self.read("2010_SKILL_SOURCE_CAPTURE.md")
        for marker in ("video_id + language + caption type", "cache hit", "Show transcript",
                       "export fails", "native transcript panel", "first/last segment",
                       "platform permission", "CAP-01"):
            self.assertIn(marker.lower(), capture.lower())

    def test_lecture_failure_is_not_task_failure(self):
        common = self.read("COMMON.md")
        self.assertNotIn("limit/error: report it, BLOCKED", common)
        self.assertIn("return to CORE", common)
        self.assertIn("2010", common)
        self.assertIn("CAP-01", common)

    def test_video_brief_evidence_and_design_contract(self):
        analysis = self.read("2003_SKILL_YOUTUBE_INTELLIGENCE.md")
        design = self.read("2008_SKILL_RESPONSE_DESIGN.md")
        for marker in ("youtube-video-brief v1.0", "personal insight", "assistant synthesis"):
            self.assertIn(marker.lower(), analysis.lower())
            self.assertIn(marker.lower(), design.lower())
        for marker in ("Golden Reference Design 3.4", "at most two tabs",
                       "Why", "evidence", "risk", "one next action", "timecodes"):
            self.assertIn(marker.lower(), design.lower())

    def test_video_cost_and_throughput_not_assumed(self):
        core = self.read("1000_SYSTEM_CONFIG.md")
        self.assertIn("Default paid allowance is zero", core)
        self.assertIn("50–100+", core)
        self.assertIn("not a verified capacity", core)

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


    def test_closed_handoff_contract_passes_outputs_between_lifecycle_stages(self):
        core = self.read("1000_SYSTEM_CONFIG.md")
        self.assertIn("## 3A. Closed handoff contract", core)
        for phrase in ["Required input", "Output passed forward", "producer → output → consumer → next action → acceptance check", "return to the stage that can repair it"]:
            self.assertIn(phrase, core)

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


class CommunityCaptureTests(unittest.TestCase):
    def setUp(self):
        self.capture = (ROOT / "2010_SKILL_SOURCE_CAPTURE.md").read_text(encoding="utf-8")
        self.analysis = (ROOT / "2003_SKILL_YOUTUBE_INTELLIGENCE.md").read_text(encoding="utf-8")

    def test_post_precedes_video_and_both_modules_exclude_transcript_default(self):
        for doc in (self.capture, self.analysis):
            self.assertIn("/post/", doc)
            self.assertNotRegex(doc.lower(), r"standalone youtube url (means|is captured as) .*transcript")
        self.assertLess(self.capture.index("/post/"), self.capture.index("yt-dlp"))
        self.assertIn("YouTube video URL", self.analysis)
        self.assertIn("youtube-analysis-input", self.analysis)

    def test_post_recovery_and_limits_are_in_the_post_section(self):
        section = self.capture.partition("### YouTube Community")[2].split("### ", 1)[0]
        for rule in ("post ID", "expand", "Browser", "every attachment",
                     "CONTENT_PARTIAL", "CONTENT_BLOCKED", "CONTENT_READY",
                     "no video", "approval", "zero-cost"):
            with self.subTest(rule=rule):
                self.assertIn(rule, section)

    def test_post_handoff_uses_observations_without_video_fields(self):
        section = self.analysis.partition("## Community handoff")[2].split("## ", 1)[0]
        for rule in ("2010", "2008", "attachment", "no transcript", "coverage"):
            self.assertIn(rule, section)


if __name__ == "__main__":
    unittest.main()
