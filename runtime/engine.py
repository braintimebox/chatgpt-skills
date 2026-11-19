"""Python orchestration core with cached Skills and per-request tool discovery."""
from __future__ import annotations
from dataclasses import dataclass,field
from pathlib import Path
from typing import Any,Protocol
from .catalog import SkillCatalog
from .router import validate_plan

class ToolProvider(Protocol):
    async def list_tools(self)->list[dict[str,Any]]: ...
    async def call_tool(self,name:str,arguments:dict[str,Any])->Any: ...
class Planner(Protocol):
    async def create_plan(self,request:str,skills:list[dict],tools:list[dict],conversation_context:str="")->dict[str,Any]: ...
class Executor(Protocol):
    async def run(self,request:str,plan:dict[str,Any],skill_contents:dict[str,str],tools:list[dict],tool_provider:ToolProvider)->dict[str,Any]: ...

class AllowlistedToolProvider:
    """Expose only tools selected and approved by the runtime."""
    def __init__(self,provider:ToolProvider,allowed:set[str],catalog:list[dict]):
        self.provider=provider; self.allowed=frozenset(allowed)
        self.catalog=[t for t in catalog if t.get("name") in self.allowed]
    async def list_tools(self)->list[dict[str,Any]]: return self.catalog
    async def call_tool(self,name:str,arguments:dict[str,Any])->Any:
        if name not in self.allowed: raise PermissionError(f"Tool is outside the approved task allowlist: {name}")
        return await self.provider.call_tool(name,arguments)

@dataclass
class RuntimeResult:
    status:str
    plan:dict[str,Any]|None=None
    output:dict[str,Any]|None=None
    limitations:list[str]=field(default_factory=list)
    recommendations:list[str]=field(default_factory=list)
    capability_report:dict[str,Any]=field(default_factory=dict)
    trace:list[dict[str,Any]]=field(default_factory=list)

class SkillsRuntime:
    def __init__(self,skill_roots:list[Path],tool_provider:ToolProvider,planner:Planner,executor:Executor):
        self.skill_roots=skill_roots; self.tool_provider=tool_provider
        self.planner=planner; self.executor=executor
        self.skill_catalog=SkillCatalog(skill_roots)
    def refresh_skills(self): return self.skill_catalog.refresh()
    def invalidate_skills(self): self.skill_catalog.invalidate()

    async def handle(self,request:str,conversation_context:str="",approved_tools:set[str]|None=None)->RuntimeResult:
        trace=[]; records=self.skill_catalog.get()
        skills=[r.public_metadata() for r in records]
        trace.append({"stage":"skill_discovery","count":len(skills),"generation":self.skill_catalog.generation})
        # Refresh provider state on every request; authorization must not go stale.
        tools=await self.tool_provider.list_tools()
        status_method=getattr(self.tool_provider,"provider_status",None)
        providers=await status_method() if status_method else []
        trace.append({"stage":"tool_discovery","count":len(tools),"providers":providers})
        plan=await self.planner.create_plan(request,skills,tools,conversation_context)
        trace.append({"stage":"intent_and_route","primary_skill":plan.get("primary_skill")})
        decision=validate_plan(plan,skills,tools,approved_tools,providers)
        if not decision.accepted:
            return RuntimeResult("BLOCKED",plan,limitations=decision.errors,recommendations=decision.recommendations,
                                 capability_report=decision.capability_report,trace=trace)
        if decision.missing_capabilities:
            return RuntimeResult("PARTIAL",plan,limitations=["Required capabilities are not ready: "+", ".join(decision.missing_capabilities)],
                                 recommendations=decision.recommendations,capability_report=decision.capability_report,trace=trace)
        if decision.approval_required:
            return RuntimeResult("BLOCKED",plan,limitations=["Explicit approval required for: "+", ".join(decision.approval_required)],
                                 recommendations=decision.recommendations,capability_report=decision.capability_report,trace=trace)
        selected=([decision.primary_skill] if decision.primary_skill else [])+decision.supporting_skills+decision.profiles
        content={r.path:Path(r.path).read_text(encoding="utf-8") for r in records if r.path in selected}
        if decision.primary_skill and decision.primary_skill not in content:
            return RuntimeResult("BLOCKED",plan,limitations=["Selected Skill could not be loaded"],
                                 capability_report=decision.capability_report,trace=trace)
        trace.append({"stage":"skill_load","paths":sorted(content),
                      "skill_hashes":{r.path:r.content_sha256 for r in records if r.path in selected}})
        restricted=AllowlistedToolProvider(self.tool_provider,set(decision.tools),tools)
        output=await self.executor.run(request,plan,content,await restricted.list_tools(),restricted)
        trace.append({"stage":"execution","tool_calls":output.get("tool_calls",[])})
        failed=[x for x in output.get("acceptance_checks",[]) if not x.get("passed",False)]
        if failed:
            return RuntimeResult("PARTIAL",plan,output,
                limitations=["Acceptance checks failed: "+"; ".join(x.get("name","unnamed") for x in failed)],
                recommendations=output.get("recommendations",[]),capability_report=decision.capability_report,trace=trace)
        if not output.get("verified",False):
            return RuntimeResult("PARTIAL",plan,output,limitations=["Executor did not provide verification evidence"],
                                 recommendations=output.get("recommendations",[]),capability_report=decision.capability_report,trace=trace)
        trace.append({"stage":"verification","passed":True})
        return RuntimeResult("COMPLETE",plan,output,recommendations=output.get("recommendations",[]),
                             capability_report=decision.capability_report,trace=trace)
