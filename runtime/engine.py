"""Capability-aware runtime with local module discovery and explicit expansion gating."""
from __future__ import annotations
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Protocol
from .catalog import SkillCatalog
from .capability_inference import enrich_tool_metadata
from .intent import is_explicit_capability_expansion_request
from .router import validate_plan
from .retrieval import CapabilityRetriever, Embedder

class ToolProvider(Protocol):
    async def list_tools(self) -> list[dict[str, Any]]: ...
    async def call_tool(self, name: str, arguments: dict[str, Any]) -> Any: ...
class Planner(Protocol):
    async def create_plan(self, request: str, skills: list[dict], tools: list[dict], conversation_context: str = "") -> dict[str, Any]: ...
class Executor(Protocol):
    async def run(self, request: str, plan: dict[str, Any], skill_contents: dict[str, str], tools: list[dict], tool_provider: ToolProvider) -> dict[str, Any]: ...

class AllowlistedToolProvider:
    def __init__(self, provider: ToolProvider, allowed: set[str], catalog: list[dict]):
        self.provider, self.allowed = provider, frozenset(allowed)
        self.catalog = [t for t in catalog if t.get("name") in self.allowed]
    async def list_tools(self): return self.catalog
    async def call_tool(self, name: str, arguments: dict[str, Any]):
        if name not in self.allowed: raise PermissionError(f"Tool is outside the approved task allowlist: {name}")
        return await self.provider.call_tool(name, arguments)

@dataclass
class RuntimeResult:
    status: str
    plan: dict[str, Any] | None = None
    output: dict[str, Any] | None = None
    limitations: list[str] = field(default_factory=list)
    recommendations: list[str] = field(default_factory=list)
    capability_report: dict[str, Any] = field(default_factory=dict)
    trace: list[dict[str, Any]] = field(default_factory=list)

class SkillsRuntime:
    def __init__(self, skill_roots: list[Path], tool_provider: ToolProvider, planner: Planner,
                 executor: Executor, verified_capabilities: dict[str, str] | None = None,
                 embedder: Embedder | None = None,
                 selection_evidence: dict[str, dict[str, Any]] | None = None):
        self.skill_roots, self.tool_provider = skill_roots, tool_provider
        self.planner, self.executor = planner, executor
        self.verified_capabilities = {str(k): str(v).strip() for k,v in (verified_capabilities or {}).items()
                                      if isinstance(k,str) and isinstance(v,str) and v.strip()}
        self.skill_catalog = SkillCatalog(skill_roots)
        self.retriever = CapabilityRetriever(embedder=embedder, evidence=selection_evidence)
    def refresh_skills(self): return self.skill_catalog.refresh()
    def invalidate_skills(self): self.skill_catalog.invalidate()

    async def handle(self, request: str, conversation_context: str = "", approved_tools: set[str] | None = None) -> RuntimeResult:
        trace, records = [], self.skill_catalog.get()
        explicit = is_explicit_capability_expansion_request(request)
        explicit_modules = {r.path for r in records if r.activation_policy == "explicit_only" and explicit}
        eligible = [r for r in records if r.activation_policy == "automatic" or r.path in explicit_modules]
        all_skills = [r.public_metadata() for r in eligible]
        skills, skill_retrieval = await self.retriever.retrieve_skills(request, all_skills)
        # Explicitly activated modules bypass lexical retrieval so an explicit request cannot hide its own Skill.
        included_paths = {s["path"] for s in skills}
        for module in all_skills:
            if module["path"] in explicit_modules and module["path"] not in included_paths:
                candidate = dict(module)
                candidate["_retrieval"] = {"method": "explicit_activation_gate", "ranking_evidence": None}
                skills.append(candidate)
        skill_retrieval["explicit_modules_included"] = len(explicit_modules)
        trace.append({"stage":"skill_discovery","count":len(all_skills),"candidate_count":len(skills),
                      "retrieval":skill_retrieval,"generation":self.skill_catalog.generation,
                      "explicit_capability_expansion":explicit})
        raw_tools = await self.tool_provider.list_tools()
        tools = enrich_tool_metadata(raw_tools)
        tool_candidates, tool_retrieval = await self.retriever.retrieve_tools(request, tools)
        status_method = getattr(self.tool_provider, "provider_status", None)
        providers = await status_method() if status_method else []
        trace.append({"stage":"tool_discovery","count":len(tools),"candidate_count":len(tool_candidates),
                      "retrieval":tool_retrieval,"providers":providers,
                      "inferred_capability_candidates":sum(len(t["inferred_capabilities"]) for t in tools)})
        plan = await self.planner.create_plan(request, skills, tool_candidates, conversation_context)
        trace.append({"stage":"intent_and_route","primary_skill":plan.get("primary_skill")})
        decision = validate_plan(plan, all_skills, tools, approved_tools, providers, explicit_modules,
                                 self.verified_capabilities, {t['name'] for t in tool_candidates},
                                 {s['path'] for s in skills})
        if not decision.accepted:
            return RuntimeResult("BLOCKED",plan,limitations=decision.errors,recommendations=decision.recommendations,
                                 capability_report=decision.capability_report,trace=trace)
        if decision.missing_capabilities:
            return RuntimeResult("PARTIAL",plan,limitations=["Required capabilities are not ready: "+", ".join(decision.missing_capabilities)],
                                 recommendations=decision.recommendations,capability_report=decision.capability_report,trace=trace)
        if decision.approval_required:
            return RuntimeResult("BLOCKED",plan,limitations=["Explicit approval required for: "+", ".join(decision.approval_required)],
                                 recommendations=decision.recommendations,capability_report=decision.capability_report,trace=trace)
        selected = ([decision.primary_skill] if decision.primary_skill else []) + decision.supporting_skills + decision.profiles
        content = {r.path: Path(r.path).read_text(encoding="utf-8") for r in eligible if r.path in selected}
        if decision.primary_skill and decision.primary_skill not in content:
            return RuntimeResult("BLOCKED",plan,limitations=["Selected Skill could not be loaded"],capability_report=decision.capability_report,trace=trace)
        trace.append({"stage":"skill_load","paths":sorted(content),"skill_hashes":{r.path:r.content_sha256 for r in eligible if r.path in selected}})
        restricted = AllowlistedToolProvider(self.tool_provider, set(decision.tools), tool_candidates)
        output = await self.executor.run(request, plan, content, await restricted.list_tools(), restricted)
        trace.append({"stage":"execution","tool_calls":output.get("tool_calls",[])})
        checks = output.get("acceptance_checks", [])
        failed = [x for x in checks if not x.get("passed", False)]
        if failed:
            return RuntimeResult("PARTIAL",plan,output,limitations=["Acceptance checks failed: "+"; ".join(x.get("name","unnamed") for x in failed)],
                                 recommendations=output.get("recommendations",[]),capability_report=decision.capability_report,trace=trace)
        evidence = output.get("verification_evidence", [])
        if not output.get("verified",False) or not checks or not evidence:
            return RuntimeResult("PARTIAL",plan,output,limitations=["Independent verification evidence is missing or incomplete"],
                                 recommendations=output.get("recommendations",[]),capability_report=decision.capability_report,trace=trace)
        trace.append({"stage":"verification","passed":True,"evidence_count":len(evidence)})
        return RuntimeResult("COMPLETE",plan,output,recommendations=output.get("recommendations",[]),
                             capability_report=decision.capability_report,trace=trace)
