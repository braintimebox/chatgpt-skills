"""Dependency graph validation and change-impact analysis for registry schema v1/v2/v3."""
from __future__ import annotations
import json
import re
from collections import defaultdict, deque
from pathlib import Path
from typing import Any

RELATION_TYPES = {"handoff", "conditional", "context", "contract", "reference", "test"}
SEMVER = re.compile(r"^(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)(?:-[0-9A-Za-z.-]+)?(?:\+[0-9A-Za-z.-]+)?$")
CONTRACT_VERSION = re.compile(r"^\d+\.\d+(?:\.\d+)?$")

def _valid_string(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())

def _module_maps(registry: dict[str, Any]):
    by_id, by_path = {}, {}
    for item in registry.get("modules", []):
        if isinstance(item, dict):
            if _valid_string(item.get("id")): by_id[item["id"]] = item
            if _valid_string(item.get("path")): by_path[item["path"]] = item
    return by_id, by_path

def validate_registry(registry: dict[str, Any]) -> list[str]:
    """Validate schema v1/v2 legacy records and the metadata-only v3 contract."""
    errors = []
    if not isinstance(registry, dict):
        return ["Registry root must be an object"]
    schema = registry.get("schema_version", 1)
    if type(schema) is not int or schema not in (1, 2, 3):
        return [f"Unsupported schema_version: {schema!r}"]
    runtime = registry.get("runtime_version")
    if runtime is not None and (not isinstance(runtime, str) or not SEMVER.fullmatch(runtime)):
        errors.append(f"Invalid runtime_version: {runtime!r}")
    modules = registry.get("modules", [])
    if not isinstance(modules, list):
        return errors + ["'modules' must be a list"]
    by_id, by_path = _module_maps(registry)
    hard_graph = defaultdict(list)
    providers = defaultdict(list)
    if schema >= 3 and "skillrun" in registry:
        errors.append("Registry schema v3 must contain module metadata only; move skillrun contracts into their owning Skill")
    for index, item in enumerate(modules):
        if not isinstance(item, dict):
            errors.append(f"Registry entry {index} must be an object")
            continue
        path = item.get("path", f"entry[{index}]")
        if not _valid_string(path):
            errors.append(f"Invalid module path at entry {index}")
            continue
        if schema >= 3:
            if "route_when" in item:
                errors.append(f"Semantic routing belongs in 00_LINKS.md, not Registry: {path}")
            compatibility = item.get("compatibility")
            if not isinstance(compatibility, dict):
                errors.append(f"Registry v3 requires compatibility metadata for {path}")
            else:
                status = compatibility.get("status")
                if not _valid_string(status) or status not in {"unverified", "verified", "incompatible"}:
                    errors.append(f"Invalid compatibility status for {path}: {status!r}")
                elif status in {"verified", "incompatible"} and not _valid_string(compatibility.get("evidence")):
                    errors.append(f"Compatibility status {status!r} requires evidence for {path}")
                if status == "verified" and not _valid_string(compatibility.get("verified_against")):
                    errors.append(f"Verified compatibility requires verified_against for {path}")
        deps = item.get("dependencies", [])
        if not isinstance(deps, list) or any(not _valid_string(x) for x in deps):
            errors.append(f"Dependencies must be a list of module paths for {path}")
            deps = []
        for dep in deps:
            hard_graph[path].append(dep)
            if dep not in by_path:
                errors.append(f"Unresolved dependency {dep} in {path}")
        for field in ("module_version", "min_runtime_version"):
            value = item.get(field)
            if value is not None and (not isinstance(value, str) or not SEMVER.fullmatch(value)):
                errors.append(f"Invalid {field} for {path}: {value!r}")
        for field in ("provides", "requires_capabilities"):
            values = item.get(field, [])
            if not isinstance(values, list) or any(not _valid_string(x) for x in values):
                errors.append(f"{field} must be a list of non-empty strings for {path}")
                continue
            if field == "provides":
                for capability in values: providers[capability].append(item.get("id", path))
        relationships = item.get("relationships", [])
        if not isinstance(relationships, list):
            errors.append(f"Relationships must be a list for {path}")
            continue
        for n, rel in enumerate(relationships):
            loc = f"{path} relationship[{n}]"
            if not isinstance(rel, dict):
                errors.append(f"Relationship must be an object: {loc}")
                continue
            missing = {"target", "type"} - rel.keys()
            if missing:
                errors.append(f"Relationship missing {sorted(missing)}: {loc}")
                continue
            target, kind = rel.get("target"), rel.get("type")
            if not _valid_string(target):
                errors.append(f"Invalid relationship target: {loc}")
            elif target not in by_id and target not in by_path:
                errors.append(f"Unresolved relationship target {target} in {loc}")
            if not _valid_string(kind) or kind not in RELATION_TYPES:
                errors.append(f"Unknown relationship type {kind!r}: {loc}")
            if kind == "conditional" and not _valid_string(rel.get("when")):
                errors.append(f"Conditional relationship requires non-empty when: {loc}")
            if kind == "contract":
                if not _valid_string(rel.get("contract")):
                    errors.append(f"Contract relationship requires non-empty contract identifier: {loc}")
                if not _valid_string(rel.get("version")):
                    errors.append(f"Contract relationship requires a version: {loc}")
            if "when" in rel and not _valid_string(rel["when"]):
                errors.append(f"Invalid relationship when: {loc}")
            if "contract" in rel and not _valid_string(rel["contract"]):
                errors.append(f"Invalid contract identifier: {loc}")
            if "version" in rel:
                version = rel["version"]
                if not isinstance(version, str) or not CONTRACT_VERSION.fullmatch(version):
                    errors.append(f"Invalid contract version {version!r}: {loc}")
                if "contract" not in rel:
                    errors.append(f"Contract version without contract identifier: {loc}")
    for item in modules:
        if not isinstance(item, dict): continue
        for capability in item.get("requires_capabilities", []) if isinstance(item.get("requires_capabilities", []), list) else []:
            if not _valid_string(capability): continue
            count = len(providers.get(capability, []))
            if count == 0: errors.append(f"Unresolved required capability {capability!r} for {item.get('path')}")
            elif count > 1: errors.append(f"Ambiguous capability provider {capability!r}: {providers[capability]}")
    # Iterative DFS with a concrete cycle path. Non-hard typed relationships are excluded.
    # Explicit frames avoid Python recursion limits on large valid registries.
    state, reported = {}, set()
    for root in hard_graph:
        if state.get(root, 0) != 0:
            continue
        path = [root]
        positions = {root: 0}
        state[root] = 1
        frames = [(root, iter(hard_graph.get(root, [])))]
        while frames:
            node, children = frames[-1]
            try:
                nxt = next(children)
            except StopIteration:
                frames.pop()
                positions.pop(node, None)
                path.pop()
                state[node] = 2
                continue
            if nxt not in hard_graph:
                continue
            nxt_state = state.get(nxt, 0)
            if nxt_state == 1:
                cycle = path[positions[nxt]:] + [nxt]
                rotations = [tuple(cycle[i:-1] + cycle[:i] + [cycle[i]]) for i in range(len(cycle) - 1)]
                key = min(rotations) if rotations else tuple(cycle)
                if key not in reported:
                    errors.append("Hard dependency cycle: " + " -> ".join(cycle))
                    reported.add(key)
            elif nxt_state == 0:
                state[nxt] = 1
                positions[nxt] = len(path)
                path.append(nxt)
                frames.append((nxt, iter(hard_graph.get(nxt, []))))
    return errors

