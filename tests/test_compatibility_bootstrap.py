from pathlib import Path
import shutil
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from validate_library import validate

class CompatibilityBootstrapTests(unittest.TestCase):
    def test_builds_share_canonical_prefix(self):
        compact = (ROOT / "CHATGPT_CUSTOM_INSTRUCTIONS.md").read_text(encoding="utf-8")
        extended = (ROOT / "CHATGPT_CUSTOM_INSTRUCTIONS_5000.md").read_text(encoding="utf-8")
        appendix = (ROOT / "CUSTOM_INSTRUCTIONS_FULL_APPENDIX.txt").read_text(encoding="utf-8")
        self.assertLessEqual(len(compact), 1500)
        self.assertLessEqual(len(extended), 5000)
        self.assertEqual(extended, compact.rstrip() + "\n\n" + appendix)
        self.assertGreater(len(extended), len(compact))

    def test_common_compatibility_reference_present(self):
        common = (ROOT / "COMMON.md").read_text(encoding="utf-8")
        self.assertIn("## POST", common)
        self.assertIn("## CHECK", common)
        self.assertIn("take_lecture_notes(video_url)", common)
        self.assertIn("get_notes(notes_id)", common)

    def test_missing_compatibility_files_reported(self):
        with tempfile.TemporaryDirectory() as tmp:
            errors = validate(Path(tmp))
            for filename in ("COMMON.md", "CHATGPT_CUSTOM_INSTRUCTIONS_5000.md",
                             "CUSTOM_INSTRUCTIONS_FULL_APPENDIX.txt"):
                self.assertTrue(any("Missing required file: " + filename == e for e in errors))

    def test_reject_drift_and_over_limit(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for filename in ("CHATGPT_CUSTOM_INSTRUCTIONS.md", "CUSTOM_INSTRUCTIONS_FULL_APPENDIX.txt"):
                shutil.copy2(ROOT / filename, root / filename)
            (root / "CHATGPT_CUSTOM_INSTRUCTIONS_5000.md").write_text("x" * 5001, encoding="utf-8")
            errors = validate(root)
            self.assertTrue(any("Expanded Custom Instructions exceed" in e for e in errors))
            self.assertTrue(any("Expanded Custom Instructions drift" in e for e in errors))

if __name__ == "__main__":
    unittest.main()
