import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CORE_PATH = ROOT / "CHATGPT_CUSTOM_INSTRUCTIONS.md"
INVARIANTS_PATH = ROOT / "CORE_INVARIANTS.md"
REGISTRY_PATH = ROOT / "MODULE_REGISTRY.json"
ROUTE_TARGET_RE = re.compile(r"→\s+(\d{4}_[A-Z0-9_]+\.md)")
STATUSES = ("SUCCESS", "PARTIAL", "BLOCKED", "FAILED")
CORE_OR_INDEX_FILES = (
    "1000_SYSTEM_CONFIG.md",
    "00_LINKS.md",
    "1001_PROJECT_ROUTER.md",
    "1002_DEPENDENCY_CHANGE_PROTOCOL.md",
    "CORE_IMPORT_PROTOCOL.md",
    "MODULE_REGISTRY.json",
    "SKILL_SCHEMA.md",
    "REPOSITORY_CONTRACT.md",
    "IMPORT_VALIDATION.md",
    "IMPORT_TESTS.md",
    "4000_WORKFLOWS.md",
)


def core_text():
    return CORE_PATH.read_text(encoding="utf-8")


def route_section(text):
    return text.split("2 ROUTE (first match; chain if needed):", 1)[1].split(
        "3 LOAD:", 1
    )[0]


def route_targets(text):
    return ROUTE_TARGET_RE.findall(route_section(text))


def last_line_status(answer):
    lines = [line.strip() for line in answer.strip().splitlines() if line.strip()]
    if not lines:
        return None
    match = re.fullmatch(r"STATUS:\s*(SUCCESS|PARTIAL|BLOCKED|FAILED)(?:\s*[-|:].*)?", lines[-1])
    return match.group(1) if match else None


class CoreV1InvariantTests(unittest.TestCase):
    def test_i1_core_is_self_contained_without_bootstrap_or_index_dependencies(self):
        text = core_text()
        found = [name for name in CORE_OR_INDEX_FILES if name in text]
        self.assertEqual(found, [], f"Core references other core/index files: {found}")
        self.assertIn("Self-contained: do not load other core or index files.", text)

    def test_i2_core_does_not_exceed_1500_characters(self):
        self.assertLessEqual(len(core_text()), 1500)
        self.assertIn("1500", INVARIANTS_PATH.read_text(encoding="utf-8"))

    def test_i3_route_table_exists_only_in_core(self):
        targets = set(route_targets(core_text()))
        self.assertGreaterEqual(len(targets), 4, "Core ROUTE block looks incomplete.")
        violations = []
        for path in ROOT.rglob("*.md"):
            if path in (CORE_PATH, INVARIANTS_PATH):
                continue
            lines = path.read_text(encoding="utf-8").splitlines()
            for index, line in enumerate(lines):
                if "|" not in line or not re.search(r"\broute\b", line, re.I):
                    continue
                for row in lines[index + 1:]:
                    if "|" not in row:
                        break
                    hits = sorted(target for target in targets if target in row)
                    if hits:
                        violations.append(
                            f"{path.relative_to(ROOT)}:{index + 1}: route table includes {hits}"
                        )
        self.assertEqual(violations, [], "ROUTE table also exists outside the Core.")

    def test_i4_every_route_target_exists(self):
        targets = route_targets(core_text())
        self.assertTrue(targets, "Core ROUTE block contains no target files.")
        missing = [target for target in targets if not (ROOT / target).is_file()]
        self.assertEqual(missing, [], f"Missing route target files: {missing}")

    def test_i8_core_declares_only_the_four_allowed_final_statuses(self):
        text = core_text()
        declared = re.findall(r"STATUS:\s*(SUCCESS\|PARTIAL\|BLOCKED\|FAILED)", text)
        self.assertEqual(len(declared), 1, "The four-status vocabulary must be declared once.")
        used = set(re.findall(r"STATUS:\s*([A-Z]+)\b", text))
        self.assertLessEqual(used, set(STATUSES), f\"Core uses an undeclared status: {used - set(STATUSES)}\")

    def test_i8_last_line_parser_accepts_only_the_four_allowed_statuses(self):
        for status in STATUSES:
            self.assertEqual(last_line_status(f"Answer body.\n\nSTATUS: {status}"), status)
        self.assertIsNone(last_line_status("Answer body.\n\nSTATUS: OK"))
        self.assertIsNone(last_line_status("Answer body."))

    def test_i12_route_entries_are_not_commented_out(self):
        section = route_section(core_text())
        for number, line in enumerate(section.splitlines(), start=1):
            if ROUTE_TARGET_RE.search(line):
                self.assertFalse(
                    line.lstrip().startswith(("#", "<!--", "//", "~~")) or "-->" in line,
                    f"Route entry on line {number} is commented out: {line!r}",
                )

    def test_i12_every_routed_module_is_active_and_inactive_modules_are_not_routed(self):
        registry = json.loads(REGISTRY_PATH.read_text(encoding="utf-8"))
        modules = {module["path"]: module for module in registry["modules"]}
        routed = set(route_targets(core_text()))
        for target in routed:
            self.assertIn(target, modules, f"Routed module is absent from Registry: {target}")
            self.assertEqual(
                modules[target]["status"],
                "active",
                f"Disabled module remains in ROUTE: {target} ({modules[target]['status']})",
            )
        for path, module in modules.items():
            if module["status"] != "active":
                self.assertNotIn(path, routed, f"Inactive module remains in ROUTE: {path}")


if __name__ == "__main__":
    unittest.main()
