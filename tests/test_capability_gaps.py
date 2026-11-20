import asyncio
import tempfile
import unittest
from pathlib import Path
from runtime.capability_inference import infer_capabilities
from runtime.capabilities import CapabilityInventory
from runtime.catalog import discover_skills
from runtime.intent import is_explicit_capability_expansion_request
from runtime.router import validate_plan
from runtime.engine import SkillsRuntime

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

    def test_runtime_exposes_explicit_only_module_only_on_user_request(self):
        class Provider:
            def __init__(self): self.calls=[]
            async def list_tools(self): return []
            async def call_tool(self,name,arguments):
                self.calls.append((name,arguments))
                return {"ok":True}
        class Planner:
            def __init__(self): self.seen=[]
            async def create_plan(self,request,skills,tools,conversation_context=""):
                self.seen.append([s["name"] for s in skills])
                selected=next((s for s in skills if s["name"]=="Capability Expansion"),None)
                return {"primary_skill":selected["path"] if selected else None,
                        "task_is_substantive":bool(selected),"core_fallback":not bool(selected),"tools":[]}
        class Executor:
            def __init__(self): self.loaded=[]
            async def run(self,request,plan,skill_contents,tools,tool_provider):
                self.loaded.append(skill_contents)
                return {"answer":"done","tool_calls":[],"acceptance_checks":[{"name":"answer","passed":True}],
                        "verification_evidence":["test verifier"],"verified":True}
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            (root/"2013_SKILL_CAPABILITY_EXPANSION.md").write_text(
                "---\nname: Capability Expansion\nactivation_policy: explicit_only\n---\n# Capability Expansion",
                encoding="utf-8")
            provider,planner,executor=Provider(),Planner(),Executor()
            runtime=SkillsRuntime([root],provider,planner,executor)
            asyncio.run(runtime.handle("Help me plan a task"))
            self.assertNotIn("Capability Expansion",planner.seen[0])
            self.assertEqual(executor.loaded[0],{})
            asyncio.run(runtime.handle("Find external MCP tools for email"))
            self.assertIn("Capability Expansion",planner.seen[1])
            self.assertTrue(executor.loaded[1])
            self.assertEqual(provider.calls,[])

if __name__ == "__main__": unittest.main()
