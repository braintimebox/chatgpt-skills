import json
import sys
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

if __name__ == "__main__":
    unittest.main()
