"""Optional MCP Python SDK provider with namespacing and pagination."""
from __future__ import annotations
from dataclasses import dataclass
from typing import Any,Callable

@dataclass(frozen=True)
class MCPServerConfig:
 name:str
 url:str
 authorized:bool=True
 enabled:bool=True

class MCPToolProvider:
 def __init__(self,servers:list[MCPServerConfig],client_factory:Callable[[str],Any]|None=None):
  self.servers={s.name:s for s in servers}
  if len(self.servers)!=len(servers): raise ValueError("MCP server names must be unique")
  self.client_factory=client_factory; self._status=[]; self._tool_index={}
 def _client(self,url:str):
  if self.client_factory: return self.client_factory(url)
  try: from mcp import Client
  except ImportError as exc: raise RuntimeError("Install optional dependency mcp to use MCP adapter") from exc
  return Client(url)
 async def list_tools(self)->list[dict[str,Any]]:
  found=[]; statuses=[]; index={}
  for config in self.servers.values():
   if not config.enabled:
    statuses.append({"name":config.name,"connected":False,"authorized":config.authorized,
                     "available":False,"reason":"disabled_by_configuration"}); continue
   if not config.authorized:
    statuses.append({"name":config.name,"connected":False,"authorized":False,
                     "available":False,"reason":"authorization_not_granted"}); continue
   try:
    async with self._client(config.url) as client:
     cursor=None
     while True:
      page=await client.list_tools(cursor=cursor)
      for tool in page.tools:
       name=f"{config.name}::{tool.name}"; index[name]=(config.name,tool.name)
       found.append({"name":name,"server":config.name,"remote_name":tool.name,
        "title":getattr(tool,"title",None),"description":getattr(tool,"description","") or "",
        "inputSchema":getattr(tool,"input_schema",None) or {"type":"object","properties":{}},
        "connected":True,"authorized":True,"available":True,"verified":False})
      cursor=getattr(page,"next_cursor",None)
      if cursor is None: break
    statuses.append({"name":config.name,"connected":True,"authorized":True,"available":True})
   except Exception as exc:
    # Exception messages can echo URLs or credentials; store only the class.
    statuses.append({"name":config.name,"connected":False,"authorized":True,
                     "available":False,"reason":type(exc).__name__})
  self._status=statuses; self._tool_index=index
  return found
 async def provider_status(self)->list[dict[str,Any]]: return list(self._status)
 async def call_tool(self,name:str,arguments:dict[str,Any])->Any:
  target=self._tool_index.get(name)
  if target is None: raise PermissionError(f"MCP tool not discovered in current catalog: {name}")
  server,remote=target; config=self.servers[server]
  if not config.enabled or not config.authorized: raise PermissionError(f"MCP server disabled or unauthorized: {server}")
  async with self._client(config.url) as client: result=await client.call_tool(remote,arguments)
  content=[]
  for block in getattr(result,"content",[]) or []:
   text=getattr(block,"text",None)
   content.append({"type":"text","text":text} if text is not None else {"type":getattr(block,"type","unknown")})
  return {"is_error":bool(getattr(result,"is_error",False)),
          "structured_content":getattr(result,"structured_content",None),"content":content}
