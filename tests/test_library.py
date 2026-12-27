import json
import shutil
import sys
import tempfile
import unittest
import zipfile
import zlib
from unittest.mock import patch
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from validate_library import CORE_REQUIRED_FILES, indexed_modules, validate, validate_release_integrity
from dependency_graph import validate_registry, analyze_impact
from skill_import_manager import inspect_file, inspect_zip

class LibraryValidationTests(unittest.TestCase):
    def registry_fixture(self, d):
        root = Path(d)
        shutil.copytree(ROOT, root, ignore=shutil.ignore_patterns(".git", "__pycache__"), dirs_exist_ok=True)
        reg = root / "MODULE_REGISTRY.json"
        original = reg.read_text(encoding="utf-8")
        self.assertEqual(validate(root), [])
        return root, reg, original

    def test_release_rejects_malformed_registry_fields(self):
        with tempfile.TemporaryDirectory() as d:
            root, reg, original = self.registry_fixture(d)
            fields = {
                "root": "schema_version repository branch modules runtime_version compatibility_policy routes",
                "module": "id path name type purpose dependencies status module_version version_basis compatibility",
            }
            for scope, keys in fields.items():
                registry = json.loads(original)
                target = registry if scope == "root" else registry["modules"][0]
                for key in keys.split():
                    for value in (None, True, {}, [None], 1):
                        with self.subTest(scope=scope, key=key, value=value):
                            old = target[key]
                            target[key] = value
                            reg.write_text(json.dumps(registry), encoding="utf-8")
                            target[key] = old
                            self.assertTrue(validate(root))

    def test_budget_accounts_for_installed_sha(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            target = root / "CHATGPT_CUSTOM_INSTRUCTIONS.md"
            for length in (1500, 1501):
                target.write_text("{SHA}" + "a" * (length - 40), encoding="utf-8")
                errors = validate(root, require_extensions=False)
                self.assertEqual(any("Custom Instructions exceed" in e for e in errors), length > 1500)

    def test_registry_rejects_bad_inputs_without_crashing(self):
        with tempfile.TemporaryDirectory() as d:
            root, reg, original = self.registry_fixture(d)
            for raw in ["[]", '{"schema_version":true}', '{"schema_version":"3"}',
                        '{"modules":[],' + original[1:],
                        original.replace('"path":', '"path":null,"ignored":', 1)]:
                with self.subTest(raw=raw[:32]):
                    reg.write_text(raw, encoding="utf-8")
                    self.assertTrue(validate(root))
            data = json.loads(original)
            data["modules"][0]["dependencies"] = ["2999_MISSING.md"]
            reg.write_text(json.dumps(data), encoding="utf-8")
            self.assertEqual(sum("Unresolved dependency" in e for e in validate(root)), 1)

    def test_maintenance_docs_are_reachable_from_core(self):
        core = "\n".join((ROOT / name).read_text(encoding="utf-8")
                         for name in CORE_REQUIRED_FILES if name.endswith(".md"))
        for path in (ROOT / "docs").rglob("*.md"):
            with self.subTest(path=path):
                self.assertIn(path.relative_to(ROOT).as_posix(), core)

    def test_repeat_install_does_not_change_any_module_or_route(self):
        from skill_import_manager import compare_installed
        files = [ROOT / f for f in ("MODULE_REGISTRY.json", "00_LINKS.md", "CHATGPT_CUSTOM_INSTRUCTIONS.md")]
        files += list(ROOT.glob("[23]???_*.md"))
        before = {p: p.read_bytes() for p in files}
        for path in files[3:]:
            with self.subTest(path=path):
                for _ in range(2):
                    report = compare_installed(inspect_file(path), ROOT)
                    self.assertEqual(report["integration"], "NO_CHANGE")
        self.assertEqual(before, {p: p.read_bytes() for p in files})

    def test_recovery_before_expansion(self):
        core = self.read("1000_SYSTEM_CONFIG.md").split("## 7. Unified recovery contract")[1].split("## 8.")[0]
        for rule in ("existing workflows", "primary documentation", "explicit permission to send",
                     "verify it locally", "2013 explicit-only"):
            self.assertIn(rule, core)

    def test_transcript_exception_stays_scoped(self):
        core = self.read("1000_SYSTEM_CONFIG.md")
        capture = self.read("2010_SKILL_SOURCE_CAPTURE.md")
        self.assertIn("CAP-TX", core)
        self.assertIn("never combine the two budgets", core)
        for rule in ("vidiq_video_transcript", "5 credits per unique YouTube video ID",
                     "explicit batch total", "No automatic watch", "no second charge",
                     "Music or a greeting alone"):
            self.assertIn(rule, capture)
        for path in ("00_LINKS.md", "2003_SKILL_YOUTUBE_INTELLIGENCE.md",
                     "5000_EVALUATION_TESTS.md"):
            self.assertIn("CAP-TX", self.read(path))
            self.assertNotIn("Reserve vidIQ for requested analytics.", self.read(path))

    def test_capture_budget_contract(self):
        core = self.read("1000_SYSTEM_CONFIG.md")
        for rule in ("1 credit per task", "Reject unknown maximum cost",
                     "Timeout or unclear billing consumes the reservation"):
            self.assertIn(rule, core)
        for path in ("2010_SKILL_SOURCE_CAPTURE.md", "4000_WORKFLOWS.md",
                     "5000_EVALUATION_TESTS.md"):
            self.assertIn("CAP-01", self.read(path))

    def test_changed_alias_uses_frontmatter_only(self):
        from skill_import_manager import compare_installed
        with tempfile.TemporaryDirectory() as tmp:
            alias = Path(tmp) / "SKILL.md"

            def check(text):
                alias.write_text(text, encoding="utf-8")
                return compare_installed(inspect_file(alias), ROOT)["entries"][0]["decision"]

            source = (ROOT / "2013_SKILL_CAPABILITY_EXPANSION.md").read_text(encoding="utf-8")
            self.assertEqual(check(source + "\nUpdated"), "REVIEW_UPDATE")
            self.assertEqual(check('---\nname: "capability-expansion"\n---\n'), "REVIEW_UPDATE")
            self.assertEqual(check("---\nname: Capability Expansion\nid: 2011\n---\n"), "CONFLICT")
            self.assertEqual(check("---\nname: custom\n---\nname: Capability Expansion"), "REVIEW_NEW")

    def test_update_alias_and_conflicting_identity(self):
        from skill_import_manager import compare_installed
        source = ROOT / "2013_SKILL_CAPABILITY_EXPANSION.md"
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            alias = root / "SKILL.md"
            alias.write_bytes(source.read_bytes())
            self.assertEqual(compare_installed(inspect_file(alias), ROOT)["integration"], "NO_CHANGE")
            changed = root / source.name
            changed.write_bytes(source.read_bytes() + b"\nnew")
            report = compare_installed(inspect_file(changed), ROOT)
            self.assertEqual(report["entries"][0]["decision"], "REVIEW_UPDATE")
            changed.write_text("id: 2011\n", encoding="utf-8")
            self.assertEqual(compare_installed(inspect_file(changed), ROOT)["status"], "BLOCKED")
            package = root / "mix.zip"
            with zipfile.ZipFile(package, "w") as z:
                z.write(alias, "SKILL.md")
                z.writestr("extra.txt", "additional material")
            self.assertEqual(compare_installed(inspect_file(package), ROOT)["integration"], "REVIEW")
            with zipfile.ZipFile(package, "a") as z:
                z.write(alias, "nested/SKILL.md")
            self.assertEqual(compare_installed(inspect_file(package), ROOT)["status"], "BLOCKED")

    def test_route_map_roundtrip_and_drift(self):
        from validate_library import sync_routes
        registry = json.loads(self.read("MODULE_REGISTRY.json"))
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            path = root / "00_LINKS.md"
            original = self.read(path.name)
            path.write_text(original.replace("Food photo,", "Other input,"), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "differs"):
                sync_routes(root, registry)
            sync_routes(root, registry, write=True)
            self.assertEqual(path.read_text(encoding="utf-8"), original)
            sync_routes(root, registry)

    def test_route_intent_coverage(self):
        from validate_library import render_routes
        registry = json.loads(self.read("MODULE_REGISTRY.json"))
        intents = registry["routes"]["intents"]
        for key in list(intents):
            saved = intents.pop(key)
            with self.subTest(key=key), self.assertRaises(ValueError):
                render_routes(registry)
            intents[key] = saved
        intents["2999"] = "Unknown"
        with self.assertRaises(ValueError):
            render_routes(registry)

    def read(self, name): return (ROOT / name).read_text(encoding="utf-8")

    def test_single_changelog_preserves_v10(self):
        logs = [p.name for p in ROOT.glob("*.md") if "changelog" in p.name.lower()]
        self.assertEqual(logs, ["9000_CHANGELOG.md"])
        history = self.read(logs[0])
        title = "## Changelog — v10.0"
        self.assertEqual(history.splitlines().count(title), 1)
        section = history.split(title, 1)[1].split("\n## ", 1)[0]
        for heading in ("Routing redesign", "Preserved", "Deployment"):
            self.assertIn("### " + heading, section.splitlines())
        self.assertEqual(sum(line.startswith("- ") for line in section.splitlines()), 9)

    def test_repository_is_consistent(self): self.assertEqual(validate(ROOT), [])
    def test_youtube_retrieval_routing_contract(self):
        system=(ROOT/"1000_SYSTEM_CONFIG.md").read_text(encoding="utf-8")
        workflow=(ROOT/"4000_WORKFLOWS.md").read_text(encoding="utf-8")
        source=(ROOT/"2010_SKILL_SOURCE_CAPTURE.md").read_text(encoding="utf-8")
        custom=(ROOT/"CHATGPT_CUSTOM_INSTRUCTIONS.md").read_text(encoding="utf-8")
        links=(ROOT/"00_LINKS.md").read_text(encoding="utf-8")
        registry=json.loads((ROOT/"MODULE_REGISTRY.json").read_text(encoding="utf-8"))
        mods={m["id"]:m for m in registry["modules"]}
        self.assertIn("2010",mods)
        self.assertEqual(mods["2010"]["status"],"active")
        self.assertTrue((ROOT/mods["2010"]["path"]).is_file())
        self.assertIn("Skill 2010 owns source-specific retrieval order",system)
        self.assertIn("yt-dlp",source)
        self.assertIn("youtube-transcript-api",source)
        self.assertIn("Skill 2010",workflow)
        handoff={r.get("target") for r in mods["2010"].get("relationships",[]) if r.get("type")=="handoff"}
        self.assertIn("2003",handoff)
        self.assertIn("paid provider reserve",source.lower())
        self.assertNotIn("vidiq_video_transcript",system+workflow)
        self.assertNotIn("vidiq_video_watch",system+workflow)
        self.assertIn("chronological event trace",source.lower())
        self.assertIn("Obtain explicit user approval before consequential side effects.",source)
        self.assertIn("never duplicate",source.lower())
        self.assertIn("source-only input triggers default capture",links.lower())
        self.assertIn("standalone youtube url",source.lower())
        self.assertIn("available transcript",source.lower())
        self.assertLessEqual(len(custom),1500)


    def test_youtube_handoff_contract_and_single_capture_status_vocabulary(self):
        source=self.read("2010_SKILL_SOURCE_CAPTURE.md")
        youtube=self.read("2003_SKILL_YOUTUBE_INTELLIGENCE.md")
        registry=json.loads((ROOT / "MODULE_REGISTRY.json").read_text(encoding="utf-8"))
        for field in ["contract_id", "contract_version", "source", "metadata", "language", "method", "coverage", "transcript", "limitations"]:
            self.assertIn(field, source)
        self.assertIn("youtube-analysis-input", source)
        self.assertIn("youtube-analysis-input", youtube)
        self.assertIn("include timestamped segments only when", source.lower())
        for status in ["CONTENT_READY", "CONTENT_PARTIAL", "CONTENT_BLOCKED"]:
            self.assertIn(status, source)
        self.assertIn("E09 END", source)
        self.assertNotIn("E09 COMPLETE", source)
        self.assertNotIn("Label extraction COMPLETE, PARTIAL, FAILED or NOT VERIFIED", source)
        self.assertEqual(next(m for m in registry["modules"] if m["id"]=="2010")["module_version"], "1.5.1")
        self.assertEqual(next(m for m in registry["modules"] if m["id"]=="2003")["module_version"], "1.5.1")

    def test_community_evidence_survives_presentation(self):
        for name in ("2003_SKILL_YOUTUBE_INTELLIGENCE.md", "2008_SKILL_RESPONSE_DESIGN.md"):
            body = self.read(name).split("youtube-community-brief v1.0", 1)[1].split("\n\n", 1)[0]
            for field in ("post_text", "media_index", "observation", "uncertainty", "provenance"):
                with self.subTest(name=name, field=field):
                    self.assertIn(field, body)
        scenarios = self.read("5000_EVALUATION_TESTS.md").splitlines()
        for case, expected in (("SRC-38", "CONTENT_PARTIAL"), ("SRC-39", "CONTENT_BLOCKED"),
                               ("SRC-40", "CONTENT_READY")):
            row, = [line for line in scenarios if line.startswith("| " + case + " |")]
            self.assertIn(expected, row)

    def test_community_contract_is_distinct_from_video_capture(self):
        # Structural contract only; actual source capture must pass live acceptance.
        source = self.read("2010_SKILL_SOURCE_CAPTURE.md")
        youtube = self.read("2003_SKILL_YOUTUBE_INTELLIGENCE.md")
        presentation = self.read("2008_SKILL_RESPONSE_DESIGN.md")
        modules = {m["id"]: m for m in json.loads(self.read("MODULE_REGISTRY.json"))["modules"]}
        self.assertIn("Never send the post URL to take_lecture_notes or get_notes", source)
        self.assertIn("expected/inspected count", source)
        self.assertIn("unknown coverage means CONTENT_PARTIAL", source)
        self.assertIn("youtube-community-input v1.0", source)
        self.assertIn("youtube-community-input v1.0", youtube)
        self.assertIn("Uninspected material media/uncertain coverage caps status at PARTIAL", youtube)
        self.assertIn("Explicit raw/full text or other format overrides condensation", presentation)
        self.assertIn("youtube-community-brief v1.0", youtube)
        self.assertIn("youtube-community-brief v1.0", presentation)
        self.assertIn("Community /post/", self.read("00_LINKS.md"))
        self.assertIn("No duplicate retrieval", self.read("4000_WORKFLOWS.md"))
        self.assertTrue(any(x.get("target") == "2003" and x.get("contract") == "youtube-community-input" for x in modules["2010"]["relationships"]))
        self.assertTrue(any(x.get("target") == "2008" and x.get("contract") == "youtube-community-brief" for x in modules["2003"]["relationships"]))
        for case in ("SRC-33", "SRC-34", "SRC-35", "SRC-36"):
            self.assertIn(case, self.read("5000_EVALUATION_TESTS.md"))

    def test_vidiq_is_analytics_provider_not_primary_transcript_source(self):
        youtube=self.read("2003_SKILL_YOUTUBE_INTELLIGENCE.md")
        links=self.read("00_LINKS.md")
        self.assertIn("installed vidIQ app", youtube)
        self.assertIn("matching native task Skill", youtube)
        self.assertIn("tool selection, schemas, credit prices", youtube)
        self.assertNotIn("vidiq_channel_stats", youtube)
        self.assertNotIn("vidiq_channel_analytics", youtube)
        self.assertIn("vidIQ", links)
        self.assertNotIn("vidIQ", self.read("1000_SYSTEM_CONFIG.md"))
        self.assertNotIn("vidIQ", self.read("GITHUB_RUNTIME.md"))
        self.assertNotIn("vidIQ", self.read("CHATGPT_CUSTOM_INSTRUCTIONS.md"))
        self.assertIn("matching task Skill", self.read("1000_SYSTEM_CONFIG.md"))

    def test_user_supplied_capture_bundle_is_active_fallback_before_paid_provider(self):
        source=self.read("2010_SKILL_SOURCE_CAPTURE.md")
        core=self.read("1000_SYSTEM_CONFIG.md")
        runtime=self.read("GITHUB_RUNTIME.md")
        registry=json.loads((ROOT / "MODULE_REGISTRY.json").read_text(encoding="utf-8"))
        self.assertIn("Capture Bundle policy — Option B selected", source)
        self.assertIn("user-supplied/authorized Capture Bundle", source)
        self.assertIn("manifest/index", source)
        self.assertIn("never execute scripts, binaries or macros", source)
        self.assertLess(source.index("inspect a user-supplied/authorized Capture Bundle"), source.index("consider a paid transcript or visual-analysis provider"))
        self.assertNotIn("PENDING USER", source)
        self.assertNotIn("pending the owner's decision", core)
        self.assertNotIn("pending the owner's decision", runtime)
        purpose=next(m for m in registry["modules"] if m["id"]=="2010")["purpose"]
        self.assertIn("capture bundle", purpose.lower())

    def test_side_effect_approval_policy_is_consistent_and_validator_enforced(self):
        phrase="Obtain explicit user approval before consequential side effects."
        self.assertIn(phrase,self.read("1000_SYSTEM_CONFIG.md"))
        self.assertIn("explicit user approval",self.read("CHATGPT_CUSTOM_INSTRUCTIONS.md").lower())
        files=["1000_SYSTEM_CONFIG.md","README.md","00_LINKS.md","1002_DEPENDENCY_CHANGE_PROTOCOL.md",
               "RELEASE_MANAGEMENT.md","SKILL_SCHEMA.md","5000_EVALUATION_TESTS.md","9000_CHANGELOG.md","MODULE_REGISTRY.json"]
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            for name in files:
                shutil.copy2(ROOT/name,root/name)
            core=root/"1000_SYSTEM_CONFIG.md"
            core.write_text(core.read_text(encoding="utf-8").replace(phrase,"No approval wording."),encoding="utf-8")
            registry=json.loads((root/"MODULE_REGISTRY.json").read_text(encoding="utf-8"))
            errors=validate_release_integrity(root,registry)
            self.assertTrue(any("Approval policy drift in 1000_SYSTEM_CONFIG.md" in e for e in errors))

    def test_architect_clickbait_evidence_contract(self):
        youtube=(ROOT/"2003_SKILL_YOUTUBE_INTELLIGENCE.md").read_text(encoding="utf-8")
        architect=(ROOT/"3004_PROFILE_SEMANTIC_BURNING_ARCHITECT.md").read_text(encoding="utf-8")
        for marker in ["Architect mode","2010 Source Capture","coverage","clickbait"]:
            self.assertIn(marker.lower(),youtube.lower())
        for marker in ["3 блока по умолчанию","максимум 4","Clickbait Core","Evidence Core","не выдумывай","меньше секций и воды"]:
            self.assertIn(marker.lower(),architect.lower())
        self.assertIn("prefer three sections by default",youtube.lower())
        self.assertIn("fourth final-shot/action section only when",youtube.lower())

    def test_kitchen_profile_restored_ux_and_time_feasibility(self):
        profile=(ROOT/"3000_PROFILE_KITCHEN_ASSISTANT.md").read_text(encoding="utf-8")
        cooking=(ROOT/"2011_SKILL_COOKING_EXECUTION.md").read_text(encoding="utf-8")
        for marker in ["### 1. РЕЦЕПТ","### 2. СПИСОК ПОКУПОК","### 3. ИНСТРУМЕНТЫ","### 4. ЦЕНА / ПИТАНИЕ / ПОРЦИИ","По умолчанию ровно 5 шагов","\x60\x60\x60text","Купить продукты на <название блюда> today #ВАЖНО","- Купить"]:
            self.assertIn(marker,profile)
        for marker in ["METHOD-FIRST TIME ESTIMATION — REQUIRED","critical path","parallel","safe alternative","prerequisite","There is no universal minimum duration","Do not average","heating-up time","doneness cue"]:
            self.assertIn(marker.lower(),cooking.lower())

    def test_cooking_timing_regressions_are_declared(self):
        tests=(ROOT/"5000_EVALUATION_TESTS.md").read_text(encoding="utf-8")
        for marker in ["COOK-15","COOK-16","COOK-17","COOK-18","COOK-19","TIME-05","TIME-06","TIME-07","KITCHEN-32-04"]:
            self.assertIn(marker,tests)
        self.assertIn("no per-step image requirement",tests.lower())

    def test_evidence_based_execution_claims(self):
        system=(ROOT/"1000_SYSTEM_CONFIG.md").read_text(encoding="utf-8")
        workflow=(ROOT/"4000_WORKFLOWS.md").read_text(encoding="utf-8")
        for marker in ["TOOL INVOKED","FETCHED","READ","APPLIED","VERIFIED"]:
            self.assertIn(marker,system)
        self.assertIn("unknown",system.lower())
        self.assertIn("not run",system.lower())
        self.assertIn("output resemblance does not prove verification",system.lower())
        self.assertIn("never fabricate logs",system.lower())

    def test_github_actions_api_check_is_not_mislabeled_as_chatgpt_connector(self):
        workflow=(ROOT/".github/workflows/ci.yml").read_text(encoding="utf-8")
        contract=(ROOT/"tests/test_github_connector_contract.py").read_text(encoding="utf-8")
        self.assertIn("GitHub API retrieval contract",workflow)
        self.assertNotIn("@GitHub connector retrieval contract",workflow)
        self.assertIn("GITHUB_TOKEN missing",contract)
        self.assertNotIn("skipTest",contract)
        self.assertIn("does not invoke the ChatGPT",contract)

    def test_personalization_skill_is_indexed(self): self.assertIn("2009_SKILL_CHATGPT_PERSONALIZATION.md", indexed_modules(ROOT))
    def test_response_design_skill_is_indexed(self): self.assertIn("2008_SKILL_RESPONSE_DESIGN.md", indexed_modules(ROOT))
    def test_cooking_skill_is_indexed(self): self.assertIn("2011_SKILL_COOKING_EXECUTION.md", indexed_modules(ROOT))
    def test_bootstrap_protocol_is_core_not_a_module(self):
        self.assertTrue((ROOT / "CORE_IMPORT_PROTOCOL.md").is_file())
        self.assertNotIn("CORE_IMPORT_PROTOCOL.md", indexed_modules(ROOT))
    def test_registry_covers_every_module(self):
        registry=json.loads((ROOT/"MODULE_REGISTRY.json").read_text(encoding="utf-8"))
        actual={p.name for p in ROOT.iterdir() if p.is_file() and p.name[:1] in "23" and p.name.endswith(".md") and len(p.name)>5}
        self.assertEqual({item["path"] for item in registry["modules"]},actual)
    def test_core_validator_runs_with_zero_extensions(self):
        names = CORE_REQUIRED_FILES
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            for name in names:
                target=root/name
                target.parent.mkdir(parents=True,exist_ok=True)
                shutil.copy2(ROOT/name,target)
            (root/"00_LINKS.md").write_text("# Empty index\n",encoding="utf-8")
            (root/"MODULE_REGISTRY.json").write_text(json.dumps({"modules":[]}),encoding="utf-8")
            self.assertEqual(validate(root,require_extensions=False),[])
            for name in names + ["MODULE_REGISTRY.json"]:
                with self.subTest(missing_required_file=name):
                    target = root / name
                    original = target.read_bytes()
                    try:
                        target.unlink()
                        self.assertIn(f"Missing required file: {name}", validate(root, require_extensions=False))
                    finally:
                        target.write_bytes(original)
    def test_missing_index_is_reported_not_raised(self):
        with tempfile.TemporaryDirectory() as tmp:
            errors=validate(Path(tmp),require_extensions=False)
            self.assertTrue(any("Missing required file: 00_LINKS.md" in e for e in errors))
    def test_literal_escaped_newline_is_detected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            (root/"00_LINKS.md").write_text("# broken\\\\nline",encoding="utf-8")
            errors=validate(root,require_extensions=False)
            self.assertTrue(any("Literal escaped newline found in 00_LINKS.md" in e for e in errors))
    def test_dependency_cycle_is_detected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            (root/"00_LINKS.md").write_text("# 2000_SKILL_A.md\n# 2001_SKILL_B.md\n",encoding="utf-8")
            for name in ["2000_SKILL_A.md","2001_SKILL_B.md"]: (root/name).write_text("# module",encoding="utf-8")
            data={"modules":[
                {"id":"2000","path":"2000_SKILL_A.md","name":"A","type":"skill","purpose":"A","route_when":"A","dependencies":["2001_SKILL_B.md"],"status":"active"},
                {"id":"2001","path":"2001_SKILL_B.md","name":"B","type":"skill","purpose":"B","route_when":"B","dependencies":["2000_SKILL_A.md"],"status":"active"}]}
            (root/"MODULE_REGISTRY.json").write_text(json.dumps(data),encoding="utf-8")
            self.assertTrue(any("cycle" in e.lower() for e in validate(root,require_extensions=False)))



    def test_chatgpt_native_capability_intelligence_contract(self):
        system=self.read("1000_SYSTEM_CONFIG.md")
        runtime=self.read("GITHUB_RUNTIME.md")
        reminder=self.read("docs/ARCHITECTURE_REMINDER.md")
        evaluation=self.read("5000_EVALUATION_TESTS.md")
        custom=self.read("CHATGPT_CUSTOM_INSTRUCTIONS.md")
        self.assertIn("## 2. Capability and operation model", system)
        self.assertIn("actually exposed in the current conversation environment", system)
        self.assertIn("do not claim a complete account inventory", system.lower())
        self.assertIn("not a deployed scheduler", system)
        self.assertIn("ChatGPT-native Capability Intelligence", runtime)
        self.assertIn("A Skill is a method", reminder)
        self.assertIn("CINT-01", evaluation)
        self.assertIn("CINT-15", evaluation)
        self.assertIn("CAPABILITY:", custom)
        self.assertLessEqual(len(custom), 1500)

    def test_no_non_deployed_api_or_mcp_runtime_artifacts(self):
        self.assertFalse((ROOT/"runtime").exists())
        self.assertFalse((ROOT/"requirements-runtime.txt").exists())
        self.assertFalse((ROOT/"docs/AUTO_RUNTIME_ARCHITECTURE.md").exists())
        runtime=self.read("GITHUB_RUNTIME.md")
        readme=self.read("README.md")
        self.assertNotIn("MCPToolProvider", runtime+readme)
        self.assertNotIn("OpenAIResponsesPlanner", runtime+readme)
        self.assertIn("does not ship or require", readme)

    def test_capability_expansion_is_explicit_only_and_research_only(self):
        skill=self.read("2013_SKILL_CAPABILITY_EXPANSION.md")
        self.assertIn("activation_policy: explicit_only", skill)
        self.assertIn("performs public research and recommendations only", skill)
        self.assertIn("does not set up MCP clients/servers", skill)
        self.assertNotIn("MCP servers", skill)

    def test_execution_ledger_markers_exclude_task_completion(self):
        system=self.read("1000_SYSTEM_CONFIG.md")
        tests=self.read("5000_EVALUATION_TESTS.md")
        for marker in ["DISCOVERED","FETCHED","READ","APPLIED","VERIFIED"]:
            self.assertIn(marker,system)
        for marker in ["SUCCESS","PARTIAL","BLOCKED","FAILED","NOT_APPLICABLE"]:
            self.assertIn(marker,system)
        self.assertIn("ARCH-FIX-14",tests)
        self.assertIn("COMPLETE is a lifecycle stage, not a task outcome",system)



class DevContainerValidationTests(unittest.TestCase):
    def test_repository_devcontainer_is_valid(self):
        from validate_devcontainer import validate as validate_devcontainer
        self.assertEqual(validate_devcontainer(ROOT / ".devcontainer" / "devcontainer.json"), [])

    def test_devcontainer_rejects_missing_python_image(self):
        from validate_devcontainer import validate as validate_devcontainer
        with tempfile.TemporaryDirectory() as tmp:
            config = Path(tmp) / "devcontainer.json"
            config.write_text(json.dumps({"name": "test", "image": "ubuntu:latest", "remoteUser": "vscode"}), encoding="utf-8")
            self.assertTrue(any("must provide Python" in error for error in validate_devcontainer(config)))

class DependencyGraphRegressionTests(unittest.TestCase):
    def module(self, mid, path, **extra):
        return {"id":mid,"path":path,"name":mid,"type":"skill" if mid.startswith("2") else "profile",
                "purpose":"test","route_when":"test","dependencies":[],"status":"active",**extra}
    def test_legacy_registry_without_v2_fields_is_valid(self):
        self.assertEqual(validate_registry({"modules":[self.module("2001","2001_A.md")]}), [])

    def test_dependency_chain_10000_nodes_does_not_recurse(self):
        modules=[]
        for i in range(10000):
            path=f"2000_NODE_{i:05d}.md"
            deps=[f"2000_NODE_{i+1:05d}.md"] if i < 9999 else []
            modules.append(self.module(f"2{i:03d}",path,dependencies=deps))
        self.assertEqual(validate_registry({"modules":modules}), [])

    def test_long_dependency_cycle_is_reported_without_recursion(self):
        modules=[]
        for i in range(1500):
            path=f"2000_CYCLE_{i:04d}.md"
            target=f"2000_CYCLE_{(i+1)%1500:04d}.md"
            modules.append(self.module(f"2{i:03d}",path,dependencies=[target]))
        errors=validate_registry({"modules":modules})
        self.assertTrue(any("Hard dependency cycle:" in e for e in errors))
    def test_missing_hard_dependency_is_rejected(self):
        self.assertTrue(any("Unresolved dependency" in x for x in validate_registry({"modules":[self.module("2001","2001_A.md",dependencies=["2002_B.md"])]})))
    def test_hard_cycle_reports_path(self):
        data={"modules":[self.module("2001","2001_A.md",dependencies=["2002_B.md"]),self.module("2002","2002_B.md",dependencies=["2001_A.md"])]}
        self.assertTrue(any("2001_A.md -> 2002_B.md -> 2001_A.md" in x for x in validate_registry(data)))
    def test_valid_handoff_is_not_hard_dependency(self):
        data={"modules":[self.module("2010","2010_CAPTURE.md",relationships=[{"target":"2003","type":"handoff"}]),self.module("2003","2003_YOUTUBE.md")]}
        self.assertEqual(validate_registry(data), [])
    def test_unknown_relationship_type_rejected(self):
        data={"modules":[self.module("2010","2010_A.md",relationships=[{"target":"2003","type":"magic"}]),self.module("2003","2003_B.md")]}
        self.assertTrue(any("Unknown relationship type" in x for x in validate_registry(data)))
    def test_relationship_types_match_schema_validator_and_change_protocol(self):
        schema=(ROOT/"SKILL_SCHEMA.md").read_text(encoding="utf-8")
        protocol=(ROOT/"1002_DEPENDENCY_CHANGE_PROTOCOL.md").read_text(encoding="utf-8")
        graph=(ROOT/"scripts/dependency_graph.py").read_text(encoding="utf-8")
        for kind in ("handoff","conditional","context","contract","reference","test"):
            self.assertIn(kind, schema)
            self.assertIn(kind, protocol)
            self.assertIn(f'"{kind}"', graph)

    def test_missing_relationship_target_rejected(self):
        self.assertTrue(any("Unresolved relationship target" in x for x in validate_registry({"modules":[self.module("2010","2010_A.md",relationships=[{"target":"2999","type":"handoff"}])]})))
    def test_conditional_requires_when(self):
        data={"modules":[self.module("2010","2010_A.md",relationships=[{"target":"2003","type":"conditional"}]),self.module("2003","2003_B.md")]}
        self.assertTrue(any("requires non-empty when" in x for x in validate_registry(data)))
    def test_contract_relationship_requires_identifier_and_version(self):
        data={"modules":[self.module("2010","2010_A.md",relationships=[{"target":"2003","type":"contract"}]),self.module("2003","2003_B.md")]}
        errors=validate_registry(data)
        self.assertTrue(any("requires non-empty contract identifier" in x for x in errors))
        self.assertTrue(any("requires a version" in x for x in errors))

    def test_contract_relationship_requires_version(self):
        data={"modules":[self.module("2010","2010_A.md",relationships=[{"target":"2003","type":"contract","contract":"recipe-plan"}]),self.module("2003","2003_B.md")]}
        self.assertTrue(any("Contract relationship requires a version" in x for x in validate_registry(data)))

    def test_contract_relationship_with_identifier_and_version_is_valid(self):
        data={"modules":[self.module("2010","2010_A.md",relationships=[{"target":"2003","type":"contract","contract":"recipe-plan","version":"1.0.0"}]),self.module("2003","2003_B.md")]}
        self.assertEqual(validate_registry(data), [])

    def test_invalid_contract_version_rejected(self):
        data={"modules":[self.module("2010","2010_A.md",relationships=[{"target":"2003","type":"handoff","contract":"x","version":"latest"}]),self.module("2003","2003_B.md")]}
        self.assertTrue(any("Invalid contract version" in x for x in validate_registry(data)))
    def test_module_semver_rejected(self):
        self.assertTrue(any("Invalid module_version" in x for x in validate_registry({"modules":[self.module("2001","2001_A.md",module_version="v1")]})))
    def test_capability_ambiguity_rejected(self):
        data={"modules":[self.module("2001","2001_A.md",requires_capabilities=["browser"]),self.module("2002","2002_B.md",provides=["browser"]),self.module("2003","2003_C.md",provides=["browser"])]}
        self.assertTrue(any("Ambiguous capability provider" in x for x in validate_registry(data)))
    def test_transitive_reverse_impact_closure(self):
        data={"modules":[self.module("2001","A.md"),self.module("2002","B.md",relationships=[{"target":"2001","type":"handoff"}]),self.module("2003","C.md",dependencies=["B.md"])]}
        self.assertEqual(set(analyze_impact(data,{"A.md"})["impacted"]),{"B.md","C.md"})
    def test_no_impact_is_empty(self):
        data={"modules":[self.module("2001","A.md"),self.module("2002","B.md")]}
        self.assertEqual(analyze_impact(data,{"A.md"})["impacted"],[])
    def test_non_hard_cycle_is_allowed(self):
        data={"modules":[self.module("2001","A.md",relationships=[{"target":"2002","type":"handoff"}]),self.module("2002","B.md",relationships=[{"target":"2001","type":"context"}])]}
        self.assertEqual(validate_registry(data), [])


class SkillImportManagerTests(unittest.TestCase):
    def test_corrupt_compressed_stream_is_blocked_not_raised(self):
        with tempfile.TemporaryDirectory() as tmp:
            archive_path=Path(tmp)/"broken.zip"
            with zipfile.ZipFile(archive_path,"w",compression=zipfile.ZIP_DEFLATED) as archive:
                archive.writestr("payload.txt","safe text")
            with patch.object(zipfile.ZipFile,"read",side_effect=zlib.error("corrupt stream")):
                report=inspect_zip(archive_path)
            self.assertEqual(report["status"],"BLOCKED")
            self.assertTrue(any("zlib.error" in issue for issue in report["issues"]))

    def test_truncated_stream_is_blocked_not_raised(self):
        with tempfile.TemporaryDirectory() as tmp:
            archive_path=Path(tmp)/"truncated.zip"
            with zipfile.ZipFile(archive_path,"w",compression=zipfile.ZIP_DEFLATED) as archive:
                archive.writestr("payload.txt","safe text")
            with patch.object(zipfile.ZipFile,"read",side_effect=EOFError("truncated stream")):
                report=inspect_zip(archive_path)
            self.assertEqual(report["status"],"BLOCKED")
            self.assertTrue(any("EOFError" in issue for issue in report["issues"]))


    def test_utf8_markdown_is_ready_for_content_review(self):
        with tempfile.TemporaryDirectory() as tmp:
            source=Path(tmp)/"2001_SKILL_TEST.md"
            source.write_text("---\nid: 2001\n---\n# Test",encoding="utf-8")
            report=inspect_file(source)
            self.assertEqual(report["status"],"READY_FOR_CONTENT_REVIEW")
            self.assertEqual(report["entries"][0]["declared_module_id"],"2001")

    def test_zip_traversal_is_blocked_without_extraction(self):
        import zipfile
        with tempfile.TemporaryDirectory() as tmp:
            source=Path(tmp)/"unsafe.zip"
            with zipfile.ZipFile(source,"w") as archive:
                archive.writestr("../escape.md","# unsafe")
            report=inspect_zip(source)
            self.assertEqual(report["status"],"BLOCKED")
            self.assertFalse(report.get("security",{}).get("extracted_to_disk",True))

    def test_zip_package_is_only_preflighted(self):
        import zipfile
        with tempfile.TemporaryDirectory() as tmp:
            source=Path(tmp)/"skill.zip"
            with zipfile.ZipFile(source,"w",compression=zipfile.ZIP_STORED) as archive:
                archive.writestr("2001_SKILL_TEST.md","---\nid: 2001\n---\n# Test")
            report=inspect_zip(source)
            self.assertEqual(report["status"],"READY_FOR_CONTENT_REVIEW")
            self.assertFalse(report["security"]["executed_imported_code"])
            self.assertEqual(len(report["entries"][0]["sha256"]),64)

    def test_unsupported_binary_single_file_is_blocked(self):
        with tempfile.TemporaryDirectory() as tmp:
            source=Path(tmp)/"payload.bin"
            source.write_bytes(b"\\x00\\xff")
            self.assertEqual(inspect_file(source)["status"],"BLOCKED")


    def test_registry_v3_is_metadata_only_with_explicit_compatibility(self):
        registry=json.loads((ROOT / "MODULE_REGISTRY.json").read_text(encoding="utf-8"))
        self.assertEqual(registry["schema_version"],3)
        self.assertNotIn("skillrun",registry)
        self.assertEqual(len(registry["modules"]),23)
        for module in registry["modules"]:
            self.assertNotIn("route_when",module)
            self.assertEqual(module["compatibility"]["status"],"unverified")

    def test_registry_v3_rejects_router_and_tool_configuration(self):
        from dependency_graph import validate_registry
        registry=json.loads((ROOT / "MODULE_REGISTRY.json").read_text(encoding="utf-8"))
        bad_route=json.loads(json.dumps(registry))
        bad_route["modules"][0]["route_when"]="should not exist"
        self.assertTrue(any("Semantic routing belongs in 00_LINKS.md" in e for e in validate_registry(bad_route)))
        bad_tool=json.loads(json.dumps(registry))
        bad_tool["skillrun"]={"routes":{}}
        self.assertTrue(any("move skillrun contracts into their owning Skill" in e for e in validate_registry(bad_tool)))
        bad_compat=json.loads(json.dumps(registry))
        del bad_compat["modules"][0]["compatibility"]
        self.assertTrue(any("requires compatibility metadata" in e for e in validate_registry(bad_compat)))

class ReleaseIntegrityTests(unittest.TestCase):
    def test_current_release_headers_match_registry(self):
        registry=json.loads((ROOT/"MODULE_REGISTRY.json").read_text(encoding="utf-8"))
        self.assertRegex(registry["runtime_version"],r"^\d+\.\d+\.\d+$")
        from validate_library import validate_release_integrity
        self.assertEqual(validate_release_integrity(ROOT,registry),[])
    def test_stale_readme_version_is_rejected(self):
        registry=json.loads((ROOT/"MODULE_REGISTRY.json").read_text(encoding="utf-8"))
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            for name in CORE_REQUIRED_FILES:
                (root/name).parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(ROOT/name, root/name)
            self.assertEqual(validate_release_integrity(root, registry), [])
            (root/"README.md").write_text("# ChatGPT Skills Library v21\\n",encoding="utf-8")
            errors=validate_release_integrity(root,registry)
            self.assertTrue(any("README.md" in error for error in errors))

    def test_custom_instructions_version_marker_is_enforced(self):
        registry=json.loads((ROOT/"MODULE_REGISTRY.json").read_text(encoding="utf-8"))
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            ci=ROOT/"CHATGPT_CUSTOM_INSTRUCTIONS.md"
            shutil.copy2(ci,root/"CHATGPT_CUSTOM_INSTRUCTIONS.md")
            (root/"CHATGPT_CUSTOM_INSTRUCTIONS.md").write_text(
                ci.read_text(encoding="utf-8").replace("GLOBAL RUNTIME V"+".".join(registry["runtime_version"].split(".")[:2]),"GLOBAL RUNTIME V0.0"),
                encoding="utf-8")
            errors=validate_release_integrity(root,registry)
            self.assertTrue(any("CHATGPT_CUSTOM_INSTRUCTIONS.md" in error for error in errors))

    def test_release_protocols_are_core_files(self):
        self.assertTrue((ROOT/"1002_DEPENDENCY_CHANGE_PROTOCOL.md").is_file())
        self.assertTrue((ROOT/"RELEASE_MANAGEMENT.md").is_file())
    def test_custom_instructions_remain_within_limit(self):
        self.assertLessEqual(len((ROOT/"CHATGPT_CUSTOM_INSTRUCTIONS.md").read_text(encoding="utf-8")),1500)

if __name__ == "__main__": unittest.main()
