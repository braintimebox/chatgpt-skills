#!/usr/bin/env python3
"""Dependency-free structural and release-integrity checks for the ChatGPT Skills repository."""
from __future__ import annotations
import re
import sys
from pathlib import Path
from dependency_graph import load_registry, validate_registry

ROOT = Path(__file__).resolve().parents[1]
MAX_CUSTOM_INSTRUCTIONS = 1500  # Conservative cross-plan baseline: Free/Go allow 1,500; higher tiers currently allow 5,000.
CRITICAL_MARKDOWN = ("README.md", "00_LINKS.md", "1000_SYSTEM_CONFIG.md", "GITHUB_RUNTIME.md", "5000_EVALUATION_TESTS.md", "9000_CHANGELOG.md")
REQUIRED_METADATA = {"id", "path", "name", "type", "purpose", "dependencies", "status", "module_version", "compatibility"}
VALID_STATUSES = {"active", "deprecated", "experimental"}

CORE_REQUIRED_FILES = ["README.md","COMMON.md","00_LINKS.md","CHATGPT_CUSTOM_INSTRUCTIONS.md","GITHUB_RUNTIME.md","1000_SYSTEM_CONFIG.md","CORE_IMPORT_PROTOCOL.md","REPOSITORY_CONTRACT.md","SKILL_SCHEMA.md","IMPORT_VALIDATION.md","IMPORT_TESTS.md","1002_DEPENDENCY_CHANGE_PROTOCOL.md","RELEASE_MANAGEMENT.md","scripts/skill_import_manager.py","MODULE_REGISTRY.json","4000_WORKFLOWS.md","5000_EVALUATION_TESTS.md","6000_GLOSSARY_COMPATIBILITY.md"]

def validate_core_files(root: Path) -> list[str]:
    """Fail closed when any required Core file is missing."""
    return [f"Missing required Core file: {name}" for name in CORE_REQUIRED_FILES if not (root / name).is_file()]


def _is_safe_relative_target(target: str) -> bool:
    from pathlib import PurePosixPath
    path = PurePosixPath(target)
    return not path.is_absolute() and ".." not in path.parts


def validate_core_references(root: Path) -> list[str]:
    """Check local Markdown links and explicit repository-rooted paths in Core docs."""
    errors: list[str] = []
    file_pattern = re.compile(r"`([^'`\s]+\.(?:md|json|txt|yml|yaml|py))`")
    link_pattern = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
    for source_name in CORE_REQUIRED_FILES:
        source = root / source_name
        if not source.is_file() or source.suffix.lower() not in {".md", ".txt"}:
            continue
        body = source.read_text(encoding="utf-8")
        targets = set()
        for raw in link_pattern.findall(body):
            target = raw.strip().split("#", 1)[0].split("?", 1)[0]
            if target and not target.startswith(("https://", "http://", "mailto:")):
                targets.add(target)
        for target in file_pattern.findall(body):
            if target.startswith(("scripts/", "docs/", ".github/", "../", "./")):
                targets.add(target)
        for target in sorted(targets):
            if not _is_safe_relative_target(target):
                errors.append(f"Unsafe Core reference in {source_name}: {target}")
            elif not (root / target).exists() and not (source.parent / target).exists():
                errors.append(f"Broken Core reference in {source_name}: {target}")
    return errors


def indexed_modules(root: Path = ROOT) -> set[str]:
    path = root / "00_LINKS.md"
    if not path.is_file():
        return set()
    return set(re.findall(r"\b(?:2|3)\d{3}_[A-Z0-9_]+\.md\b", path.read_text(encoding="utf-8")))

