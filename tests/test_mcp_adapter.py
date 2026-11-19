import asyncio,unittest
from types import SimpleNamespace
from runtime.mcp_adapter import MCPServerConfig,MCPToolProvider

class FakeClient:
 def __init__(self,pages,result=None): self.pages=list(pages); self.result=result or SimpleNamespace(is_error=False,structured_content={"ok":True},content=[]); self.calls=[]
 async def __aenter__(self): return self
 async def __aexit__(self,*args): return False
 async def list_tools(self,cursor=None): return self.pages.pop(0)
 async def call_tool(self,name,args): self.calls.append((name,args)); return self.result

class MCPAdapterTests(unittest.TestCase):
 def test_namespaces_and_paginates(self):
  client=FakeClient([
   SimpleNamespace(tools=[SimpleNamespace(name="search",title="Search",description="Search",input_schema={"type":"object"})],next_cursor="next"),
   SimpleNamespace(tools=[SimpleNamespace(name="read",title=None,description="Read",input_schema={"type":"object"})],next_cursor=None)])
  provider=MCPToolProvider([MCPServerConfig("docs","https://mcp.example/mcp")],lambda url:client)
  tools=asyncio.run(provider.list_tools())
  self.assertEqual([t["name"] for t in tools],["docs::search","docs::read"])
  self.assertTrue(asyncio.run(provider.provider_status())[0]["connected"])
 def test_calls_only_currently_discovered_tool(self):
  client=FakeClient([SimpleNamespace(tools=[SimpleNamespace(name="lookup",title=None,description="Lookup",input_schema={"type":"object"})],next_cursor=None)])
  provider=MCPToolProvider([MCPServerConfig("db","https://db.example/mcp")],lambda url:client)
  asyncio.run(provider.list_tools()); result=asyncio.run(provider.call_tool("db::lookup",{"id":7}))
  self.assertEqual(client.calls,[("lookup",{"id":7})]); self.assertEqual(result["structured_content"],{"ok":True})
 def test_unauthorized_server_is_not_contacted(self):
  def forbidden(url): raise AssertionError("must not connect")
  provider=MCPToolProvider([MCPServerConfig("private","https://private.example/mcp",authorized=False)],forbidden)
  self.assertEqual(asyncio.run(provider.list_tools()),[])
  status=asyncio.run(provider.provider_status())[0]
  self.assertFalse(status["authorized"]); self.assertEqual(status["reason"],"authorization_not_granted")
 def test_duplicate_names_rejected(self):
  with self.assertRaises(ValueError):
   MCPToolProvider([MCPServerConfig("same","https://a"),MCPServerConfig("same","https://b")])

if __name__=="__main__": unittest.main()
