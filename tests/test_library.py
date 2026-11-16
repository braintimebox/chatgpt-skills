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

if __name__ == "__main__":
    unittest.main()