def validate_release_integrity(root: Path, registry: dict) -> list[str]:
    """Fail closed on missing Core files/references and current-version drift."""
    errors: list[str] = validate_core_files(root)
    errors.extend(validate_core_references(root))
    for key, expected_value in (("schema_version", 3), ("repository", "braintimebox/chatgpt-skills"), ("branch", "main")):
        if registry.get(key) != expected_value:
            errors.append(f"Invalid release {key}: expected {expected_value!r}")
    policy = registry.get("compatibility_policy")
    if not isinstance(policy, str) or not policy.strip():
        errors.append("Missing or invalid compatibility_policy")
    version = registry.get("runtime_version")
    if not isinstance(version, str) or not re.fullmatch(r"\d+\.\d+\.\d+", version):
        return errors + [f"Invalid or missing runtime_version for release validation: {version!r}"]
    short = ".".join(version.split(".")[:2])
    expected = {
        "CHATGPT_CUSTOM_INSTRUCTIONS.md": f"GLOBAL RUNTIME V{short}",
        "README.md": f"ChatGPT Skills Library v{short}",
        "00_LINKS.md": f"CHATGPT SKILLS LIBRARY v{short}",
        "1000_SYSTEM_CONFIG.md": f"SYSTEM CONFIG v{version}",
        "REPOSITORY_CONTRACT.md": f"# V{short} Repository Contract",
        "SKILL_SCHEMA.md": f"# V{short} Module Schema",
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
    approval_phrase = "Obtain explicit user approval before consequential side effects."
    core_policy = root / "1000_SYSTEM_CONFIG.md"
    if not core_policy.is_file():
        errors.append("Missing normative approval policy: 1000_SYSTEM_CONFIG.md")
    elif approval_phrase not in core_policy.read_text(encoding="utf-8"):
        errors.append(f"Approval policy drift in 1000_SYSTEM_CONFIG.md: expected {approval_phrase!r}")
    return errors

def render_routes(registry):
    routes = registry["routes"]
    intents, conditions = routes["intents"], routes["conditions"]
    modules = registry["modules"]
    ids = {m["id"] for m in modules}
    if not isinstance(intents, dict) or set(intents) != ids or len(ids) != len(modules):
        raise ValueError("Each module needs exactly one intent")
    if not isinstance(conditions, list) or not conditions:
        raise ValueError("Missing routing conditions")
    for value in [*intents.values(), *conditions]:
        if not isinstance(value, str) or not value.strip() or len(value.splitlines()) != 1 or "|" in value:
            raise ValueError("Invalid route text")
    lines = ["<!-- Generated from MODULE_REGISTRY.json -->"]
    for typ, title, label in (("skill", "20 Skills", "the user wants..."), ("profile", "30 Profiles", "...")):
        lines.extend(["## " + title, "", "| Module | Route when" + (" " if typ == "skill" else "") + label + " |", "|---|---|"])
        for m in sorted(modules, key=lambda x: x["id"]):
            if m["type"] == typ:
                lines.append(f'| [{m["id"]} · {m["name"]}][module-{m["id"]}] | {intents[m["id"]]} |')
        lines.append("")
    lines.extend(f'[module-{m["id"]}]: {m["path"]}' for m in sorted(modules, key=lambda x: x["id"]))
    lines.append("")
    lines.extend(["## Conditional routing relationships", ""])
    return "\n".join(lines + ["- " + c for c in conditions]) + "\n\n"


def sync_routes(root, registry, write=False):
    path = root / "00_LINKS.md"
    text = path.read_text(encoding="utf-8")
    marker = "<!-- Generated from MODULE_REGISTRY.json -->"
    end = "## Routing boundary"
    if text.count(marker) != 1 or text.count(end) != 1 or text.index(marker) >= text.index(end):
        raise ValueError("Invalid route map boundaries")
    expected = text[:text.index(marker)] + render_routes(registry) + text[text.index(end):]
    if write:
        path.write_text(expected, encoding="utf-8")
    elif expected != text:
        raise ValueError("Route map differs from Registry")


def installed_size(template: str) -> int:
    return len(template.replace("{SHA}", "0" * 40))


def validate(root: Path = ROOT, require_extensions: bool = True) -> list[str]:
    errors: list[str] = []
    required = list(CORE_REQUIRED_FILES)
    if require_extensions:
        required.extend(["2008_SKILL_RESPONSE_DESIGN.md", "2009_SKILL_CHATGPT_PERSONALIZATION.md"])
    for name in required:
        if not (root / name).is_file():
            errors.append(f"Missing required file: {name}")
    ci = root / "CHATGPT_CUSTOM_INSTRUCTIONS.md"
    if ci.is_file():
        template = ci.read_text(encoding="utf-8")
        if template.count("{SHA}") != 1:
            errors.append("Custom Instructions require exactly one {SHA} placeholder")
        size = installed_size(template)
        if size > MAX_CUSTOM_INSTRUCTIONS:
            errors.append(f"Custom Instructions exceed {MAX_CUSTOM_INSTRUCTIONS} characters: {size}")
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
            registry = load_registry(registry_path)
            errors.extend(validate_registry(registry))
            if require_extensions and not errors:
                try:
                    sync_routes(root, registry)
                except (KeyError, TypeError, ValueError) as exc:
                    errors.append(f"Invalid routes: {exc}")
            if require_extensions:
                errors.extend(validate_release_integrity(root, registry))
            entries = registry.get("modules", [])
            if not isinstance(entries, list):
                raise TypeError("'modules' must be a list")
            reg_paths, reg_ids = set(), set()
            for i, entry in enumerate(entries):
                if not isinstance(entry, dict):
                    errors.append(f"Registry entry {i} must be an object")
                    continue
                missing = REQUIRED_METADATA - entry.keys()
                if missing:
                    errors.append(f"Registry entry {i} missing metadata: {sorted(missing)}")
                    continue
                for field in ("name", "purpose", "module_version", "version_basis"):
                    if field == "version_basis" and field not in entry:
                        continue
                    if not isinstance(entry[field], str) or not entry[field].strip():
                        errors.append(f"Invalid {field} at registry entry {i}")
                path, mid, typ = entry["path"], entry["id"], entry["type"]
                if not isinstance(path, str) or not path.strip():
                    continue  # Reported by validate_registry.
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
                if not (root / path).is_file(): errors.append(f"Registry path missing: {path}")
            if reg_paths != actual:
                errors.append(f"Registry/module mismatch: missing={sorted(actual-reg_paths)}, stale={sorted(reg_paths-actual)}")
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
    if sys.argv[1:] == ["--render-routes"]:
        sync_routes(ROOT, load_registry(ROOT / "MODULE_REGISTRY.json"), write=True)
    problems = validate()
    if problems:
        for problem in problems: print(f"ERROR: {problem}")
        sys.exit(1)
    print("Library and release-integrity validation passed.")
    print(f"Indexed modules: {len(indexed_modules())}")
    template = (ROOT / "CHATGPT_CUSTOM_INSTRUCTIONS.md").read_text(encoding="utf-8")
    print(f"Installed Custom Instructions: {installed_size(template)}/{MAX_CUSTOM_INSTRUCTIONS} characters")
