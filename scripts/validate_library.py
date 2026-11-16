#!/usr/bin/env python3
"""Dependency-free structural checks for the ChatGPT Skills repository."""
from __future__ import annotations
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MAX_CUSTOM_INSTRUCTIONS = 1500
CRITICAL_MARKDOWN = (
    "00_LINKS.md", "1000_SYSTEM_CONFIG.md", "1001_PROJECT_ROUTER.md",
    "GITHUB_RUNTIME.md", "5000_EVALUATION_TESTS.md", "9000_CHANGELOG.md",
)
EXECUTION_CONTRACTS = {
    "1000_SYSTEM_CONFIG.md": ("## INTENT GATE", "## EXECUTION LEDGER", "## COMPLETION GATE"),
    "00_LINKS.md": ("## Intent-first semantic routing", "## Conditional YouTube pairing"),
    "2003_SKILL_YOUTUBE_INTELLIGENCE.md": ("## Evidence ledger", "Capture Card", "causal hypotheses"),
    "5000_EVALUATION_TESTS.md": ("## Execution gates", "## YouTube regression", "YT-03", "YT-06"),
}

def indexed_modules(root: Path = ROOT) -> set[str]:
    index = (root / "00_LINKS.md").read_text(encoding="utf-8")
    return set(re.findall(r"\b(?:2|3)\d{3}_[A-Z0-9_]+\.md\b", index))

def validate(root: Path = ROOT, require_extensions: bool = True) -> list[str]:
    errors: list[str] = []
    required = [
        "00_LINKS.md", "CHATGPT_CUSTOM_INSTRUCTIONS.md", "GITHUB_RUNTIME.md",
        "1000_SYSTEM_CONFIG.md", "1001_PROJECT_ROUTER.md", "CORE_IMPORT_PROTOCOL.md",
        "REPOSITORY_CONTRACT.md", "SKILL_SCHEMA.md", "IMPORT_VALIDATION.md",
        "IMPORT_TESTS.md", "MODULE_REGISTRY.json", "4000_WORKFLOWS.md",
        "5000_EVALUATION_TESTS.md", "6000_GLOSSARY_COMPATIBILITY.md",
    ]
    if require_extensions:
        required.extend(["2003_SKILL_YOUTUBE_INTELLIGENCE.md", "2008_SKILL_RESPONSE_DESIGN.md", "2009_SKILL_CHATGPT_PERSONALIZATION.md"])
    for name in required:
        if not (root / name).is_file():
            errors.append(f"Missing required file: {name}")
    ci_path = root / "CHATGPT_CUSTOM_INSTRUCTIONS.md"
    if ci_path.exists():
        count = len(ci_path.read_text(encoding="utf-8"))
        if count > MAX_CUSTOM_INSTRUCTIONS:
            errors.append(f"Custom Instructions exceed {MAX_CUSTOM_INSTRUCTIONS} characters: {count}")
    if (root / "CHATGPT_PROJECT_INSTRUCTIONS.md").exists():
        errors.append("Deprecated CHATGPT_PROJECT_INSTRUCTIONS.md must not exist")
    for name in CRITICAL_MARKDOWN:
        path = root / name
        if path.is_file() and r"\n" in path.read_text(encoding="utf-8"):
            errors.append(f"Literal escaped newline found in {name}")
    for name, markers in EXECUTION_CONTRACTS.items():
        if not require_extensions and name == "00_LINKS.md":
            continue
        path = root / name
        if path.is_file():
            content = path.read_text(encoding="utf-8")
            for marker in markers:
                if marker not in content:
                    errors.append(f"Missing execution contract marker in {name}: {marker}")
    actual = {p.name for p in root.iterdir() if p.is_file() and re.match(r"^[23]\d{3}_.+\.md$", p.name)}
    listed = indexed_modules(root)
    for name in sorted(actual - listed):
        errors.append(f"Module missing from 00_LINKS.md: {name}")
    for name in sorted(listed - actual):
        errors.append(f"Indexed module does not exist: {name}")
    ids: dict[str, str] = {}
    for path in root.glob("[23][0-9][0-9][0-9]_*.md"):
        match = re.match(r"^(\d{4})_", path.name)
        if match:
            key = match.group(1)
            if key in ids:
                errors.append(f"Duplicate module ID {key}: {ids[key]}, {path.name}")
            ids[key] = path.name
    registry_path = root / "MODULE_REGISTRY.json"
    if registry_path.exists():
        try:
            registry = json.loads(registry_path.read_text(encoding="utf-8"))
            entries = registry.get("modules", [])
            reg_paths = {entry["path"] for entry in entries}
            if reg_paths != actual:
                errors.append(f"Registry/module mismatch: missing={sorted(actual-reg_paths)}, stale={sorted(reg_paths-actual)}")
            reg_ids = [entry["id"] for entry in entries]
            if len(reg_ids) != len(set(reg_ids)):
                errors.append("Duplicate IDs in MODULE_REGISTRY.json")
            for entry in entries:
                if not (root / entry["path"]).is_file():
                    errors.append(f"Registry path missing: {entry['path']}")
                for dep in entry.get("dependencies", []):
                    if dep not in reg_paths:
                        errors.append(f"Unresolved dependency {dep} in {entry['path']}")
        except (ValueError, KeyError, TypeError) as exc:
            errors.append(f"Invalid MODULE_REGISTRY.json: {exc}")
    for path in root.glob("*.md"):
        content = path.read_text(encoding="utf-8")
        for target in re.findall(r"\[[^\]]*\]\(([^)]+)\)", content):
            target = target.split("#", 1)[0].split("?", 1)[0]
            if not target or target.startswith(("https://", "http://", "mailto:")):
                continue
            if not (root / target).exists():
                errors.append(f"Broken local Markdown link in {path.name}: {target}")
    return errors

if __name__ == "__main__":
    problems = validate()
    if problems:
        for problem in problems:
            print(f"ERROR: {problem}")
        sys.exit(1)
    print("Library validation passed.")
    print(f"Indexed modules: {len(indexed_modules())}")
    print(f"Custom Instructions: {len((ROOT / 'CHATGPT_CUSTOM_INSTRUCTIONS.md').read_text(encoding='utf-8'))}/{MAX_CUSTOM_INSTRUCTIONS} characters")