def analyze_impact(registry: dict[str, Any], changed: set[str] | list[str],
                   repository_root: Path | None = None) -> dict[str, Any]:
    """Return reverse dependency closure and explicit evidence; textual hits are candidates only."""
    by_id, by_path = _module_maps(registry)
    aliases = {}
    for mid, item in by_id.items():
        aliases[mid] = item.get("path", mid)
        aliases[item.get("path", mid)] = item.get("path", mid)
    changed_paths = {aliases.get(x, x) for x in changed}
    reverse = defaultdict(list)
    edges = []
    for item in registry.get("modules", []):
        if not isinstance(item, dict): continue
        src = item.get("path", item.get("id", "unknown"))
        for dep in item.get("dependencies", []) if isinstance(item.get("dependencies", []), list) else []:
            reverse[dep].append((src, "hard"))
            edges.append({"source": src, "target": dep, "type": "hard"})
        for rel in item.get("relationships", []) if isinstance(item.get("relationships", []), list) else []:
            if not isinstance(rel, dict): continue
            target = rel.get("target")
            target_item = by_id.get(target) or by_path.get(target)
            target_path = target_item.get("path", target) if target_item else target
            kind = rel.get("type", "unknown")
            reverse[target_path].append((src, kind))
            edges.append({"source": src, "target": target_path, "type": kind,
                          "when": rel.get("when"), "contract": rel.get("contract"),
                          "version": rel.get("version")})
    impacted, queue, provenance = set(), deque(changed_paths), {}
    while queue:
        node = queue.popleft()
        for consumer, kind in reverse.get(node, []):
            if consumer in changed_paths or consumer in impacted: continue
            impacted.add(consumer)
            provenance[consumer] = {"because_of": node, "relationship": kind}
            queue.append(consumer)
    textual = []
    if repository_root and repository_root.exists():
        tokens = set()
        for item in registry.get("modules", []):
            if isinstance(item, dict):
                tokens.update(x for x in (item.get("id"), item.get("path")) if _valid_string(x))
                for rel in item.get("relationships", []) if isinstance(item.get("relationships", []), list) else []:
                    if isinstance(rel, dict) and _valid_string(rel.get("contract")):
                        tokens.add(rel["contract"])
        for file in repository_root.rglob("*"):
            if not file.is_file() or ".git" in file.parts or file.suffix not in {".md", ".json", ".py", ".yml", ".yaml"}: continue
            try: content = file.read_text(encoding="utf-8")
            except (OSError, UnicodeError): continue
            for token in tokens:
                if token in content and file.name not in changed_paths:
                    textual.append({"file": str(file.relative_to(repository_root)), "token": token,
                                    "classification": "candidate-reference-not-proven-dependency"})
    dispositions = []
    for path in sorted(impacted):
        dispositions.append({"component": path, "disposition": "VERIFY",
                             "evidence": provenance[path]})
    for path in sorted(changed_paths):
        dispositions.append({"component": path, "disposition": "UPDATE",
                             "evidence": {"reason": "explicitly changed"}})
    return {"changed": sorted(changed_paths), "impacted": sorted(impacted),
            "dispositions": dispositions, "edges": edges, "textual_candidates": textual}

def load_registry(path: Path) -> dict[str, Any]:
    def unique_keys(pairs):
        result = {}
        for key, value in pairs:
            if key in result:
                raise ValueError(f"Duplicate registry key: {key}")
            result[key] = value
        return result

    data = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_keys)
    if not isinstance(data, dict):
        raise ValueError("Registry root must be an object")
    return data


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Validate registry dependencies or calculate change impact.")
    parser.add_argument("--registry", type=Path, default=Path(__file__).resolve().parents[1] / "MODULE_REGISTRY.json")
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--changed", nargs="*", default=[])
    args = parser.parse_args()
    registry_data = load_registry(args.registry)
    problems = validate_registry(registry_data)
    if problems:
        print(json.dumps({"valid": False, "errors": problems}, indent=2))
        raise SystemExit(1)
    if args.changed:
        print(json.dumps(analyze_impact(registry_data, set(args.changed), args.root), indent=2))
    else:
        print(json.dumps({"valid": True, "modules": len(registry_data.get("modules", []))}, indent=2))
