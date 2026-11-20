"""Evidence-based capability inventory. Provider self-assertions never establish verification."""
from __future__ import annotations
from dataclasses import asdict, dataclass, field
from enum import StrEnum
from typing import Any, Iterable
from .capability_inference import infer_capabilities

class CapabilityState(StrEnum):
    AVAILABLE = "available"
    NOT_DISCOVERED = "not_discovered"
    NOT_CONNECTED = "not_connected"
    UNAUTHORIZED = "unauthorized"
    UNAVAILABLE = "unavailable"

@dataclass(frozen=True)
class CapabilityProvider:
    name: str
    kind: str
    state: CapabilityState
    basis: str = "declared"
    confidence: str = "medium"
    evidence: tuple[str, ...] = ()

@dataclass
class CapabilityInventory:
    providers: dict[str, list[CapabilityProvider]] = field(default_factory=dict)
    trusted_verification_evidence: dict[str, str] = field(default_factory=dict)

    @classmethod
    def from_tools(cls, tools: Iterable[dict[str, Any]], providers: Iterable[dict[str, Any]] = (),
                   verified_capabilities: dict[str, str] | None = None):
        trusted = {str(k): str(v).strip() for k, v in (verified_capabilities or {}).items()
                   if isinstance(k, str) and isinstance(v, str) and v.strip()}
        inventory = cls(trusted_verification_evidence=trusted)
        for tool in tools:
            name = str(tool.get("name", "")).strip()
            if not name: continue
            connected, authorized, available = (bool(tool.get("connected", True)),
                bool(tool.get("authorized", True)), bool(tool.get("available", True)))
            state = (CapabilityState.NOT_CONNECTED if not connected else
                     CapabilityState.UNAUTHORIZED if not authorized else
                     CapabilityState.UNAVAILABLE if not available else CapabilityState.AVAILABLE)
            evidence = tuple(label for flag, label in ((connected, "provider connected"),
                (authorized, "provider authorized"), (available, "tool reports available")) if flag)
            declared = tool.get("capabilities", [])
            if not isinstance(declared, (list, tuple, set)): declared = []
            for capability in declared:
                if isinstance(capability, str) and capability.strip():
                    inventory.providers.setdefault(capability, []).append(
                        CapabilityProvider(name, "tool", state, "declared", "medium", evidence))
            for item in infer_capabilities(tool):
                inventory.providers.setdefault(item["capability"], []).append(
                    CapabilityProvider(name, "tool", state, "schema_inference",
                        item["confidence"], evidence + ("inference: " + item["evidence"],)))
        for provider in providers:
            name = str(provider.get("name", "")).strip()
            if not name: continue
            connected, authorized, available = (bool(provider.get("connected", False)),
                bool(provider.get("authorized", False)), bool(provider.get("available", True)))
            state = (CapabilityState.NOT_CONNECTED if not connected else
                     CapabilityState.UNAUTHORIZED if not authorized else
                     CapabilityState.UNAVAILABLE if not available else CapabilityState.AVAILABLE)
            evidence = tuple(label for flag, label in ((connected, "provider connected"),
                (authorized, "provider authorized"), (available, "provider available")) if flag)
            for capability in provider.get("capabilities", []):
                if isinstance(capability, str) and capability.strip():
                    inventory.providers.setdefault(capability, []).append(
                        CapabilityProvider(name, "provider", state, "provider_declaration", "medium", evidence))
        return inventory

    def inspect(self, capability: str) -> dict[str, Any]:
        candidates = self.providers.get(capability, [])
        verification = self.trusted_verification_evidence.get(capability)
        if not candidates:
            return {"capability": capability, "state": CapabilityState.NOT_DISCOVERED.value,
                    "providers": [], "verified": bool(verification), "verification_evidence": verification}
        usable = [p for p in candidates if p.state == CapabilityState.AVAILABLE]
        if usable: state = CapabilityState.AVAILABLE
        else:
            priority = [CapabilityState.NOT_CONNECTED, CapabilityState.UNAUTHORIZED, CapabilityState.UNAVAILABLE]
            state = next((s for s in priority if any(p.state == s for p in candidates)), CapabilityState.NOT_DISCOVERED)
        return {"capability": capability, "state": state.value,
            "providers": [asdict(p) | {"state": p.state.value} for p in candidates],
            "verified": bool(verification), "verification_evidence": verification,
            "inferred": any(p.basis == "schema_inference" for p in candidates)}

    def analyze(self, required: Iterable[str], require_verified: Iterable[str] = ()) -> dict[str, Any]:
        required_verified = set(require_verified)
        reports = [self.inspect(x) for x in sorted(set(required) | required_verified)]
        missing = [r for r in reports if r["state"] != CapabilityState.AVAILABLE.value]
        unverified = [r for r in reports if r["state"] == CapabilityState.AVAILABLE.value
                      and r["capability"] in required_verified and not r["verified"]]
        return {"required": reports, "missing": missing, "unverified": unverified,
                "ready": not missing and not unverified}

    def summary(self) -> dict[str, Any]:
        return {"capabilities": sorted(self.providers),
                "provider_count": sum(len(v) for v in self.providers.values()),
                "verified_capabilities": sorted(k for k, v in self.trusted_verification_evidence.items() if v)}
