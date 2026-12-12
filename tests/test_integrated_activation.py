import json
from pathlib import Path
import unittest

ROOT=Path(__file__).resolve().parents[1]
def read(name): return (ROOT/name).read_text(encoding="utf-8")

class IntegratedActivationTests(unittest.TestCase):
    def test_candidate_revision_is_explicit(self):
        for name in ("CHATGPT_CUSTOM_INSTRUCTIONS.md", "CHATGPT_CUSTOM_INSTRUCTIONS_5000.md"):
            ci=read(name)
            self.assertIn("CANDIDATE REF: patch/p0-compatibility-2026-12-12", ci)
            self.assertIn("Resolve once to SHA", ci)
        core=read("1000_SYSTEM_CONFIG.md")
        self.assertIn("Never silently switch to main or another revision",core)
        self.assertIn("A matching required route is not optional",core)
    def test_recipe_contract_is_wired_end_to_end(self):
        registry={m["id"]:m for m in json.loads(read("MODULE_REGISTRY.json"))["modules"]}
        self.assertTrue(any(r.get("contract")=="kitchen-recipe-presentation" and r["target"]=="3000" and r.get("version")=="1.0.0" for r in registry["2011"]["relationships"]))
        for p in ("00_LINKS.md","4000_WORKFLOWS.md","2011_SKILL_COOKING_EXECUTION.md","3000_PROFILE_KITCHEN_ASSISTANT.md"):
            self.assertIn("kitchen-recipe-presentation", read(p))
        self.assertIn("shopping_items[]",read("2011_SKILL_COOKING_EXECUTION.md"))
        self.assertIn("Do not recalculate recipe quantities",read("2012_SKILL_TICKTICK_EXECUTION.md"))
        self.assertIn("A title, cover, image or placeholder is not a recipe",read("2011_SKILL_COOKING_EXECUTION.md"))
    def test_semantic_disambiguation_has_no_silent_fallback(self):
        links=read("00_LINKS.md")
        for marker in ("Route disambiguation","No matching specialized route","Do not classify a failed required load as no matching route","Explicit compare/choose","Explicit TickTick action","English coaching/practice"):
            self.assertIn(marker,links)

if __name__=="__main__": unittest.main()
