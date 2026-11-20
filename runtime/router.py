"""Deterministic route validation, explicit activation and capability gap analysis."""
from __future__ import annotations
from dataclasses import dataclass
from typing import Any
from .capabilities import CapabilityInventory

@dataclass
class RouteDecision:
    accepted: bool
    primary_skill: str | None
    supporting_skills: list[str]
    profiles: list[str]
    tools: list[str]
    missing_capabilities: list[str]
    approval_required: list[str]
    errors: list[str]
    recommendations: list[str]
    capability_report: dict[str, Any]

def validate_plan(plan: dict[str, Any], skills: list[dict], tools: list[dict],
                  approved_tools: set[str] | None = None,
                  provider_status: list[dict[str, Any]] | None = None,
                  explicit_modules: set[str] | None = None,
                  verified_capabilities: dict[str, str] | None = None,
                  candidate_tool_names: set[str] | None = None,
                  candidate_skill_paths: set[str] | None = None) -> RouteDecision:
    approved_tools, explicit_modules = approved_tools or set(), explicit_modules or set()
    candidate_tool_names = candidate_tool_names
    candidate_skill_paths = candidate_skill_paths
    by_path = {s["path"]: s for s in skills}
    tool_by_name = {t["name"]: t for t in tools if t.get("name")}
    available_tools = {n for n,t in tool_by_name.items() if t.get("available",True) and t.get("authorized",True) and t.get("connected",True)}
    inventory = CapabilityInventory.from_tools(tools, provider_status or [], verified_capabilities)
    errors, approvals, recommendations = [], [], []
    primary = plan.get("primary_skill")
    support = list(dict.fromkeys(plan.get("supporting_skills", [])))
    profiles = list(dict.fromkeys(plan.get("profiles", [])))
    requested_tools = list(dict.fromkeys(plan.get("tools", [])))
    for path in ([primary] if primary else []) + support + profiles:
        record = by_path.get(path)
        if record is None: errors.append(f"Unknown skill path: {path}"); continue
        if record.get("status", "active") != "active": errors.append(f"Skill is not active: {path}")
        if candidate_skill_paths is not None and path not in candidate_skill_paths:
            errors.append(f"Skill is outside the bounded retrieval candidate set: {path}")
        policy = record.get("activation_policy", "automatic")
        if policy == "explicit_only" and path not in explicit_modules:
            errors.append(f"Explicit user request required to activate module: {path}")
        elif policy not in {"automatic", "explicit_only"}:
            errors.append(f"Invalid activation policy for module: {path}")
    report = inventory.analyze(plan.get("required_capabilities", []), plan.get("require_verified_capabilities", []))
    missing = [r["capability"] for r in report["missing"]]
    missing.extend(r["capability"] for r in report["unverified"] if r["capability"] not in missing)
    if report["missing"]:
        recommendations.append("Capability gap: " + ", ".join(f"{r['capability']} ({r['state']})" for r in report["missing"]))
    if report["unverified"]:
        recommendations.append("Independent verification required for: " + ", ".join(r["capability"] for r in report["unverified"]))
    for name in requested_tools:
        if candidate_tool_names is not None and name not in candidate_tool_names:
            errors.append(f'Tool is outside the bounded retrieval candidate set: {name}')
            continue
        if name not in available_tools:
            tool = tool_by_name.get(name)
            if tool is None: errors.append(f"Tool not discovered: {name}")
            elif not tool.get("connected", True): errors.append(f"Tool provider is not connected: {name}")
            elif not tool.get("authorized", True): errors.append(f"Tool is not authorized: {name}")
            else: errors.append(f"Tool is unavailable: {name}")
        elif tool_by_name[name].get("requires_approval", False) and name not in approved_tools:
            approvals.append(name)
    if not primary and plan.get("task_is_substantive", False) and not plan.get("core_fallback", False):
        errors.append("Substantive task has no primary Skill and no explicit Core fallback")
    if approvals: recommendations.append("Obtain explicit approval before calling: " + ", ".join(approvals))
    return RouteDecision(not errors, primary, support, profiles, requested_tools, missing, approvals, errors, recommendations, report)
