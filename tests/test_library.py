import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from validate_library import indexed_modules, validate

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
        names=["00_LINKS.md","CHATGPT_CUSTOM_INSTRUCTIONS.md","GITHUB_RUNTIME.md","1000_SYSTEM_CONFIG.md","1001_PROJECT_ROUTER.md","CORE_IMPORT_PROTOCOL.md","REPOSITORY_CONTRACT.md","SKILL_SCHEMA.md","IMPORT_VALIDATION.md","IMPORT_TESTS.md","4000_WORKFLOWS.md","5000_EVALUATION_TESTS.md","6000_GLOSSARY_COMPATIBILITY.md"]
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

if __name__ == "__main__": unittest.main()
