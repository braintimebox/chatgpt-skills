import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from validate_library import indexed_modules, validate, validate_release_integrity
from dependency_graph import validate_registry, analyze_impact

class LibraryValidationTests(unittest.TestCase):
    def test_repository_is_consistent(self): self.assertEqual(validate(ROOT), [])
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
        names=["00_LINKS.md","CHATGPT_CUSTOM_INSTRUCTIONS.md","GITHUB_RUNTIME.md","1000_SYSTEM_CONFIG.md","1001_PROJECT_ROUTER.md","CORE_IMPORT_PROTOCOL.md","REPOSITORY_CONTRACT.md","SKILL_SCHEMA.md","IMPORT_VALIDATION.md","IMPORT_TESTS.md","1002_DEPENDENCY_CHANGE_PROTOCOL.md","RELEASE_MANAGEMENT.md","4000_WORKFLOWS.md","5000_EVALUATION_TESTS.md","6000_GLOSSARY_COMPATIBILITY.md"]
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            for name in names: shutil.copy2(ROOT/name,root/name)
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
            self.assertTrue(any("Dependency cycle" in e for e in validate(root,require_extensions=False)))

class DevContainerValidationTests(unittest.TestCase):
    def test_repository_devcontainer_is_valid(self):
        from validate_devcontainer import validate as validate_devcontainer
        self.assertEqual(validate_devcontainer(ROOT / ".devcontainer" / "devcontainer.json"), [])
    def test_devcontainer_rejects_missing_python_image(self):
        from validate_devcontainer import validate as validate_devcontainer
        with tempfile.TemporaryDirectory() as tmp:
            config=Path(tmp)/"devcontainer.json"
            config.write_text(json.dumps({"name":"test","image":"ubuntu:latest","remoteUser":"vscode"}),encoding="utf-8")
            self.assertTrue(any("must provide Python" in error for error in validate_devcontainer(config)))

class DependencyGraphRegressionTests(unittest.TestCase):
    def module(self, mid, path, **extra):
        return {"id":mid,"path":path,"name":mid,"type":"skill" if mid.startswith("2") else "profile",
                "purpose":"test","route_when":"test","dependencies":[],"status":"active",**extra}
    def test_legacy_registry_without_v2_fields_is_valid(self):
        self.assertEqual(validate_registry({"modules":[self.module("2001","2001_A.md")]}), [])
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

class ReleaseIntegrityTests(unittest.TestCase):
    def test_current_release_headers_match_registry(self):
        registry=json.loads((ROOT/"MODULE_REGISTRY.json").read_text(encoding="utf-8"))
        self.assertEqual(registry["runtime_version"],"23.1.0")
        self.assertEqual(validate_release_integrity(ROOT,registry),[])
    def test_missing_release_protocol_is_reported(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            for name in ["1002_DEPENDENCY_CHANGE_PROTOCOL.md","RELEASE_MANAGEMENT.md"]:
                (root/name).write_text("# placeholder",encoding="utf-8")
            (root/"1000_SYSTEM_CONFIG.md").write_text("# SYSTEM CONFIG v23.0.0",encoding="utf-8")
            (root/"00_LINKS.md").write_text("1002_DEPENDENCY_CHANGE_PROTOCOL.md RELEASE_MANAGEMENT.md",encoding="utf-8")
            (root/"1001_PROJECT_ROUTER.md").write_text("# ROUTING REFERENCE v23.0",encoding="utf-8")
            (root/"GITHUB_RUNTIME.md").write_text("# GITHUB SKILLS RUNTIME v23.0",encoding="utf-8")
            (root/"4000_WORKFLOWS.md").write_text("# WORKFLOWS — v23.0",encoding="utf-8")
            (root/"5000_EVALUATION_TESTS.md").write_text("# EVALUATION & REGRESSION TESTS — v23.0",encoding="utf-8")
            (root/"9000_CHANGELOG.md").write_text("# CHANGELOG — v23.0\n\n## v23.0.0",encoding="utf-8")
            errors=validate_release_integrity(root,{"runtime_version":"23.1.0"})
            self.assertTrue(any("marker mismatch" in error for error in errors))
    def test_current_core_protocols_are_required(self):
        self.assertIn("RELEASE_MANAGEMENT.md",[line for line in (ROOT/"00_LINKS.md").read_text(encoding="utf-8").splitlines() if "RELEASE_MANAGEMENT.md" in line][0])

if __name__ == "__main__": unittest.main()
