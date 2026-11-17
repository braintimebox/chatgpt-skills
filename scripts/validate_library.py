#!/usr/bin/env python3
"""Dependency-free structural and release-integrity checks for the ChatGPT Skills repository."""
from __future__ import annotations
import json
import re
import sys
from pathlib import Path
from dependency_graph import validate_registry

ROOT = Path(__file__).resolve().parents[1]
MAX_CUSTOM_INSTRUCTIONS = 1500
CRITICAL_MARKDOWN = ("README.md", "00_LINKS.md", "1000_SYSTEM_CONFIG.md", "1001_PROJECT_ROUTER.md", "GITHUB_RUNTIME.md", "5000_EVALUATION_TESTS.md", "9000_CHANGELOG.md")
REQUIRED_METADATA = {"id", "path", "name", "type", "purpose", "route_when", "dependencies", "status"}
VALID_STATUSES = {"active", "deprecated", "experimental"}

def indexed_modules(root: Path = ROOT) -> set[str]:
    path = root / "00_LINKS.md"
    if not path.is_file():
        return set()
    return set(re.findall(r"\b(?:2|3)\d{3}_[A-Z0-9_]+\.md\b", path.read_text(encoding="utf-8")))

def validate_release_integrity(root: Path, registry: dict) -> list[str]:
    """Fail closed on missing Core release protocols or current-version drift."""
    errors: list[str] = []
    for name in ("1002_DEPENDENCY_CHANGE_PROTOCOL.md", "RELEASE_MANAGEMENT.md"):
        if not (root / name).is_file():
            errors.append(f"Missing required Core release protocol: {name}")
    version = registry.get("runtime_version")
    if not isinstance(version, str) or not re.fullmatch(r"\d+\.\d+\.\d+", version):
        return errors + [f"Invalid or missing runtime_version for release validation: {version!r}"]
    short = ".".join(version.split(".")[:2])
    expected = {
        "README.md": f"ChatGPT Skills Library v{short}",
        "00_LINKS.md": f"CHATGPT SKILLS LIBRARY v{short}",
        "1000_SYSTEM_CONFIG.md": f"SYSTEM CONFIG v{version}",
        "REPOSITORY_CONTRACT.md": f"# V{short} Repository Contract",
        "SKILL_SCHEMA.md": f"# V{short} Module Schema",
        "1001_PROJECT_ROUTER.md": f"ROUTING REFERENCE v{short}",
        "GITHUB_RUNTIME.md": f"GITHUB SKILLS RUNTIME v{short}",
        "4000_WORKFLOWS.md": f"WORKFLOWS — v{short}",
        "5000_EVALUATION_TESTS.md": f"EVALUATION & REGRESSION TESTS — v{short}",
        "9000_CHANGELOG.md": f"CHANGELOG — v{short}",
        "1002_DEPENDENCY_CHANGE_PROTOCOL.md": f"# V{short} Dependency",
        "RELEASE_MANAGEMENT.md": f"# V{short} Release Management",
    }
    for name, marker in expected.items():
        path = root / name
        if path.is_file():
            first = path.read_text(encoding="utf-8").splitlines()[:3]
            if not any(marker in line for line in first):
                errors.append(f"Current release marker mismatch in {name}: expected {marker!r}")
    changelog = root / "9000_CHANGELOG.md"
    if changelog.is_file():
        first_lines = changelog.read_text(encoding="utf-8").splitlines()[:8]
        if not any(line.startswith(f"## v{version}") for line in first_lines):
            errors.append(f"Top changelog entry must document runtime_version {version}")
    links = root / "00_LINKS.md"
    if links.is_file():
        body = links.read_text(encoding="utf-8")
        for name in ("1002_DEPENDENCY_CHANGE_PROTOCOL.md", "RELEASE_MANAGEMENT.md"):
            if name not in body:
                errors.append(f"00_LINKS.md does not reference required Core protocol: {name}")
    return errors

