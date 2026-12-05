import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CORE_PATH = ROOT / "CHATGPT_CUSTOM_INSTRUCTIONS.md"
ROUTE_TARGET_RE = re.compile(r"\b\d{4}_[A-Z0-9_]+\.md\b")
CORE_INDEX_FILES = (
    "00_LINKS.md",
    "1000_SYSTEM_CONFIG.md",
    "1001_PROJECT_ROUTER.md",
    "MODULE_REGISTRY.json",
)


def read_core():
    return CORE_PATH.read_text(encoding="utf-8")


def route_section(core):
    return core.split("2 ROUTE (first match; chain if needed):", 1)[1].split(
        "3 LOAD:", 1
    )[0]


def route_targets(core):
    return ROUTE_TARGET_RE.findall(route_section(core))


class CoreV1InvariantTests(unittest.TestCase):
    def test_i1_core_is_self_contained_without_other_core_or_index_files(self):
        core = read_core()
        for path in CORE_INDEX_FILES:
            with self.subTest(path=path):
                self.assertNotIn(path, core)
        self.assertIn("Self-contained: do not load other core or index files.", core)

    def test_i2_core_does_not_exceed_1500_characters(self):
        self.assertLessEqual(len(read_core()), 1500)

    def test_i3_route_table_exists_only_in_core(self):
        targets = set(route_targets(read_core()))
        self.assertTrue(targets, "No route targets found in the Core ROUTE block.")
        conflicts = []
        for path in ROOT.rglob("*.md"):
            if path == CORE_PATH:
                continue
            for line_number, line in enumerate(
                path.read_text(encoding="utf-8").splitlines(), start=1
            ):
                if "|" in line and any(target in line for target in targets):
                    conflicts.append(f"{path.relative_to(ROOT)}:{line_number}: {line}")
        self.assertEqual(
            conflicts,
            [],
            "ROUTE table entries also appear outside CHATGPT_CUSTOM_INSTRUCTIONS.md.",
        )

    def test_i4_every_route_target_exists(self):
        targets = route_targets(read_core())
        self.assertTrue(targets, "No route targets found in the Core ROUTE block.")
        missing = [target for target in targets if not (ROOT / target).is_file()]
        self.assertEqual(missing, [], f"Missing route target files: {missing}")

    def test_i8_core_defines_one_of_the_four_allowed_final_statuses(self):
        core = read_core()
        ending = (
            "6 END: last line STATUS: "
            "SUCCESS|PARTIAL|BLOCKED|FAILED, plus what is missing."
        )
        self.assertIn(ending, core)
        self.assertEqual(core.rstrip().splitlines()[-1], 
                         "Ask one question only if the answer changes the result. Get approval before external changes. Platform rules and my current request override this.")

    def test_i12_disabled_routes_are_removed_not_commented_out(self):
        section = route_section(read_core())
        in_html_comment = False
        commented_targets = []
        disabled_targets = []
        for line_number, line in enumerate(section.splitlines(), start=1):
            if "<!--" in line:
                in_html_comment = True
            if ROUTE_TARGET_RE.search(line):
                if in_html_comment or line.lstrip().startswith(("#", "//", "~~")):
                    commented_targets.append((line_number, line))
                if re.search(r"\b(disabled|inactive|off|commented out)\b", line, re.I):
                    disabled_targets.append((line_number, line))
            if "-->" in line:
                in_html_comment = False
        self.assertEqual(commented_targets, [], "Commented-out route entries are not disabled routes.")
        self.assertEqual(disabled_targets, [], "Disabled modules must be removed from ROUTE.")


if __name__ == "__main__":
    unittest.main()
