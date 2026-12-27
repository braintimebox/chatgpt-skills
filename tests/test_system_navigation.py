"""Cross-check full-library navigation without adding runtime reads."""
import json
import re
import unittest
from pathlib import Path
from scripts.dependency_graph import analyze_impact, validate_registry

ROOT = Path(__file__).resolve().parents[1]


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


class NavigationTests(unittest.TestCase):
    def test_one_navigation_per_layer(self):
        index = read("00_LINKS.md")
        registry = json.loads(read("MODULE_REGISTRY.json"))
        for heading in ("00 System", "20 Skills", "30 Profiles"):
            self.assertEqual(index.count("## " + heading + "\n"), 1)
        for mod in registry["modules"]:
            section = "20 Skills" if mod["type"] == "skill" else "30 Profiles"
            block = index.split("## " + section + "\n")[1].split("\n## ")[0]
            self.assertEqual(block.count("][module-" + mod["id"] + "]"), 1)
            self.assertIn(f'[module-{mod["id"]}]: {mod["path"]}', index)

    def test_local_navigation_targets(self):
        for name in ("README.md", "00_LINKS.md", "9000_CHANGELOG.md", "docs/SYSTEM_HISTORY.md"):
            body = read(name)
            refs = dict(re.findall(r"(?m)^\[([^\]]+)\]: (\S+)", body))
            targets = re.findall(r"\]\(([^)]+)\)", body)
            for key in re.findall(r"\]\[([^\]]+)\]", body):
                self.assertIn(key, refs)
                targets.append(refs[key])
            for link in targets:
                if link.startswith(("https://", "http://")):
                    continue
                path, _, anchor = link.partition("#")
                target = ((ROOT / name).parent / path).resolve() if path else ROOT / name
                self.assertTrue(target.is_relative_to(ROOT) and target.is_file(), link)
                if anchor:
                    headings = re.findall(r"(?m)^#+ (.+)$", target.read_text(encoding="utf-8"))
                    self.assertIn(anchor, [h.lower().replace(" ", "-") for h in headings])

    def test_roadmap_evidence(self):
        roadmap = read("README.md").split("## ROADMAP\n")[1]
        history = read("docs/SYSTEM_HISTORY.md")
        changelog = read("9000_CHANGELOG.md")
        for text in (roadmap, changelog):
            self.assertIn("[history]: docs/SYSTEM_HISTORY.md", text)
        for text in (history, changelog):
            self.assertIn("README.md#roadmap", text)
        self.assertIn("9000_CHANGELOG.md", history)
        self.assertIn("9000_CHANGELOG.md", roadmap)
        for track in re.findall(r"^## (.+)$", history, re.M):
            anchor = track.lower().replace(" ", "-")
            self.assertIn("docs/SYSTEM_HISTORY.md#" + anchor, roadmap)
        for event in re.findall(r"\b(?:CAPTURE|LOAD|NEWS)-\d+\b", roadmap):
            self.assertIn("| " + event + " |", history)

    def test_module_references_and_reverse_closure(self):
        reg = json.loads(read("MODULE_REGISTRY.json"))
        self.assertEqual(validate_registry(reg), [])
        paths = {m["id"]: m["path"] for m in reg["modules"]}
        for m in reg["modules"]:
            declared = set(m["dependencies"])
            declared.update(paths.get(r["target"], r["target"])
                            for r in m.get("relationships", []))
            for ref in set(re.findall(r"(?<![0-9])([23][0-9]{3})(?![0-9])", read(m["path"]))):
                if ref in paths and ref != m["id"]:
                    self.assertIn(paths[ref], declared, m["path"])
            for dep in declared:
                self.assertIn(m["path"], analyze_impact(reg, [dep])["impacted"])
            self.assertEqual(analyze_impact(reg, [m["id"]])["impacted"],
                             analyze_impact(reg, [m["path"]])["impacted"])