def validate(root: Path = ROOT, require_extensions: bool = True) -> list[str]:
    errors: list[str] = []
    required = ["README.md", "00_LINKS.md", "CHATGPT_CUSTOM_INSTRUCTIONS.md", "GITHUB_RUNTIME.md", "1000_SYSTEM_CONFIG.md", "1001_PROJECT_ROUTER.md", "CORE_IMPORT_PROTOCOL.md", "REPOSITORY_CONTRACT.md", "SKILL_SCHEMA.md", "IMPORT_VALIDATION.md", "IMPORT_TESTS.md", "1002_DEPENDENCY_CHANGE_PROTOCOL.md", "RELEASE_MANAGEMENT.md", "scripts/skill_import_manager.py", "MODULE_REGISTRY.json", "4000_WORKFLOWS.md", "5000_EVALUATION_TESTS.md", "6000_GLOSSARY_COMPATIBILITY.md"]
    if require_extensions:
        required.extend(["2008_SKILL_RESPONSE_DESIGN.md", "2009_SKILL_CHATGPT_PERSONALIZATION.md"])
    for name in required:
        if not (root / name).is_file():
            errors.append(f"Missing required file: {name}")
    ci = root / "CHATGPT_CUSTOM_INSTRUCTIONS.md"
    if ci.exists() and len(ci.read_text(encoding="utf-8")) > MAX_CUSTOM_INSTRUCTIONS:
        errors.append(f"Custom Instructions exceed {MAX_CUSTOM_INSTRUCTIONS} characters: {len(ci.read_text(encoding='utf-8'))}")
    if (root / "CHATGPT_PROJECT_INSTRUCTIONS.md").exists():
        errors.append("Deprecated CHATGPT_PROJECT_INSTRUCTIONS.md must not exist")
    for name in CRITICAL_MARKDOWN:
        path = root / name
        if path.is_file() and r"\n" in path.read_text(encoding="utf-8"):
            errors.append(f"Literal escaped newline found in {name}")

    actual = {p.name for p in root.iterdir() if p.is_file() and re.match(r"^[23]\d{3}_.+\.md$", p.name)}
    listed = indexed_modules(root)
    errors.extend(f"Module missing from 00_LINKS.md: {name}" for name in sorted(actual - listed))
    errors.extend(f"Indexed module does not exist: {name}" for name in sorted(listed - actual))

    registry_path = root / "MODULE_REGISTRY.json"
    if registry_path.exists():
        try:
            registry = json.loads(registry_path.read_text(encoding="utf-8"))
            errors.extend(validate_registry(registry))
            if require_extensions:
                errors.extend(validate_release_integrity(root, registry))
            entries = registry.get("modules", [])
            if not isinstance(entries, list):
                raise TypeError("'modules' must be a list")
            reg_paths, reg_ids, graph = set(), set(), {}
            for i, entry in enumerate(entries):
                if not isinstance(entry, dict):
                    errors.append(f"Registry entry {i} must be an object")
                    continue
                missing = REQUIRED_METADATA - entry.keys()
                if missing:
                    errors.append(f"Registry entry {i} missing metadata: {sorted(missing)}")
                    continue
                path, mid, typ = entry["path"], entry["id"], entry["type"]
                if path in reg_paths: errors.append(f"Duplicate registry path: {path}")
                reg_paths.add(path)
                if mid in reg_ids: errors.append(f"Duplicate registry ID: {mid}")
                reg_ids.add(mid)
                if not isinstance(mid, str) or not re.fullmatch(r"\d{4}", mid):
                    errors.append(f"Invalid module ID for {path}: {mid!r}")
                else:
                    prefix = "2" if typ == "skill" else "3" if typ == "profile" else None
                    if prefix is None: errors.append(f"Invalid module type for {path}: {typ!r}")
                    elif not mid.startswith(prefix): errors.append(f"Module ID/type prefix mismatch: {mid}/{typ}")
                    if not path.startswith(mid + "_"): errors.append(f"Module ID/path mismatch: {mid} vs {path}")
                if entry["status"] not in VALID_STATUSES: errors.append(f"Invalid module status for {path}: {entry['status']!r}")
                deps = entry["dependencies"]
                if not isinstance(deps, list):
                    errors.append(f"Dependencies must be a list for {path}")
                    deps = []
                graph[path] = deps
                if not (root / path).is_file(): errors.append(f"Registry path missing: {path}")
            if reg_paths != actual:
                errors.append(f"Registry/module mismatch: missing={sorted(actual-reg_paths)}, stale={sorted(reg_paths-actual)}")
            for path, deps in graph.items():
                for dep in deps:
                    if dep not in reg_paths: errors.append(f"Unresolved dependency {dep} in {path}")
            visiting, visited = set(), set()
            def visit(node):
                if node in visiting:
                    errors.append(f"Dependency cycle detected at {node}")
                    return
                if node in visited: return
                visiting.add(node)
                for dep in graph.get(node, []):
                    if dep in graph: visit(dep)
                visiting.remove(node)
                visited.add(node)
            for node in graph: visit(node)
        except (ValueError, KeyError, TypeError) as exc:
            errors.append(f"Invalid MODULE_REGISTRY.json: {exc}")

    for path in root.rglob("*.md"):
        if any(part.startswith(".") for part in path.relative_to(root).parts): continue
        for target in re.findall(r"\[[^\]]*\]\(([^)]+)\)", path.read_text(encoding="utf-8")):
            target = target.split("#", 1)[0].split("?", 1)[0]
            if target and not target.startswith(("https://", "http://", "mailto:")) and not (path.parent / target).exists() and not (root / target).exists():
                errors.append(f"Broken local Markdown link in {path.relative_to(root)}: {target}")
    return errors

if __name__ == "__main__":
    problems = validate()
    if problems:
        for problem in problems: print(f"ERROR: {problem}")
        sys.exit(1)
    print("Library and release-integrity validation passed.")
    print(f"Indexed modules: {len(indexed_modules())}")
    print(f"Custom Instructions: {len((ROOT / 'CHATGPT_CUSTOM_INSTRUCTIONS.md').read_text(encoding='utf-8'))}/{MAX_CUSTOM_INSTRUCTIONS} characters")
