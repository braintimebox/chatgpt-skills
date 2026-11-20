import asyncio,tempfile,unittest
from pathlib import Path
from runtime.capabilities import CapabilityInventory,CapabilityState
from runtime.catalog import SkillCatalog
from runtime.engine import SkillsRuntime
from runtime.router import validate_plan

class MutableTools:
 def __init__(self): self.calls=0; self.items=[{"name":"lookup","capabilities":["web.read"]}]
 async def list_tools(self): self.calls+=1; return list(self.items)
 async def call_tool(self,name,arguments): return {"ok":True}
class Planner:
 async def create_plan(self,request,skills,tools,conversation_context=""):
  return {"primary_skill":skills[0]["path"],"tools":[],"required_capabilities":["web.read"],"task_is_substantive":True}
class Executor:
 async def run(self,request,plan,skill_contents,tools,tool_provider):
  return {"answer":"done","tool_calls":[],"acceptance_checks":[{"name":"answer","passed":True}],"verification_evidence":["fake verifier assertion: answer matched test contract"],"verified":True}

class CapabilityIntelligenceTests(unittest.TestCase):
 def test_capability_states(self):
  inv=CapabilityInventory.from_tools([
   {"name":"offline","capabilities":["storage.read"],"connected":False},
   {"name":"locked","capabilities":["mail.send"],"authorized":False},
   {"name":"down","capabilities":["browser"],"available":False},
   {"name":"ready","capabilities":["web.read"]}])
  self.assertEqual(inv.inspect("storage.read")["state"],"not_connected")
  self.assertEqual(inv.inspect("mail.send")["state"],"unauthorized")
  self.assertEqual(inv.inspect("browser")["state"],"unavailable")
  self.assertEqual(inv.inspect("web.read")["state"],"available")
  self.assertEqual(inv.inspect("unknown")["state"],"not_discovered")
 def test_available_is_not_verified(self):
  inv=CapabilityInventory.from_tools([{"name":"web","capabilities":["web.read"]}])
  report=inv.analyze(["web.read"],require_verified=["web.read"])
  self.assertFalse(report["ready"]); self.assertEqual(report["unverified"][0]["capability"],"web.read")
 def test_any_available_provider_satisfies_capability(self):
  inv=CapabilityInventory.from_tools([
   {"name":"offline","capabilities":["web.read"],"connected":False},
   {"name":"online","capabilities":["web.read"]}])
  self.assertEqual(inv.inspect("web.read")["state"],"available")
 def test_router_reports_evidence_based_gap(self):
  result=validate_plan({"primary_skill":"a/SKILL.md","required_capabilities":["web.read","filesystem.write"]},
   [{"path":"a/SKILL.md","status":"active"}],[{"name":"browser","capabilities":["web.read"]}])
  self.assertTrue(result.accepted); self.assertEqual(result.missing_capabilities,["filesystem.write"])
  self.assertEqual(result.capability_report["missing"][0]["state"],"not_discovered")
 def test_catalog_cache_and_explicit_refresh(self):
  with tempfile.TemporaryDirectory() as tmp:
   root=Path(tmp); skill=root/"one"/"SKILL.md"; skill.parent.mkdir()
   skill.write_text("# One\n\nFirst procedure version.",encoding="utf-8")
   catalog=SkillCatalog([root]); first=catalog.get()
   skill.write_text("# One\n\nSecond procedure version.",encoding="utf-8")
   self.assertEqual(first[0].content_sha256,catalog.get()[0].content_sha256)
   refreshed=catalog.refresh(); self.assertNotEqual(first[0].content_sha256,refreshed[0].content_sha256)
   skill.write_text("# One\n\nThird procedure version.",encoding="utf-8")
   catalog.invalidate(); self.assertNotEqual(refreshed[0].content_sha256,catalog.get()[0].content_sha256)
 def test_runtime_caches_skills_but_refreshes_tools(self):
  with tempfile.TemporaryDirectory() as tmp:
   root=Path(tmp); skill=root/"one"/"SKILL.md"; skill.parent.mkdir()
   skill.write_text("# One\n\nA complete procedure for this test.",encoding="utf-8")
   tools=MutableTools(); runtime=SkillsRuntime([root],tools,Planner(),Executor())
   self.assertEqual(asyncio.run(runtime.handle("test procedure")).status,"COMPLETE")
   generation=runtime.skill_catalog.generation
   tools.items=[{"name":"lookup","capabilities":["web.read"],"connected":False}]
   self.assertEqual(asyncio.run(runtime.handle("test procedure")).status,"PARTIAL")
   self.assertEqual(runtime.skill_catalog.generation,generation); self.assertEqual(tools.calls,2)

if __name__=="__main__": unittest.main()
