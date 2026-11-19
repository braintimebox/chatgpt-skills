"""Adapter-based orchestration loop; concrete OpenAI/MCP adapters are deployment-specific."""
from __future__ import annotations
from dataclasses import dataclass,field
from pathlib import Path
from typing import Any,Protocol
from .catalog import discover_skills
from .router import validate_plan

class ToolProvider(Protocol):
    async def list_tools(self)->list[dict[str,Any]]: ...
    async def call_tool(self,name:str,arguments:dict[str,Any])->Any: ...
class Planner(Protocol):
    async def create_plan(self,request:str,skills:list[dict],tools:list[dict],conversation_context:str="")->dict[str,Any]: ...
class Executor(Protocol):
    async def run(self,request:str,plan:dict[str,Any],skill_contents:dict[str,str],tools:list[dict],tool_provider:ToolProvider)->dict[str,Any]: ...

@dataclass
class RuntimeResult:
    status:str; plan:dict[str,Any]|None=None; output:dict[str,Any]|None=None
    limitations:list[str]=field(default_factory=list); recommendations:list[str]=field(default_factory=list); trace:list[dict[str,Any]]=field(default_factory=list)

class SkillsRuntime:
    def __init__(self,skill_roots:list[Path],tool_provider:ToolProvider,planner:Planner,executor:Executor):
        self.skill_roots=skill_roots; self.tool_provider=tool_provider; self.planner=planner; self.executor=executor
    async def handle(self,request:str,conversation_context:str="")->RuntimeResult:
        trace=[]; records=discover_skills(self.skill_roots); skills=[r.public_metadata() for r in records]
        trace.append({"stage":"skill_discovery","count":len(skills)})
        tools=await self.tool_provider.list_tools(); trace.append({"stage":"tool_discovery","count":len(tools)})
        plan=await self.planner.create_plan(request,skills,tools,conversation_context)
        trace.append({"stage":"intent_and_route","primary_skill":plan.get("primary_skill")})
        decision=validate_plan(plan,skills,tools)
        if not decision.accepted: return RuntimeResult("BLOCKED",plan,limitations=decision.errors,recommendations=decision.recommendations,trace=trace)
        if decision.missing_capabilities: return RuntimeResult("PARTIAL",plan,limitations=["Missing capabilities: "+", ".join(decision.missing_capabilities)],recommendations=decision.recommendations,trace=trace)
        selected=([decision.primary_skill] if decision.primary_skill else [])+decision.supporting_skills+decision.profiles
        content={r.path:Path(r.path).read_text(encoding="utf-8") for r in records if r.path in selected}
        if decision.primary_skill and decision.primary_skill not in content:
            return RuntimeResult("BLOCKED",plan,limitations=["Selected Skill could not be loaded"],trace=trace)
        trace.append({"stage":"skill_load","paths":sorted(content)})
        output=await self.executor.run(request,plan,content,tools,self.tool_provider)
        trace.append({"stage":"execution","tool_calls":output.get("tool_calls",[])})
        failed=[x for x in output.get("acceptance_checks",[]) if not x.get("passed",False)]
        if failed: return RuntimeResult("PARTIAL",plan,output,limitations=["Acceptance checks failed: "+"; ".join(x.get("name","unnamed") for x in failed)],recommendations=output.get("recommendations",[]),trace=trace)
        if not output.get("verified",False): return RuntimeResult("PARTIAL",plan,output,limitations=["Executor did not provide verification evidence"],recommendations=output.get("recommendations",[]),trace=trace)
        trace.append({"stage":"verification","passed":True})
        return RuntimeResult("COMPLETE",plan,output,recommendations=output.get("recommendations",[]),trace=trace)
