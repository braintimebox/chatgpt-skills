import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from validate_library import CORE_REQUIRED_FILES, validate_core_files, validate_core_references


class CoreReferenceIntegrityTests(unittest.TestCase):
    def _fixture(self, root: Path):
        for name in CORE_REQUIRED_FILES:
            path = root / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text("", encoding="utf-8")

    def test_missing_required_core_file_is_reported(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self._fixture(root)
            (root / "REPOSITORY_CONTRACT.md").unlink()
            self.assertIn(
                "Missing required Core file: REPOSITORY_CONTRACT.md",
                validate_core_files(root),
            )

    def test_broken_inline_core_path_is_reported(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self._fixture(root)
            (root / "GITHUB_RUNTIME.md").write_text(
                "Broken reference: `scripts/NOT_A_REAL_CORE_FILE.md`\n",
                encoding="utf-8",
            )
            self.assertIn(
                "Broken Core reference in GITHUB_RUNTIME.md: scripts/NOT_A_REAL_CORE_FILE.md",
                validate_core_references(root),
            )

    def test_parent_traversal_reference_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self._fixture(root)
            (root / "GITHUB_RUNTIME.md").write_text(
                "Unsafe reference: `../outside.md`\n", encoding="utf-8"
            )
            self.assertIn(
                "Unsafe Core reference in GITHUB_RUNTIME.md: ../outside.md",
                validate_core_references(root),
            )


if __name__ == "__main__":
    unittest.main()
