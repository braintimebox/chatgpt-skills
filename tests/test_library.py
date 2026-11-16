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
    def test_repository_is_consistent(self):
        self.assertEqual(validate(ROOT), [])
    def test_personalization_skill_is_indexed(self):
        self.assertIn("2009_SKILL_CHATGPT_PERSONALIZATION.md", indexed_modules(ROOT))
    def test_response_design_skill_is_indexed(self):
        self.assertIn("2008_SKILL_RESPONSE_DESIGN.md", indexed_modules(ROOT))
    def test_bootstrap_protocol_is_core_not_a_module(self):
        self.assertTrue((ROOT / "CORE_IMPORT_PROTOCOL.md").is_file())
        self.assertFalse("CORE_IMPORT_PROTOCOL.md" in indexed_modules(ROOT))
    def test_registry_covers_every_module(self):
        registry = json.loads((ROOT / "MODULE_REGISTRY.json").read_text(encoding="utf-8"))
        actual = {p.name for p in ROOT.iterdir() if p.is_file() and p.name[:1] in "23" and p.name.endswith(".md") and len(p.name) > 5}
        self.assertEqual({item["path"] for item in registry["modules"]}, actual)

    def test_core_validator_runs_with_zero_skills_and_profiles(self):
        core_files = [
            "00_LINKS.md", "CHATGPT_CUSTOM_INSTRUCTIONS.md", "GITHUB_RUNTIME.md",
            "1000_SYSTEM_CONFIG.md", "1001_PROJECT_ROUTER.md", "CORE_IMPORT_PROTOCOL.md",
            "REPOSITORY_CONTRACT.md", "SKILL_SCHEMA.md", "IMPORT_VALIDATION.md",
            "IMPORT_TESTS.md", "4000_WORKFLOWS.md", "5000_EVALUATION_TESTS.md",
            "6000_GLOSSARY_COMPATIBILITY.md",
        ]
        with tempfile.TemporaryDirectory() as tmp:
            fixture = Path(tmp)
            for name in core_files:
                shutil.copy2(ROOT / name, fixture / name)
            (fixture / "00_LINKS.md").write_text("# Empty extension index\n", encoding="utf-8")
            (fixture / "MODULE_REGISTRY.json").write_text(
                json.dumps({"schema_version": 1, "repository": "fixture", "modules": []}),
                encoding="utf-8",
            )
            self.assertEqual(indexed_modules(fixture), set())
            self.assertEqual(validate(fixture, require_extensions=False), [])

    def test_critical_docs_reject_literal_escaped_newlines(self):
        with tempfile.TemporaryDirectory() as tmp:
            fixture = Path(tmp)
            (fixture / "00_LINKS.md").write_text("# index\\n| malformed |", encoding="utf-8")
            self.assertIn("Literal escaped newline found in 00_LINKS.md", validate(fixture, require_extensions=False))

    def test_execution_contract_markers_are_release_invariants(self):
        with tempfile.TemporaryDirectory() as tmp:
            fixture = Path(tmp)
            for name in ("1000_SYSTEM_CONFIG.md", "00_LINKS.md", "2003_SKILL_YOUTUBE_INTELLIGENCE.md", "5000_EVALUATION_TESTS.md"):
                shutil.copy2(ROOT / name, fixture / name)
            (fixture / "1000_SYSTEM_CONFIG.md").write_text("# no gates", encoding="utf-8")
            (fixture / "00_LINKS.md").write_text("# no routing", encoding="utf-8")
            (fixture / "2003_SKILL_YOUTUBE_INTELLIGENCE.md").write_text("# no evidence ledger", encoding="utf-8")
            (fixture / "5000_EVALUATION_TESTS.md").write_text("# no regression tests", encoding="utf-8")
            errors = validate(fixture, require_extensions=False)
            self.assertTrue(any("EXECUTION LEDGER" in error for error in errors))
            self.assertTrue(any("YT-06" in error for error in errors))

if __name__ == "__main__":
    unittest.main()
