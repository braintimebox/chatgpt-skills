"""Evidence-based inventory of tool capabilities and provider state."""
from __future__ import annotations
from dataclasses import asdict, dataclass, field
from enum import StrEnum
from typing import Any, Iterable

class CapabilityState(StrEnum):
    AVAILABLE="available"
    NOT_DISCOVERED="not_discovered"
    NOT_CONNECTED="not_connected"
    UNAUTHORIZED="unauthorized"
    UNAVAILABLE="unavailable"

@dataclass(frozen=True)
class CapabilityProvider:
    name: str
    kind: str
    state: CapabilityState
    evidence: tuple[str,...]=()
    verified: bool=False

@dataclass
class CapabilityInventory:
    providers: dict[str,list[CapabilityProvider]]=field(default_factory=dict)

    @classmethod
    def from_tools(cls, tools: Iterable[dict[str,Any]], providers: Iterable[dict[str,Any]]=()):
        inventory=cls()
        for tool in tools:
            name=str(tool.get("name","")).strip()
            if not name: continue
            connected=bool(tool.get("connected",True))
            authorized=bool(tool.get("authorized",True))
            available=bool(tool.get("available",True))
            verified=bool(tool.get("verified",False))
            state=(CapabilityState.NOT_CONNECTED if not connected else
                   CapabilityState.UNAUTHORIZED if not authorized else
                   CapabilityState.UNAVAILABLE if not available else CapabilityState.AVAILABLE)
            evidence=tuple(label for flag,label in ((connected,"provider connected"),
                (authorized,"provider authorized"),(available,"tool reports available"),
                (verified,"provider reports verified")) if flag)
            provider=CapabilityProvider(name,"tool",state,evidence,verified)
            for capability in set([name,*tool.get("capabilities",[])]):
                if isinstance(capability,str) and capability.strip():
                    inventory.providers.setdefault(capability,[]).append(provider)
        for data in providers:
            name=str(data.get("name","")).strip()
            if not name: continue
            connected=bool(data.get("connected",False))
            authorized=bool(data.get("authorized",False))
            available=bool(data.get("available",True))
            state=(CapabilityState.NOT_CONNECTED if not connected else
                   CapabilityState.UNAUTHORIZED if not authorized else
                   CapabilityState.UNAVAILABLE if not available else CapabilityState.AVAILABLE)
            evidence=tuple(label for flag,label in ((connected,"provider connected"),
                (authorized,"provider authorized"),(available,"provider available")) if flag)
            provider=CapabilityProvider(name,"provider",state,evidence,False)
            for capability in data.get("capabilities",[]):
                if isinstance(capability,str) and capability.strip():
                    inventory.providers.setdefault(capability,[]).append(provider)
        return inventory

    def inspect(self, capability: str) -> dict[str,Any]:
        candidates=self.providers.get(capability,[])
        if not candidates:
            return {"capability":capability,"state":CapabilityState.NOT_DISCOVERED.value,
                    "providers":[],"verified":False}
        usable=[p for p in candidates if p.state==CapabilityState.AVAILABLE]
        if usable: state=CapabilityState.AVAILABLE
        else:
            priority=[CapabilityState.NOT_CONNECTED,CapabilityState.UNAUTHORIZED,CapabilityState.UNAVAILABLE]
            state=next((s for s in priority if any(p.state==s for p in candidates)),
                       CapabilityState.NOT_DISCOVERED)
        return {"capability":capability,"state":state.value,
                "providers":[asdict(p)|{"state":p.state.value} for p in candidates],
                "verified":any(p.verified for p in usable)}

    def analyze(self, required: Iterable[str], require_verified: Iterable[str]=()) -> dict[str,Any]:
        verified_required=set(require_verified)
        reports=[self.inspect(x) for x in sorted(set(required)|verified_required)]
        missing=[r for r in reports if r["state"]!=CapabilityState.AVAILABLE.value]
        unverified=[r for r in reports if r["state"]==CapabilityState.AVAILABLE.value
                    and r["capability"] in verified_required and not r["verified"]]
        return {"required":reports,"missing":missing,"unverified":unverified,
                "ready":not missing and not unverified}

    def summary(self) -> dict[str,Any]:
        return {"capabilities":sorted(self.providers),
                "provider_count":sum(len(v) for v in self.providers.values())}
