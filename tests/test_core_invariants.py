"""Invariant tests for the CORE v1 prompt (I1-I4, I8, I12).

The core is the only thing ChatGPT is given before a task, so these tests read it as an
artifact: what it may reference, how long it is, where the routing table is allowed to
live, whether its targets exist, which terminal statuses it permits, and whether a
disabled module can stay reachable through a comment.

Each test names the invariant it enforces. A failure is a finding, not a test defect:
the message carries the file and line that breaks the rule.
"""

import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CORE_FILE = ROOT / "CHATGPT_CUSTOM_INSTRUCTIONS.md"
INVARIANTS_FILE = ROOT / "CORE_INVARIANTS.md"
REGISTRY_FILE = ROOT / "MODULE_REGISTRY.json"

STATUSES = ("SUCCESS", "PARTIAL", "BLOCKED", "FAILED")

#: Files that only exist to bootstrap the old multi-file runtime. The core must not need
#: any of them to start, so their names must not appear in it (I1).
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

ROUTE_LINE_RE = re.compile(r"→\s+(\d{4}_[A-Z0-9_]+\.md)")


def core_text() -> str:
    return CORE_FILE.read_text(encoding="utf-8")


def route_files(text: str) -> list:
    return ROUTE_LINE_RE.findall(text)


def last_line_status(answer: str):
    """Return the status of a reply's last non-empty line, or None (I8).

    None means the reply violates the invariant: the last line is either absent or names a
    status outside the four the core permits.
    """
    lines = [line.strip() for line in answer.strip().splitlines() if line.strip()]
    match = re.match(r"^STATUS:\s*([A-Z]+)$", lines[-1]) if lines else None
    token = match.group(1) if match else None
    return token if token in STATUSES else None


class CoreSelfContainedTests(unittest.TestCase):
    """I1: other core and index files are not needed to start."""

    def test_core_names_no_bootstrap_file(self):
        text = core_text()
        found = [name for name in CORE_OR_INDEX_FILES if name in text]
        self.assertEqual(found, [], f"core references bootstrap files: {found}")

    def test_core_does_not_send_the_model_to_a_second_core(self):
        text = core_text().lower()
        for phrase in ("read this core", "read the core contract", "then read 00_", "route map"):
            self.assertNotIn(phrase, text, f"core depends on another document via {phrase!r}")

    def test_core_loads_skills_from_one_url_template(self):
        urls = re.findall(r"https?://\S+", core_text())
        self.assertEqual(len(urls), 1, f"expected one fetch template, got {urls}")
        self.assertIn("/blob/main/<file>", urls[0])


class CoreLengthTests(unittest.TestCase):
    """I2: the core fits the Custom Instructions budget."""

    def test_core_within_1500_characters(self):
        length = len(core_text())
        self.assertLessEqual(length, 1500, f"core is {length} characters")

    def test_limit_is_declared_in_invariants(self):
        self.assertIn("1500", INVARIANTS_FILE.read_text(encoding="utf-8"))


class RouteTableUniquenessTests(unittest.TestCase):
    """I3: the ROUTE table exists only in the core."""

    def test_no_other_document_repeats_the_route_table(self):
        targets = set(route_files(core_text()))
        self.assertGreaterEqual(len(targets), 4, "core route table looks truncated")
        violations = []
        for path in sorted(ROOT.glob("*.md")):
            if path.name in {CORE_FILE.name, INVARIANTS_FILE.name}:
                continue
            for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
                hits = {target for target in targets if target in line}
                if len(hits) >= 2:
                    violations.append(f"{path.name}:{number} repeats {sorted(hits)}")
        self.assertEqual(violations, [], "duplicate routing tables: " + "; ".join(violations))


class RouteTargetsExistTests(unittest.TestCase):
    """I4: every file named in ROUTE is in the repository."""

    def test_every_route_target_exists(self):
        targets = route_files(core_text())
        self.assertTrue(targets, "core declares no route targets")
        missing = [target for target in targets if not (ROOT / target).is_file()]
        self.assertEqual(missing, [], f"route targets absent: {missing}")


class StatusVocabularyTests(unittest.TestCase):
    """I8: the reply ends with exactly one of four statuses."""

    def test_core_declares_the_four_statuses_once(self):
        text = core_text()
        declared = re.findall(r"STATUS:\s*(SUCCESS\|PARTIAL\|BLOCKED\|FAILED)", text)
        self.assertEqual(len(declared), 1, "status vocabulary is declared once, in END")

    def test_no_status_outside_the_vocabulary(self):
        text = core_text()
        used = set(re.findall(r"STATUS:\s*([A-Z]+)\b", text))
        self.assertTrue(used, "core never names a status")
        self.assertEqual(used - set(STATUSES), set(), "core introduces an undeclared status")

    def test_last_line_parser_accepts_only_the_vocabulary(self):
        for status in STATUSES:
            self.assertEqual(last_line_status(f"Body.\n\nSTATUS: {status}"), status)
        self.assertIsNone(last_line_status("Body.\n\nSTATUS: OK"))
        self.assertIsNone(last_line_status("Body."))


class DisabledModuleTests(unittest.TestCase):
    """I12: a disabled module leaves ROUTE; a comment is not a disable."""

    def _registry(self):
        return {module["path"]: module for module in json.loads(REGISTRY_FILE.read_text(encoding="utf-8"))["modules"]}

    def test_no_route_line_is_commented_out(self):
        text = core_text()
        for number, line in enumerate(text.splitlines(), 1):
            if ROUTE_LINE_RE.search(line):
                self.assertFalse(
                    line.lstrip().startswith(("#", "<!--", "//")) or "-->" in line,
                    f"line {number} comments out a route entry: {line!r}",
                )

    def test_every_route_target_is_an_active_module(self):
        registry = self._registry()
        for target in route_files(core_text()):
            self.assertIn(target, registry, f"{target} is routed but absent from the registry")
            self.assertEqual(
                registry[target]["status"], "active",
                f"{target} is routed but its registry status is {registry[target]['status']!r}",
            )

    def test_inactive_modules_are_not_routed(self):
        registry = self._registry()
        routed = set(route_files(core_text()))
        for path, module in registry.items():
            if module["status"] != "active":
                self.assertNotIn(path, routed, f"{path} is {module['status']} yet still routed")


if __name__ == "__main__":
    unittest.main()
