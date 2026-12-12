import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
def read(name): return (ROOT / name).read_text(encoding="utf-8")

class RouteHandoffTests(unittest.TestCase):
    def test_activation_gates_are_connected(self):
        for name in ("CHATGPT_CUSTOM_INSTRUCTIONS.md", "CHATGPT_CUSTOM_INSTRUCTIONS_5000.md"):
            ci = read(name)
            self.assertIn("COMMON.md before dependent work", ci)
            self.assertIn("Never imitate an unread module", ci)
        core = read("1000_SYSTEM_CONFIG.md")
        self.assertIn("Before dependent execution check route, full-file read and required handoff", core)
        self.assertIn("COMMON:no", core)
        self.assertIn("Read 4000_WORKFLOWS.md when a declared composition is selected", core)

    def test_source_routes_and_workflow_handoffs(self):
        routes = read("00_LINKS.md")
        self.assertIn("document, archive, file/data → Skill 2005", routes)
        self.assertIn("YouTube Community /post/ source-only → 2010 → 2003 → 2008", routes)
        self.assertIn("take_lecture_notes(video_url)", routes)
        self.assertIn("get_notes(notes_id)", routes)
        wf = read("4000_WORKFLOWS.md")
        self.assertIn("Do not use a video URL as notes_id", wf)
        self.assertIn("youtube-community-input v1.0", wf)
        self.assertIn("youtube-community-input v1.0", read("2010_SKILL_SOURCE_CAPTURE.md"))
        self.assertIn("youtube-community-input v1.0", read("2003_SKILL_YOUTUBE_INTELLIGENCE.md"))
        self.assertIn("Visual Knowledge Brief", read("2008_SKILL_RESPONSE_DESIGN.md"))
        mods = {m["id"]: m for m in json.loads(read("MODULE_REGISTRY.json"))["modules"]}
        self.assertTrue(any(x.get("contract") == "youtube-community-input" and x["target"] == "2003" for x in mods["2010"]["relationships"]))
        self.assertTrue(any(x["target"] == "2008" for x in mods["2003"]["relationships"]))

if __name__ == "__main__":
    unittest.main()
