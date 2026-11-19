"""Deterministic safety/compatibility gate around model-selected Skills and tools."""
from __future__ import annotations
from dataclasses import dataclass
from typing import Any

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

def validate_plan(plan: dict[str, Any], skills: list[dict], tools: list[dict], approved_tools: set[str] | None = None) -> RouteDecision:
    approved_tools = approved_tools or set()
    by_path = {s["path"]: s for s in skills}
    available_tools = {t["name"] for t in tools if t.get("available", True) and t.get("authorized", True)}
    available_capabilities = set(available_tools)
    for tool in tools:
        if tool.get("available", True) and tool.get("authorized", True):
            available_capabilities.update(tool.get("capabilities", []))
    tool_by_name = {t["name"]: t for t in tools}
    errors: list[str] = []
    missing: list[str] = []
    approval_required: list[str] = []
    recommendations: list[str] = []
    primary = plan.get("primary_skill")
    support = list(dict.fromkeys(plan.get("supporting_skills", [])))
    profiles = list(dict.fromkeys(plan.get("profiles", [])))
    requested_tools = list(dict.fromkeys(plan.get("tools", [])))
    selected = ([primary] if primary else []) + support + profiles
    for path in selected:
        if path not in by_path:
            errors.append(f"Unknown skill path: {path}")
        elif by_path[path].get("status", "active") != "active":
            errors.append(f"Skill is not active: {path}")
    if primary and primary in by_path:
        required = set(plan.get("required_capabilities", []))
        missing.extend(sorted(required - available_capabilities))
        if missing:
            recommendations.append("Find an enabled provider for: " + ", ".join(missing))
    for name in requested_tools:
        if name not in available_tools:
            errors.append(f"Tool not discovered or not authorized: {name}")
        elif tool_by_name[name].get("requires_approval", False) and name not in approved_tools:
            approval_required.append(name)
    if not primary and plan.get("task_is_substantive", False) and not plan.get("core_fallback", False):
        errors.append("Substantive task has no primary Skill and no explicit Core fallback")
    if approval_required:
        recommendations.append("Obtain explicit approval before calling: " + ", ".join(approval_required))
    return RouteDecision(not errors, primary, support, profiles, requested_tools, missing, approval_required, errors, recommendations)
