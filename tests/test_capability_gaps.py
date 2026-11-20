import tempfile
import unittest
from pathlib import Path
from runtime.capability_inference import infer_capabilities
from runtime.capabilities import CapabilityInventory
from runtime.catalog import discover_skills
from runtime.intent import is_explicit_capability_expansion_request
from runtime.router import validate_plan

class CapabilityGapTests(unittest.TestCase):
    def test_schema_inference_is_a_candidate_not_verification(self):
        tool = {"name":"browser.search","description":"Search the web and open URLs",
                "inputSchema":{"type":"object","properties":{"url":{"type":"string"}}},"verified":True}
        self.assertIn("web.search", {x["capability"] for x in infer_capabilities(tool)})
        report = CapabilityInventory.from_tools([tool]).inspect("web.search")
        self.assertEqual(report["state"], "available")
        self.assertTrue(report["inferred"])
        self.assertFalse(report["verified"])

    def test_only_trusted_evidence_marks_verified(self):
        tool = {"name":"browser","capabilities":["web.read"],"verified":True}
        self.assertFalse(CapabilityInventory.from_tools([tool]).inspect("web.read")["verified"])
        inv = CapabilityInventory.from_tools([tool], verified_capabilities={"web.read":"independent test #42"})
        self.assertEqual(inv.inspect("web.read")["verification_evidence"], "independent test #42")

    def test_russian_schema_terms_infer_mail_send(self):
        tool={"name":"email_action","description":"Отправить письмо с текстом","inputSchema":{"type":"object"}}
        self.assertIn("mail.send",{x["capability"] for x in infer_capabilities(tool)})

    def test_inference_does_not_grant_tool_permission(self):
        result = validate_plan({"primary_skill":"a/SKILL.md","tools":["mail.send"]},
            [{"path":"a/SKILL.md","status":"active"}], [])
        self.assertFalse(result.accepted)

    def test_explicit_expansion_gate_and_no_false_positive(self):
        self.assertTrue(is_explicit_capability_expansion_request("Найди и сравни внешние MCP-инструменты для GitHub"))
        self.assertTrue(is_explicit_capability_expansion_request("Research open-source Skills for spreadsheets"))
        self.assertFalse(is_explicit_capability_expansion_request("Помоги: не хватает доступа к почте"))
        self.assertFalse(is_explicit_capability_expansion_request("Search the web for today's exchange rate"))

    def test_flat_repo_modules_discovered(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp); p=root/"2013_SKILL_CAPABILITY_EXPANSION.md"
            p.write_text("---\nname: Capability Expansion\nactivation_policy: explicit_only\n---\n# Capability Expansion\n\nResearch external tools.",encoding="utf-8")
            item=discover_skills([root])[0]
            self.assertEqual(item.activation_policy,"explicit_only")
            self.assertEqual(item.name,"Capability Expansion")

    def test_router_blocks_unrequested_explicit_only_skill(self):
        plan={"primary_skill":"2013_SKILL_CAPABILITY_EXPANSION.md","task_is_substantive":True}
        skills=[{"path":"2013_SKILL_CAPABILITY_EXPANSION.md","activation_policy":"explicit_only","status":"active"}]
        result=validate_plan(plan,skills,[])
        self.assertFalse(result.accepted)
        self.assertTrue(any("Explicit user request required" in e for e in result.errors))

    def test_router_allows_explicitly_enabled_module(self):
        plan={"primary_skill":"2013_SKILL_CAPABILITY_EXPANSION.md","task_is_substantive":True}
        skills=[{"path":"2013_SKILL_CAPABILITY_EXPANSION.md","activation_policy":"explicit_only","status":"active"}]
        result=validate_plan(plan,skills,[],explicit_modules={"2013_SKILL_CAPABILITY_EXPANSION.md"})
        self.assertTrue(result.accepted)

if __name__ == "__main__": unittest.main()
