#!/usr/bin/env python3
"""Dependency-free structural checks for the ChatGPT Skills repository."""
from __future__ import annotations
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MAX_CUSTOM_INSTRUCTIONS = 1500

def indexed_modules(root: Path = ROOT) -> set[str]:
    index = (root / "00_LINKS.md").read_text(encoding="utf-8")
    return set(re.findall(r"\`((?:2|3)\d{3}_[A-Z0-9_]+\.md)\`", index))

def validate(root: Path = ROOT) -> list[str]:
    errors: list[str] = []
    required = [
        "00_LINKS.md", "CHATGPT_CUSTOM_INSTRUCTIONS.md", "GITHUB_RUNTIME.md",
        "1000_SYSTEM_CONFIG.md", "1001_PROJECT_ROUTER.md",
        "2008_SKILL_RESPONSE_DESIGN.md", "2009_SKILL_CHATGPT_PERSONALIZATION.md",
        "4000_WORKFLOWS.md", "5000_EVALUATION_TESTS.md",
        "6000_GLOSSARY_COMPATIBILITY.md",
    ]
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
