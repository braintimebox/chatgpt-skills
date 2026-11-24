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
from validate_library import indexed_modules, validate, validate_release_integrity
from dependency_graph import validate_registry, analyze_impact
from skill_import_manager import inspect_file, inspect_zip

class LibraryValidationTests(unittest.TestCase):
    def read(self, name): return (ROOT / name).read_text(encoding="utf-8")

    def test_repository_is_consistent(self): self.assertEqual(validate(ROOT), [])
    def test_youtube_retrieval_routing_contract(self):
        system=(ROOT/"1000_SYSTEM_CONFIG.md").read_text(encoding="utf-8")
        workflow=(ROOT/"4000_WORKFLOWS.md").read_text(encoding="utf-8")
        source=(ROOT/"2010_SKILL_SOURCE_CAPTURE.md").read_text(encoding="utf-8")
        custom=(ROOT/"CHATGPT_CUSTOM_INSTRUCTIONS.md").read_text(encoding="utf-8")
        self.assertIn("Skill 2010 owns source-specific retrieval order",system)
        self.assertIn("yt-dlp",source)
        self.assertIn("youtube-transcript-api",source)
        self.assertIn("Skill 2010",workflow)
        self.assertIn("paid provider reserve",source.lower())
        self.assertNotIn("vidiq_video_transcript",system+workflow)
        self.assertNotIn("vidiq_video_watch",system+workflow)
        self.assertIn("chronological process trace",workflow)
        self.assertIn("Obtain explicit user approval before consequential side effects.",source)
        self.assertIn("never duplicate",source.lower())
        self.assertLessEqual(len(custom),1500)


    def test_youtube_handoff_contract_and_single_capture_status_vocabulary(self):
        source=self.read("2010_SKILL_SOURCE_CAPTURE.md")
        youtube=self.read("2003_SKILL_YOUTUBE_INTELLIGENCE.md")
        registry=json.loads(self.read("MODULE_REGISTRY.json"))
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
        self.assertEqual(next(m for m in registry["modules"] if m["id"]=="2010")["module_version"], "1.3.0")
        self.assertEqual(next(m for m in registry["modules"] if m["id"]=="2003")["module_version"], "1.4.0")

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
        self.assertIn("native task Skill", self.read("4000_WORKFLOWS.md"))

    def test_user_supplied_capture_bundle_is_active_fallback_before_paid_provider(self):
        source=self.read("2010_SKILL_SOURCE_CAPTURE.md")
        core=self.read("1000_SYSTEM_CONFIG.md")
        runtime=self.read("GITHUB_RUNTIME.md")
        registry=json.loads(self.read("MODULE_REGISTRY.json"))
        self.assertIn("Capture Bundle policy — Option B selected", source)
        self.assertIn("user-supplied/authorized Capture Bundle", source)
        self.assertIn("manifest/index", source)
        self.assertIn("never execute scripts, binaries or macros", source)
        self.assertLess(source.index("inspect a user-supplied/authorized Capture Bundle"), source.index("consider a paid transcript or visual-analysis provider"))
        self.assertNotIn("PENDING USER", source)
        self.assertNotIn("pending the owner's decision", core)
        self.assertNotIn("pending the owner's decision", runtime)
        purpose=next(m for m in registry["modules"] if m["id"]=="2010")["purpose"]
        self.assertIn("user-supplied Capture Bundles", purpose)

    def test_side_effect_approval_policy_is_consistent_and_validator_enforced(self):
        phrase="Obtain explicit user approval before consequential side effects."
        files=["CHATGPT_CUSTOM_INSTRUCTIONS.md","1000_SYSTEM_CONFIG.md","GITHUB_RUNTIME.md","4000_WORKFLOWS.md",
               "2003_SKILL_YOUTUBE_INTELLIGENCE.md","2010_SKILL_SOURCE_CAPTURE.md","2011_SKILL_COOKING_EXECUTION.md",
               "2012_SKILL_TICKTICK_EXECUTION.md","2013_SKILL_CAPABILITY_EXPANSION.md"]
        for name in files:
            self.assertIn(phrase,self.read(name),name)
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            for name in files + ["README.md","00_LINKS.md","1002_DEPENDENCY_CHANGE_PROTOCOL.md",
                                 "RELEASE_MANAGEMENT.md","SKILL_SCHEMA.md","5000_EVALUATION_TESTS.md","9000_CHANGELOG.md","MODULE_REGISTRY.json"]:
                shutil.copy2(ROOT/name,root/name)
            ci=root/"CHATGPT_CUSTOM_INSTRUCTIONS.md"
            ci.write_text(ci.read_text(encoding="utf-8").replace(phrase,"No approval wording."),encoding="utf-8")
            registry=json.loads((root/"MODULE_REGISTRY.json").read_text(encoding="utf-8"))
            errors=validate_release_integrity(root,registry)
            self.assertTrue(any("Approval policy drift in CHATGPT_CUSTOM_INSTRUCTIONS.md" in e for e in errors))

    def test_architect_clickbait_evidence_contract(self):
        youtube=(ROOT/"2003_SKILL_YOUTUBE_INTELLIGENCE.md").read_text(encoding="utf-8")
        architect=(ROOT/"3004_PROFILE_SEMANTIC_BURNING_ARCHITECT.md").read_text(encoding="utf-8")
        for marker in ["Architect mode","2010 Source Capture","coverage","clickbait"]:
            self.assertIn(marker.lower(),youtube.lower())
        for marker in ["3 блока по умолчанию","максимум 4","Clickbait Core","Evidence Core","не выдумывай","меньше секций и воды"]:
            self.assertIn(marker.lower(),architect.lower())
        self.assertIn("prefer three sections by default",youtube.lower())
        self.assertIn("fourth final-shot/action section only when",youtube.lower())

    def test_kitchen_skill_profile_shared_contract_and_artifact_pipeline(self):
        profile=self.read("3000_PROFILE_KITCHEN_ASSISTANT.md")
        cooking=self.read("2011_SKILL_COOKING_EXECUTION.md")
        links=self.read("00_LINKS.md")
        registry=json.loads(self.read("MODULE_REGISTRY.json"))
        for marker in ["kitchen-recipe-presentation","version 1.0.0","locked RecipePlan","sole owner of culinary truth","MUST NOT silently change"]:
            self.assertIn(marker.lower(),cooking.lower())
        for marker in ["Skill 2011","presentation/artifact consumer","png","список покупок в чате","pdf не создавай автоматически","одной и той же версии RecipePlan","не сокращай количество мяса","не убирай важные ингредиенты"]:
            self.assertIn(marker.lower(),profile.lower())
        self.assertIn("kitchen-recipe-presentation",links.lower())
        a=next(m for m in registry["modules"] if m["id"]=="2011")
        b=next(m for m in registry["modules"] if m["id"]=="3000")
        self.assertEqual(a["module_version"],"1.4.1")
        self.assertEqual(b["module_version"],"1.4.2")
        self.assertEqual(a["relationships"][0]["contract"],"kitchen-recipe-presentation")
        self.assertEqual(b["relationships"][0]["contract"],"kitchen-recipe-presentation")
        self.assertEqual(a["relationships"][0]["version"],b["relationships"][0]["version"])
        for marker in ["METHOD-FIRST TIME ESTIMATION — REQUIRED","critical path","parallel","safe alternative","prerequisite","There is no universal minimum duration","Do not average","heating-up time","doneness cue"]:
            self.assertIn(marker.lower(),cooking.lower())

    def test_kitchen_assistant_40_acceptance_cases_are_declared(self):
        ev=self.read("5000_EVALUATION_TESTS.md")
        for marker in ["KITCHEN-40-01","KITCHEN-40-02","KITCHEN-40-03","KITCHEN-40-04","KITCHEN-40-05","KITCHEN-40-06","KITCHEN-40-07","KITCHEN-40-08","KITCHEN-40-09","KITCHEN-40-10"]:
            self.assertIn(marker,ev)
        profile=self.read("3000_PROFILE_KITCHEN_ASSISTANT.md")
        self.assertIn("не сокращай количество мяса",profile.lower())
        self.assertIn("не убирай важные ингредиенты",profile.lower())
        self.assertIn("never means silently reducing/removing meat",cooking.lower())

    def test_kitchen_assistant_user_preferences_are_contextual_not_universal(self):
        profile=self.read("3000_PROFILE_KITCHEN_ASSISTANT.md").lower()
        self.assertIn("контекст пользовательских предпочтений",profile)
        self.assertIn("мягкие сигналы, не универсальные правила",profile)
        self.assertIn("сметана",profile)
        self.assertIn("18%",profile)
        self.assertIn("фасоль",profile)
        self.assertIn("pomidory krojone",profile)
        self.assertIn("не исключай ингредиент без согласования",profile)

    def test_cooking_timing_regressions_are_declared(self):
        tests=(ROOT/"5000_EVALUATION_TESTS.md").read_text(encoding="utf-8")
        for marker in ["COOK-15","COOK-16","COOK-17","COOK-18","COOK-19","TIME-05","TIME-06","TIME-07","KITCHEN-32-04"]:
            self.assertIn(marker,tests)
        self.assertIn("no per-step image requirement",tests.lower())

    def test_evidence_based_execution_claims(self):
        system=(ROOT/"1000_SYSTEM_CONFIG.md").read_text(encoding="utf-8")
        workflow=(ROOT/"4000_WORKFLOWS.md").read_text(encoding="utf-8")
        for marker in ["TOOL INVOKED","FETCHED","READ","APPLIED","VERIFIED","UNKNOWN","NOT RUN"]:
            self.assertIn(marker,system)
        self.assertIn("output resemblance does not prove verification",workflow.lower())
        self.assertIn("never fabricate logs",workflow.lower())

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
        names=["README.md","00_LINKS.md","scripts/skill_import_manager.py","CHATGPT_CUSTOM_INSTRUCTIONS.md","GITHUB_RUNTIME.md","1000_SYSTEM_CONFIG.md","1001_PROJECT_ROUTER.md","CORE_IMPORT_PROTOCOL.md","REPOSITORY_CONTRACT.md","SKILL_SCHEMA.md","IMPORT_VALIDATION.md","IMPORT_TESTS.md","1002_DEPENDENCY_CHANGE_PROTOCOL.md","RELEASE_MANAGEMENT.md","4000_WORKFLOWS.md","5000_EVALUATION_TESTS.md","6000_GLOSSARY_COMPATIBILITY.md"]
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            for name in names:
                target=root/name
                target.parent.mkdir(parents=True,exist_ok=True)
                shutil.copy2(ROOT/name,target)
            (root/"00_LINKS.md").write_text("# Empty index\n",encoding="utf-8")
            (root/"MODULE_REGISTRY.json").write_text(json.dumps({"modules":[]}),encoding="utf-8")
            self.assertEqual(validate(root,require_extensions=False),[])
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
        self.assertIn("## CAPABILITY INTELLIGENCE", system)
        self.assertIn("actually exposed in the current conversation environment", system)
        self.assertIn("not claim a complete inventory", system)
        self.assertIn("custom Python orchestrator", system)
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
        self.assertIn("ROUTED → FETCHED → READ → APPLIED → VERIFIED", system)
        self.assertIn("COMPLETE is a separate task outcome", system)
        gate=tests.split("## Execution ledger and completion",1)[1].split("\n## ",1)[0]
        self.assertIn("COMPLETE is a separate task outcome", gate)
        self.assertNotIn("VERIFIED/COMPLETE", gate)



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
    def test_missing_relationship_target_rejected(self):
        self.assertTrue(any("Unresolved relationship target" in x for x in validate_registry({"modules":[self.module("2010","2010_A.md",relationships=[{"target":"2999","type":"handoff"}])]})))
    def test_conditional_requires_when(self):
        data={"modules":[self.module("2010","2010_A.md",relationships=[{"target":"2003","type":"conditional"}]),self.module("2003","2003_B.md")]}
        self.assertTrue(any("requires non-empty when" in x for x in validate_registry(data)))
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
            for name in ["README.md","00_LINKS.md","1000_SYSTEM_CONFIG.md","1001_PROJECT_ROUTER.md","GITHUB_RUNTIME.md","4000_WORKFLOWS.md","5000_EVALUATION_TESTS.md","9000_CHANGELOG.md","1002_DEPENDENCY_CHANGE_PROTOCOL.md","RELEASE_MANAGEMENT.md"]:
                shutil.copy2(ROOT/name,root/name)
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
