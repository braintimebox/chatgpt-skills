import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

class RuntimeRoutingRegressionTests(unittest.TestCase):
    def read(self, name):
        return (ROOT / name).read_text(encoding="utf-8")

    def test_custom_instructions_bootstrap_canonical_index_first(self):
        ci = self.read("CHATGPT_CUSTOM_INSTRUCTIONS.md")
        self.assertIn("https://github.com/braintimebox/chatgpt-skills", ci)
        self.assertIn("fetch 00_links.md first", ci.lower())
        self.assertLess(ci.lower().index("00_links.md first"), ci.index("matching Skill"))

    def test_substantive_matching_skills_are_auto_applied(self):
        ci = self.read("CHATGPT_CUSTOM_INSTRUCTIONS.md")
        links = self.read("00_LINKS.md")
        self.assertIn("auto-apply skills", ci.lower())
        self.assertIn("default procedures for substantive tasks", links)
        self.assertIn("not opt-in reference material", links)

    def test_primary_intent_route_precedes_source_capture(self):
        config = self.read("1000_SYSTEM_CONFIG.md")
        workflow = self.read("4000_WORKFLOWS.md")
        links = self.read("00_LINKS.md")
        capture = self.read("2010_SKILL_SOURCE_CAPTURE.md")
        self.assertIn("## PRIMARY ROUTING CONTRACT", config)
        self.assertNotIn("## SOURCE-FIRST GATE", config)
        self.assertLess(workflow.index("PLAN: choose the primary procedure"), workflow.index("Source capture remains conditional"))
        self.assertIn("conditional retrieval", links)
        self.assertIn("capture does not replace downstream Skill routing", capture)

    def test_food_photo_without_text_routes_to_nutrition_profile(self):
        links = self.read("00_LINKS.md")
        router = self.read("1001_PROJECT_ROUTER.md")
        profile = self.read("3001_PROFILE_NUTRITION_PHOTO.md")
        tests = self.read("5000_EVALUATION_TESTS.md")
        self.assertIn("photo-only message", links)
        self.assertIn("Food photo, including image-only input → Profile 3001 Nutrition Photo", router)
        self.assertIn("По фотографии или текстовому описанию еды", profile)
        self.assertIn("ROUTE-06", tests)
        self.assertIn("Generic image/source handling must not supersede it", tests)

    def test_explicit_deliverable_and_domain_route_precede_media_type(self):
        config = self.read("1000_SYSTEM_CONFIG.md")
        links = self.read("00_LINKS.md")
        router = self.read("1001_PROJECT_ROUTER.md")
        self.assertIn("before selecting tools, media/source handling or modules", config)
        self.assertIn("Domain routes outrank generic media handling", links)
        self.assertIn("Domain routes outrank generic media handling", router)

    def test_simple_tasks_stay_lightweight_without_bypassing_matching_route(self):
        config = self.read("1000_SYSTEM_CONFIG.md")
        links = self.read("00_LINKS.md")
        evaluation = self.read("5000_EVALUATION_TESTS.md")
        self.assertIn("Simple requests use lightweight module modes", config)
        self.assertIn("Simple requests use lightweight module handling", links)
        self.assertIn("ROUTE-08", evaluation)

    def test_ledger_is_proportional_not_for_every_routine_task(self):
        config = self.read("1000_SYSTEM_CONFIG.md")
        runtime = self.read("GITHUB_RUNTIME.md")
        self.assertIn("For multi-step, high-risk, repository or explicitly audited work", config)
        self.assertIn("routine work", runtime)

    def test_architect_is_cross_source_overlay_not_retrieval_engine(self):
        profile = self.read("3004_PROFILE_SEMANTIC_BURNING_ARCHITECT.md").lower()
        youtube = self.read("2003_SKILL_YOUTUBE_INTELLIGENCE.md").lower()
        capture = self.read("2010_SKILL_SOURCE_CAPTURE.md").lower()
        router = self.read("1001_PROJECT_ROUTER.md").lower()
        registry = self.read("MODULE_REGISTRY.json")
        evaluation = self.read("5000_EVALUATION_TESTS.md")
        self.assertIn("межисточниковый", profile)
        self.assertIn("не заменяет получение источников", profile)
        self.assertIn("skill 2000", profile)
        self.assertIn("skill 2005", profile)
        self.assertIn("cross-source", youtube)
        self.assertIn("presentation layer", capture)
        self.assertIn("cross-source architect overlay", router)
        self.assertIn('"target": "2000"', registry)
        self.assertIn('"target": "2005"', registry)
        self.assertIn("ARCH-20", evaluation)
        self.assertIn("ARCH-21", evaluation)


    def test_native_application_task_skill_precedes_provider_tool_calls(self):
        core=self.read("1000_SYSTEM_CONFIG.md")
        runtime=self.read("GITHUB_RUNTIME.md")
        workflow=self.read("4000_WORKFLOWS.md")
        youtube=self.read("2003_SKILL_YOUTUBE_INTELLIGENCE.md")
        self.assertIn("installed ChatGPT application/plugin",core)
        self.assertIn("matching task Skill",core)
        self.assertIn("installed app/plugin task Skills",runtime)
        self.assertIn("native task Skill",workflow)
        self.assertIn("installed vidIQ app's matching native task Skill",youtube)
        self.assertNotIn("vidiq_channel_analytics",core+runtime+workflow+youtube)

    def test_single_canonical_lifecycle_and_ledger_separation(self):
        canonical = "UNDERSTAND → BOOTSTRAP → PLAN → EXECUTE → VERIFY → COMPLETE"
        system = self.read("1000_SYSTEM_CONFIG.md")
        workflow = self.read("4000_WORKFLOWS.md")
        runtime = self.read("GITHUB_RUNTIME.md")
        router = self.read("1001_PROJECT_ROUTER.md")
        links = self.read("00_LINKS.md")
        for document in [system, workflow, runtime, router, links]:
            self.assertIn(canonical, document)
        self.assertIn("sole normative lifecycle definition", workflow)
        self.assertIn("not additional task states", system)
        self.assertIn("not task states", runtime)
        self.assertNotIn("INTENT → PRIMARY ROUTE → TOOLS + MODULES", system + workflow + runtime + router)

    def test_custom_instructions_version_matches_runtime(self):
        ci = self.read("CHATGPT_CUSTOM_INSTRUCTIONS.md")
        registry = self.read("MODULE_REGISTRY.json")
        version = json.loads(registry)["runtime_version"]
        short = ".".join(version.split(".")[:2])
        self.assertTrue(ci.startswith(f"GLOBAL RUNTIME V{short}"))
        self.assertIn(f'"runtime_version": "{version}"', registry)
        self.assertLessEqual(len(ci), 1500)

    def test_ci_runs_on_patch_and_release_branch_pushes(self):
        ci = self.read(".github/workflows/ci.yml")
        self.assertIn("'patch/**'", ci)
        self.assertIn("'release/**'", ci)

    def test_standalone_youtube_url_triggers_transcript_without_clarification(self):
        capture = self.read("2010_SKILL_SOURCE_CAPTURE.md")
        youtube = self.read("2003_SKILL_YOUTUBE_INTELLIGENCE.md")
        links = self.read("00_LINKS.md")
        evaluation = self.read("5000_EVALUATION_TESTS.md")
        self.assertIn("standalone youtube url means retrieve and return the available transcript", capture.lower())
        self.assertIn("Do not ask what the user wants before attempting transcript capture", youtube)
        self.assertIn("A YouTube URL by itself triggers transcript retrieval", links)
        self.assertIn("Automatically run 2010 transcript capture and return the available transcript", evaluation)
        self.assertIn("SRC-14", evaluation)

    def test_2010_captures_supported_source_types_without_clarification(self):
        capture = self.read("2010_SKILL_SOURCE_CAPTURE.md")
        links = self.read("00_LINKS.md")
        registry = json.loads(self.read("MODULE_REGISTRY.json"))
        source_capture = next(m for m in registry["modules"] if m["id"] == "2010")
        self.assertIn("any supplied source or attachment", capture)
        self.assertIn("default capture by source type", capture.lower())
        self.assertIn("without asking what to do", capture.lower())
        for source_type in ["web pages", "YouTube/video", "documents and PDFs", "images", "audio/video attachments", "archives"]:
            self.assertIn(source_type, capture)
        self.assertIn("Source-only input triggers default capture", links)
        self.assertIn("source or attachment is supplied and its content can be retrieved", source_capture["route_when"])
        self.assertNotIn("clarify only when intent remains materially unresolved", capture)
        self.assertIn("auto-apply skills", self.read("CHATGPT_CUSTOM_INSTRUCTIONS.md").lower())
        self.assertIn("default procedures for substantive tasks", links)

    def test_2010_uses_context_for_the_operation_and_does_not_infer_analysis(self):
        capture = self.read("2010_SKILL_SOURCE_CAPTURE.md")
        self.assertIn("If context already establishes a task", capture)
        self.assertIn("retrieve only the source content needed for that task", capture.lower())
        self.assertIn("Do not infer a summary, critique or analysis from source type alone", capture)

    def test_tool_discovery_is_separate_from_operation_execution(self):
        core = self.read("1000_SYSTEM_CONFIG.md")
        architecture = self.read("docs/ARCHITECTURE_REMINDER.md")
        self.assertIn("Tool/schema discovery may occur during BOOTSTRAP or PLAN", core)
        self.assertIn("invoking a task operation belongs to EXECUTE", core)
        self.assertIn("Skill is a method; a tool or Connector is an operation provider", architecture)
        self.assertIn("do not invoke a provider operation before the matching mandatory Skill", core)

    def test_substantive_execution_plan_covers_fit_gaps_and_verification(self):
        core = self.read("1000_SYSTEM_CONFIG.md")
        for phrase in [
            "### Substantive execution plan contract",
            "Outcome and acceptance",
            "Method and context",
            "Operation fit",
            "Sequence",
            "Gaps and recovery",
            "Verification",
            "Keep this plan internal and proportional",
        ]:
            self.assertIn(phrase, core)

    def test_source_capture_fallback_order_has_one_canonical_definition(self):
        capture = self.read("2010_SKILL_SOURCE_CAPTURE.md")
        self.assertEqual(capture.count("**First:"), 1)
        self.assertIn("Section 3 is the single source of truth", capture)
        self.assertIn("youtube-analysis-input", capture)

    def test_custom_instructions_include_plan_and_remain_within_limit(self):
        ci = self.read("CHATGPT_CUSTOM_INSTRUCTIONS.md")
        self.assertIn("PLAN: Record goal", ci)
        self.assertIn("read required Skills before invoking operations", ci)
        self.assertLessEqual(len(ci), 1500)


    def test_capture_quality_gate_distinguishes_transport_from_content(self):
        capture = self.read("2010_SKILL_SOURCE_CAPTURE.md").lower()
        for marker in ["content quality", "boilerplate", "language noise", "truncated", "requested scope", "covered scope"]:
            self.assertIn(marker, capture)
        self.assertIn("successful http retrieval or status=ok does not prove semantic completeness", capture)

    def test_document_capture_reports_actual_page_and_sheet_coverage(self):
        capture = self.read("2010_SKILL_SOURCE_CAPTURE.md").lower()
        for marker in ["pages requested / pages extracted", "sheets requested / sheets inspected", "page count alone does not prove page extraction", "used ranges"]:
            self.assertIn(marker, capture)

    def test_free_only_request_blocks_paid_and_unknown_cost_fallbacks(self):
        capture = self.read("2010_SKILL_SOURCE_CAPTURE.md").lower()
        for marker in ["free-only", "zero cost is verified", "price or credit impact is unknown", "do not invoke", "paid provider", "takes precedence over the paid-provider reserve"]:
            self.assertIn(marker, capture)


    def test_youtube_transcript_route_is_separate_from_vidiq_analytics(self):
        links = self.read("00_LINKS.md").lower()
        router = self.read("1001_PROJECT_ROUTER.md").lower()
        youtube = self.read("2003_SKILL_YOUTUBE_INTELLIGENCE.md").lower()
        registry = json.loads(self.read("MODULE_REGISTRY.json"))
        module = next(m for m in registry["modules"] if m["id"] == "2003")
        self.assertIn("youtube routing priority", links)
        self.assertIn("transcript retrieval", links)
        self.assertIn("2010", links)
        self.assertIn("never delegate transcript acquisition to vidiq", youtube)
        self.assertIn("2010 → 2003", links)
        self.assertIn("vidiq only for the separately requested analytics portion", links)
        self.assertIn("does not own transcript acquisition or replace 2010/2003", router)
        self.assertNotIn("transcripts", module["route_when"].lower())
        self.assertIn("analytics", module["route_when"].lower())

    def test_youtube_watch_page_extraction_is_distinct_and_cost_gated(self):
        capture = self.read("2010_SKILL_SOURCE_CAPTURE.md").lower()
        for marker in [
            "youtube watch page",
            "transcript text actually embedded",
            "page-extraction provenance",
            "do not call it verified youtube captions",
            "failed browser page load",
            "does not prove transcript retrieval is impossible",
            "firecrawl_scrape",
            "billed per url",
            "alexandria provider execution is billed per capability",
            "verified as zero credits",
            "never stop source retrieval because vidiq has zero credits",
        ]:
            self.assertIn(marker, capture)
        self.assertIn("youtube-transcript-api", capture)
        self.assertIn("user-supplied capture bundle", capture)

    def test_provider_failure_does_not_establish_task_impossibility(self):
        core = self.read("1000_SYSTEM_CONFIG.md").lower()
        for marker in [
            "provider failure is not a task failure",
            "operation-level failure",
            "task-level impossibility",
            "cost is assessed per operation",
            "continue through distinct permitted alternatives",
            "all relevant permitted alternatives are exhausted",
            "zero credits for one provider",
        ]:
            self.assertIn(marker, core)

    def test_provider_failure_recovery_is_general_not_youtube_only(self):
        core = self.read("1000_SYSTEM_CONFIG.md").lower()
        evaluation = self.read("5000_EVALUATION_TESTS.md").lower()
        workflow = self.read("4000_WORKFLOWS.md").lower()
        runtime = self.read("GITHUB_RUNTIME.md").lower()
        architecture = self.read("docs/ARCHITECTURE_REMINDER.md").lower()
        self.assertIn("any task domain", core)
        self.assertIn("not limited to youtube", core)
        self.assertIn("source retrieval, file parsing, browsing, and integrations", core)
        self.assertIn("provider failure does not establish task impossibility", evaluation)
        self.assertIn("free alternative remains available", evaluation)
        self.assertIn("partial task completion", evaluation)
        self.assertIn("task-feasibility recovery rule", workflow)
        self.assertIn("operation-level failure is not proof of task-level impossibility", runtime)
        self.assertIn("operation-level failure", architecture)

if __name__ == "__main__":
    unittest.main()
