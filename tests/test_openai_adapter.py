import asyncio,json,unittest,hashlib,re
from types import SimpleNamespace
from runtime.openai_adapter import OpenAIResponsesPlanner,OpenAIResponsesExecutor

class FakeResponses:
 def __init__(self,responses): self.responses=list(responses); self.calls=[]
 async def create(self,**kwargs): self.calls.append(kwargs); return self.responses.pop(0)
class FakeProvider:
 def __init__(self): self.calls=[]
 async def call_tool(self,name,arguments): self.calls.append((name,arguments)); return {"ok":True,"value":42}
class PassingVerifier:
 async def verify(self,request,answer,tool_calls,tool_results):
  passed=bool(answer.strip()) and bool(tool_results)
  return {"verified":passed,"acceptance_checks":[{"name":"tool-result-present","passed":passed}],
          "evidence":["test verifier observed tool result"]}

class OpenAIAdapterTests(unittest.TestCase):
 def test_planner_uses_strict_schema_and_disables_storage(self):
  plan={"primary_skill":"skill/SKILL.md","supporting_skills":[],"profiles":[],"tools":[],
   "required_capabilities":[],"require_verified_capabilities":[],"task_is_substantive":True,
   "core_fallback":False,"rationale":"fit","acceptance_criteria":["answer"]}
  api=FakeResponses([SimpleNamespace(output_text=json.dumps(plan))])
  result=asyncio.run(OpenAIResponsesPlanner(SimpleNamespace(responses=api),"test-model").create_plan(
   "do work",[{"path":"skill/SKILL.md"}],[]))
  self.assertEqual(result["primary_skill"],"skill/SKILL.md")
  self.assertTrue(api.calls[0]["text"]["format"]["strict"])
  self.assertFalse(api.calls[0]["store"])
 def test_executor_calls_supplied_tool_and_requires_verifier(self):
  call=SimpleNamespace(type="function_call",name="lookup",call_id="call_1",arguments='{"q":"x"}')
  api=FakeResponses([SimpleNamespace(id="r1",output=[call],output_text=""),
                     SimpleNamespace(id="r2",output=[],output_text="Found answer.")])
  provider=FakeProvider()
  result=asyncio.run(OpenAIResponsesExecutor(SimpleNamespace(responses=api),"test-model").run(
   "find",{}, {},[{"name":"lookup","inputSchema":{"type":"object"}}],provider))
  self.assertEqual(provider.calls,[("lookup",{"q":"x"})]); self.assertFalse(result["verified"])
  self.assertFalse(result["acceptance_checks"][0]["passed"])
  self.assertFalse(api.calls[0]["store"]); self.assertFalse(api.calls[1]["store"])
  self.assertNotIn("previous_response_id",api.calls[1])
 def test_independent_verifier_can_pass(self):
  call=SimpleNamespace(type="function_call",name="lookup",call_id="call_1",arguments="{}")
  api=FakeResponses([SimpleNamespace(id="r1",output=[call],output_text=""),
                     SimpleNamespace(id="r2",output=[],output_text="Verified answer.")])
  result=asyncio.run(OpenAIResponsesExecutor(SimpleNamespace(responses=api),"test-model",PassingVerifier()).run(
   "find",{}, {},[{"name":"lookup"}],FakeProvider()))
  self.assertTrue(result["verified"])
 def test_mcp_namespace_is_mapped_to_api_safe_function_name(self):
  original="mail-server::send_email"
  alias="tool_"+hashlib.sha256(original.encode("utf-8")).hexdigest()[:20]
  call=SimpleNamespace(type="function_call",name=alias,call_id="call_1",arguments="{}")
  api=FakeResponses([SimpleNamespace(id="r1",output=[call],output_text=""),
                     SimpleNamespace(id="r2",output=[],output_text="Sent.")])
  provider=FakeProvider()
  asyncio.run(OpenAIResponsesExecutor(SimpleNamespace(responses=api),"test-model").run(
   "send",{}, {},[{"name":original}],provider))
  declared=api.calls[0]["tools"][0]["name"]
  self.assertEqual(declared,alias)
  self.assertRegex(declared,r"^[A-Za-z0-9_-]{1,128}$")
  self.assertEqual(provider.calls,[(original,{})])
 def test_stateless_replay_preserves_reasoning_items(self):
  call=SimpleNamespace(type="function_call",name="lookup",call_id="call_1",arguments="{}")
  reasoning=SimpleNamespace(type="reasoning",encrypted_content="ciphertext")
  api=FakeResponses([SimpleNamespace(id="r1",output=[reasoning,call],output_text=""),
                     SimpleNamespace(id="r2",output=[],output_text="done")])
  asyncio.run(OpenAIResponsesExecutor(SimpleNamespace(responses=api),"test-model").run(
   "find",{}, {},[{"name":"lookup"}],FakeProvider()))
  replay=api.calls[1]["input"]
  self.assertTrue(any(x.get("type")=="reasoning" and x.get("encrypted_content")=="ciphertext" for x in replay))
  self.assertTrue(any(x.get("type")=="function_call_output" for x in replay))
 def test_tool_call_budget(self):
  calls=[SimpleNamespace(type="function_call",name="lookup",call_id=f"c{i}",arguments="{}") for i in range(2)]
  api=FakeResponses([SimpleNamespace(id="r1",output=calls,output_text="")])
  with self.assertRaises(RuntimeError):
   asyncio.run(OpenAIResponsesExecutor(SimpleNamespace(responses=api),"test-model",max_tool_calls=1).run(
    "find",{}, {},[{"name":"lookup"}],FakeProvider()))

if __name__=="__main__": unittest.main()
