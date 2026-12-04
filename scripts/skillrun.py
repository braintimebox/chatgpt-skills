#!/usr/bin/env python3
"""Build a Skill-bound prompt and validate its response without network services."""
from __future__ import annotations

import argparse
import ctypes
import json
import os
import re
import secrets
import sys
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]


class SkillRunError(Exception):
    """Expected user-facing skillrun failure."""


def _read_utf8(root: Path, relative_path: str) -> str:
    root = root.resolve()
    candidate = (root / relative_path).resolve()
    try:
        candidate.relative_to(root)
    except ValueError as exc:
        raise SkillRunError(f"Path escapes repository root: {relative_path}") from exc
    if not candidate.is_file():
        raise SkillRunError(f"Required file is missing: {relative_path}")
    try:
        return candidate.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as exc:
        raise SkillRunError(f"Cannot read {relative_path} as UTF-8: {exc}") from exc


def _load_route(root: Path, route_id: str) -> tuple[dict[str, Any], str]:
    try:
        registry = json.loads(_read_utf8(root, "MODULE_REGISTRY.json"))
    except json.JSONDecodeError as exc:
        raise SkillRunError(f"MODULE_REGISTRY.json is invalid JSON: {exc}") from exc

    if not isinstance(registry, dict):
        raise SkillRunError("MODULE_REGISTRY.json root must be an object")
    if registry.get("schema_version") != 3:
        raise SkillRunError("MODULE_REGISTRY.json schema_version 3 is required")
    if "skillrun" in registry:
        raise SkillRunError("Skillrun configuration belongs in the owning Skill, not MODULE_REGISTRY.json")

    modules = registry.get("modules")
    if not isinstance(modules, list):
        raise SkillRunError("MODULE_REGISTRY.json has no valid modules list")
    module_matches = [
        item for item in modules
        if isinstance(item, dict) and str(item.get("id")) == str(route_id)
    ]
    if len(module_matches) != 1:
        raise SkillRunError(f"Unknown or ambiguous Skill route: {route_id}")
    module = module_matches[0]
    if module.get("type") != "skill":
        raise SkillRunError(f"Module {route_id} is not a Skill")

    skill_path = module.get("path")
    if not isinstance(skill_path, str) or not skill_path.strip():
        raise SkillRunError(f"Skill {route_id} has no registered file path")
    return module, skill_path


def _validate_response_contract(contract: Any) -> list[str]:
    """Validate the complete Skillrun response schema before parsing responses."""
    errors: list[str] = []
    if not isinstance(contract, dict):
        return ["Response contract must be a JSON object"]

    envelope = contract.get("envelope")
    if not isinstance(envelope, dict):
        errors.append("Response contract envelope must be an object")
    else:
        for marker in ("begin", "end"):
            value = envelope.get(marker)
            if not isinstance(value, str) or not value.strip():
                errors.append(f"Response contract envelope {marker} must be a non-empty string")

    continuation_prefix = contract.get("continuation_prefix", "")
    if not isinstance(continuation_prefix, str):
        errors.append("Response contract continuation_prefix must be a string")

    sections = contract.get("sections")
    if not isinstance(sections, list) or not sections:
        errors.append("Response contract sections must be a non-empty list")
        return errors

    headings: list[str] = []
    for index, section in enumerate(sections):
        label = f"Response contract section {index + 1}"
        if not isinstance(section, dict):
            errors.append(f"{label} must be an object")
            continue

        heading = section.get("heading")
        if not isinstance(heading, str) or not heading.strip():
            errors.append(f"{label} heading must be a non-empty string")
        else:
            headings.append(heading)
        kind = section.get("kind")
        if kind not in ("findings", "records"):
            errors.append(f"{label} has unsupported kind {kind!r}")

        fields = section.get("fields")
        if not isinstance(fields, list) or not fields:
            errors.append(f"{label} fields must be a non-empty list")
            fields = []
        elif any(not isinstance(field, str) or not field.strip() for field in fields):
            errors.append(f"{label} fields must contain only non-empty strings")
            fields = []
        elif len(fields) != len(set(fields)):
            errors.append(f"{label} fields contains duplicates")

        record_start = section.get("record_start")
        if not isinstance(record_start, str) or not record_start.strip():
            errors.append(f"{label} record_start must be a non-empty string")
        elif fields and record_start not in fields:
            errors.append(f"{label} record_start must be included in fields")

        if "none_requires_reason" in section and not isinstance(section["none_requires_reason"], bool):
            errors.append(f"{label} none_requires_reason must be a boolean")

        if kind == "findings":
            none_prefix = section.get("none_prefix")
            if not isinstance(none_prefix, str) or not none_prefix:
                errors.append(f"{label} none_prefix must be a non-empty string")
            severity_field = section.get("severity_field")
            severity_values = section.get("severity_values")
            if severity_field is not None:
                if not isinstance(severity_field, str) or not severity_field.strip():
                    errors.append(f"{label} severity_field must be a non-empty string")
                elif fields and severity_field not in fields:
                    errors.append(f"{label} severity_field must be included in fields")
                if not isinstance(severity_values, list) or not severity_values:
                    errors.append(f"{label} severity_values must be a non-empty list when severity_field is set")
                elif any(not isinstance(value, str) or not value.strip() for value in severity_values):
                    errors.append(f"{label} severity_values must contain only non-empty strings")
                elif len(severity_values) != len(set(severity_values)):
                    errors.append(f"{label} severity_values contains duplicates")
            elif severity_values is not None:
                errors.append(f"{label} severity_values requires severity_field")
        elif kind == "records":
            if "none_prefix" in section and (
                not isinstance(section["none_prefix"], str) or not section["none_prefix"]
            ):
                errors.append(f"{label} none_prefix must be a non-empty string when provided")
            if "none_value" in section and (
                not isinstance(section["none_value"], str) or not section["none_value"]
            ):
                errors.append(f"{label} none_value must be a non-empty string when provided")

    if len(headings) != len(set(headings)):
        errors.append("Response contract section headings must be unique")
    return errors


def load_skillrun_contract(skill_text: str) -> dict[str, Any]:
    """Read the local helper contract embedded in the owning Skill."""
    pattern = re.compile(
        r"<!--\s*skillrun-contract:start\s*-->\s*\x60{3}json\s*(.*?)\s*\x60{3}\s*<!--\s*skillrun-contract:end\s*-->",
        re.DOTALL,
    )
    matches = pattern.findall(skill_text)
    if len(matches) != 1:
        raise SkillRunError("Skill must contain exactly one machine-readable Skillrun contract block")
    try:
        config = json.loads(matches[0])
    except json.JSONDecodeError as exc:
        raise SkillRunError(f"Skillrun contract is invalid JSON: {exc}") from exc
    if not isinstance(config, dict) or config.get("schema_version") != 1:
        raise SkillRunError("Skillrun contract schema_version 1 is required")
    required_files = config.get("required_files")
    if not isinstance(required_files, list) or any(
        not isinstance(path, str) or not path.strip() for path in required_files
    ):
        raise SkillRunError("Skillrun contract required_files must be a list of non-empty paths")
    if len(required_files) != len(set(required_files)):
        raise SkillRunError("Skillrun contract required_files contains duplicates")
    response_contract = config.get("response")
    response_errors = _validate_response_contract(response_contract)
    if response_errors:
        raise SkillRunError("Skillrun response contract is invalid: " + "; ".join(response_errors))
    return config


def _load_skill_contract(root: Path, route_id: str):
    module, skill_path = _load_route(root, route_id)
    skill_text = _read_utf8(root, skill_path)
    config = load_skillrun_contract(skill_text)
    return module, skill_path, skill_text, config


def build_prompt(root: Path, route_id: str, task: str, token: str) -> str:
    """Load the selected Skill and required references before constructing a prompt."""
    if not isinstance(task, str) or not task.strip():
        raise SkillRunError("Task is empty; no prompt was created")
    if not isinstance(token, str) or not token.strip() or re.search(r"\s", token):
        raise SkillRunError("A non-empty, whitespace-free one-time token is required")

    module, skill_path, skill_text, config = _load_skill_contract(root, route_id)
    required_files = config["required_files"]
    references: list[str] = []
    for path in required_files:
        references.append(
            f"===== REQUIRED REFERENCE: {path} =====\n{_read_utf8(root, path)}"
        )

    response_contract = config["response"]
    envelope = response_contract["envelope"]
    ref_block = "\n\n".join(references) if references else "No additional reference files."
    contract_json = json.dumps(response_contract, ensure_ascii=False, indent=2)
    return (
        "Execute the user's task using the complete Skill method supplied below. "
        "Do not replace it with a generic answer.\n\n"
        f"ROUTE: {route_id} — {module.get('name', skill_path)}\n\n"
        "## User task\n"
        f"{task.strip()}\n\n"
        f"===== COMPLETE SKILL: {skill_path} =====\n"
        f"{skill_text}\n\n"
        "## Required reference files\n"
        f"{ref_block}\n\n"
        "## Mandatory response contract\n"
        "Return only the requested response between the exact envelope lines below. "
        f"The first line must be {envelope['begin']} followed by this token; the final line must be "
        f"{envelope['end']} followed by the same token. Follow every section, field and enum in the "
        "machine-readable contract. Do not omit a section; use the permitted NONE "
        "form only where the contract allows it.\n\n"
        f"{envelope['begin']} {token}\n"
        f"{envelope['end']} {token}\n\n"
        "Contract configuration:\n"
        f"{contract_json}\n"
    )

def copy_to_clipboard(text: str) -> None:
    """Copy Unicode text using the native Windows clipboard API (no dependencies)."""
    if os.name != "nt":
        raise SkillRunError("Clipboard build is supported on Windows only")

    user32 = ctypes.WinDLL("user32", use_last_error=True)
    kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)

    kernel32.GlobalAlloc.argtypes = [ctypes.c_uint, ctypes.c_size_t]
    kernel32.GlobalAlloc.restype = ctypes.c_void_p
    kernel32.GlobalLock.argtypes = [ctypes.c_void_p]
    kernel32.GlobalLock.restype = ctypes.c_void_p
    kernel32.GlobalUnlock.argtypes = [ctypes.c_void_p]
    kernel32.GlobalUnlock.restype = ctypes.c_int
    kernel32.GlobalFree.argtypes = [ctypes.c_void_p]
    kernel32.GlobalFree.restype = ctypes.c_void_p

    user32.OpenClipboard.argtypes = [ctypes.c_void_p]
    user32.OpenClipboard.restype = ctypes.c_int
    user32.EmptyClipboard.argtypes = []
    user32.EmptyClipboard.restype = ctypes.c_int
    user32.SetClipboardData.argtypes = [ctypes.c_uint, ctypes.c_void_p]
    user32.SetClipboardData.restype = ctypes.c_void_p
    user32.CloseClipboard.argtypes = []
    user32.CloseClipboard.restype = ctypes.c_int

    # Files and Python strings are UTF-8/Unicode. CF_UNICODETEXT uses UTF-16LE
    # at the Windows clipboard boundary to preserve Cyrillic and other scripts.
    payload = (text + "\0").encode("utf-16-le")
    handle = kernel32.GlobalAlloc(0x0002, len(payload))  # GMEM_MOVEABLE
    if not handle:
        raise SkillRunError("Windows clipboard allocation failed")

    transferred = False
    try:
        pointer = kernel32.GlobalLock(handle)
        if not pointer:
            raise SkillRunError("Windows clipboard memory lock failed")
        try:
            ctypes.memmove(pointer, payload, len(payload))
        finally:
            kernel32.GlobalUnlock(handle)

        if not user32.OpenClipboard(None):
            raise SkillRunError("Cannot open the Windows clipboard")
        try:
            if not user32.EmptyClipboard():
                raise SkillRunError("Cannot clear the Windows clipboard")
            if not user32.SetClipboardData(13, handle):  # CF_UNICODETEXT
                raise SkillRunError("Cannot write Unicode text to the Windows clipboard")
            transferred = True  # Windows now owns the allocation.
        finally:
            user32.CloseClipboard()
    finally:
        if not transferred:
            kernel32.GlobalFree(handle)


def _section_blocks(body_lines: list[str], contract: dict[str, Any]) -> tuple[dict[str, list[str]], list[str]]:
    errors: list[str] = []
    sections = contract.get("sections")
    if not isinstance(sections, list) or not sections:
        return {}, ["Response contract has no section definitions"]

    expected = [item.get("heading") for item in sections if isinstance(item, dict)]
    if len(expected) != len(sections) or any(not isinstance(x, str) or not x for x in expected):
        return {}, ["Response contract contains an invalid section definition"]
    if len(expected) != len(set(expected)):
        return {}, ["Response contract contains duplicate section headings"]

    heading_lines = [
        (index, line[3:].strip())
        for index, line in enumerate(body_lines)
        if line.startswith("## ")
    ]
    unexpected = [(index, heading) for index, heading in heading_lines if heading not in expected]
    for _, heading in unexpected:
        errors.append(f"Unexpected section heading: ## {heading}")

    positions: dict[str, list[int]] = {
        heading: [i for i, found_heading in heading_lines if found_heading == heading]
        for heading in expected
    }
    for heading, found in positions.items():
        if not found:
            errors.append(f"Missing section: ## {heading}")
        elif len(found) > 1:
            errors.append(f"Duplicate section: ## {heading}")

    present = [(heading, found[0]) for heading, found in positions.items() if found]
    if [pos for _, pos in present] != sorted(pos for _, pos in present):
        errors.append("Response sections are out of the required order")

    blocks: dict[str, list[str]] = {}
    ordered_positions = sorted((pos, heading) for heading, pos in present)
    all_heading_positions = sorted(index for index, _ in heading_lines)
    for start, heading in ordered_positions:
        next_headings = [index for index in all_heading_positions if index > start]
        end = next_headings[0] if next_headings else len(body_lines)
        blocks[heading] = body_lines[start + 1:end]
    if present and any(line.strip() for line in body_lines[:present[0][1]]):
        errors.append("Unexpected content before the first response section")
    return blocks, errors


def _none_response(lines: list[str], prefix: str, require_reason: bool, label: str) -> tuple[bool, list[str]]:
    nonempty = [line.strip() for line in lines if line.strip()]
    if not nonempty or not nonempty[0].startswith(prefix):
        return False, []
    errors: list[str] = []
    reason = nonempty[0][len(prefix):].strip()
    if require_reason and not reason:
        errors.append(f"{label}: NONE requires a non-empty reason")
    if len(nonempty) > 1:
        errors.append(f"{label}: NONE must be the only content in the section")
    return True, errors


def _parse_records(
    lines: list[str],
    *,
    start_field: str,
    fields: list[str],
    label: str,
    severity_field: str | None = None,
    severity_values: list[str] | None = None,
    continuation_prefix: str = "",
) -> list[str]:
    errors: list[str] = []
    allowed = set(fields)
    records: list[dict[str, str]] = []
    current: dict[str, str] | None = None
    current_field: str | None = None

    def finish() -> None:
        nonlocal current, current_field
        if current is None:
            return
        for field in fields:
            if field not in current:
                errors.append(f"{label}: missing field {field}")
            elif not current[field].strip():
                errors.append(f"{label}: field {field} is empty")
        if severity_field and severity_field in current and severity_values:
            if current[severity_field] not in severity_values:
                errors.append(
                    f"{label}: invalid {severity_field} {current[severity_field]!r}; "
                    f"allowed: {', '.join(severity_values)}"
                )
        records.append(current)
        current = None
        current_field = None

    for line_number, raw in enumerate(lines, start=1):
        if not raw.strip():
            continue
        if continuation_prefix and raw.startswith(continuation_prefix):
            if current is None or current_field is None:
                errors.append(f"{label}: continuation without a preceding field at section line {line_number}")
            else:
                current[current_field] = (current[current_field] + "\n" + raw[len(continuation_prefix):].strip()).strip()
            continue
        line = raw.strip()
        if ":" not in line:
            errors.append(f"{label}: malformed content at section line {line_number}: {line!r}; continuation lines must use the configured prefix")
            continue
        field, value = line.split(":", 1)
        field = field.strip()
        value = value.strip()
        if field not in allowed:
            errors.append(f"{label}: unexpected field {field!r}")
            continue
        if field == start_field:
            finish()
            current = {}
        elif current is None:
            errors.append(f"{label}: field {field} appears before {start_field}")
            continue
        if current is None:
            continue
        if field in current:
            errors.append(f"{label}: duplicate field {field}")
            continue
        current[field] = value
        current_field = field

    finish()
    if not records:
        errors.append(f"{label}: expected at least one complete record or an allowed NONE value")
    return errors


def validate_response(response: str, token: str, contract: dict[str, Any]) -> list[str]:
    """Validate envelope and structural response contract; never infer semantic quality."""
    errors: list[str] = []
    contract_errors = _validate_response_contract(contract)
    if contract_errors:
        return ["Response contract is invalid: " + "; ".join(contract_errors)]
    lines = response.splitlines()
    envelope = contract.get("envelope")
    if (
        not isinstance(envelope, dict)
        or not isinstance(envelope.get("begin"), str)
        or not envelope.get("begin")
        or not isinstance(envelope.get("end"), str)
        or not envelope.get("end")
    ):
        errors.append("Response contract has no valid envelope markers")
        begin_marker = envelope.get("begin", "") if isinstance(envelope, dict) else ""
        end_marker = envelope.get("end", "") if isinstance(envelope, dict) else ""
    else:
        begin_marker, end_marker = envelope["begin"], envelope["end"]
    if not token or re.search(r"\s", token):
        errors.append("Expected token is empty or contains whitespace")
    if not lines or lines[0] != f"{begin_marker} {token}":
        errors.append(f"First line must be exactly: {begin_marker} {token}")
    if not lines or lines[-1] != f"{end_marker} {token}":
        errors.append(f"Last line must be exactly: {end_marker} {token}")
    if len(lines) < 2:
        errors.append("Response is too short to contain the required envelope")

    sections = contract.get("sections") if isinstance(contract, dict) else None
    if not isinstance(contract, dict) or not isinstance(sections, list):
        return errors + ["Response contract must be an object with a sections list"]

    body = lines[1:-1] if len(lines) >= 2 else []
    blocks, block_errors = _section_blocks(body, contract)
    errors.extend(block_errors)

    for section in sections:
        if not isinstance(section, dict):
            continue
        heading = section.get("heading")
        if heading not in blocks:
            continue
        section_lines = blocks[heading]
        kind = section.get("kind")
        label = f"## {heading}"

        if kind == "findings":
            none_prefix = section.get("none_prefix")
            if not isinstance(none_prefix, str) or not none_prefix:
                errors.append(f"{label}: response contract has no NONE prefix")
                none_used = False
            else:
                none_used, none_errors = _none_response(
                    section_lines,
                    none_prefix,
                    bool(section.get("none_requires_reason", True)),
                    label,
                )
                errors.extend(none_errors)
            if not none_used:
                errors.extend(
                    _parse_records(
                        section_lines,
                        start_field=section.get("record_start", ""),
                        fields=section.get("fields", []),
                        label=label,
                        severity_field=section.get("severity_field"),
                        severity_values=section.get("severity_values"),
                        continuation_prefix=contract.get("continuation_prefix", ""),
                    )
                )
        elif kind == "records":
            none_value = section.get("none_value")
            if isinstance(none_value, str) and none_value and "\n".join(
                line.strip() for line in section_lines if line.strip()
            ) == none_value:
                continue
            none_prefix = section.get("none_prefix")
            if none_prefix:
                none_used, none_errors = _none_response(
                    section_lines,
                    none_prefix,
                    bool(section.get("none_requires_reason", True)),
                    label,
                )
                errors.extend(none_errors)
                if none_used:
                    continue
            errors.extend(
                _parse_records(
                    section_lines,
                    start_field=section.get("record_start", ""),
                    fields=section.get("fields", []),
                    label=label,
                    continuation_prefix=contract.get("continuation_prefix", ""),
                )
            )
        else:
            errors.append(f"{label}: unsupported contract section kind {kind!r}")
    return errors


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="skillrun",
        description="Build a Skill-bound prompt and structurally validate its response.",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    build = subparsers.add_parser("build", help="load a Skill and copy the prompt to the Windows clipboard")
    build.add_argument("route", help="Skill ID from MODULE_REGISTRY.json")
    build.add_argument("--task", required=True, help="user task to append to the Skill prompt")

    check = subparsers.add_parser("check", help="validate a response file against the selected route contract")
    check.add_argument("route", help="Skill ID from MODULE_REGISTRY.json")
    check.add_argument("--response", required=True, help="UTF-8 text file containing the model response")
    check.add_argument("--token", required=True, help="one-time token printed by the build command")
    return parser


def main(argv: list[str] | None = None, *, root: Path = ROOT) -> int:
    args = _parser().parse_args(argv)
    try:
        if args.command == "build":
            token = secrets.token_urlsafe(24)
            prompt = build_prompt(root, args.route, args.task, token)
            copy_to_clipboard(prompt)
            print("Prompt copied to the Windows clipboard.")
            print(f"One-time response token: {token}")
            return 0

        _, _, _, config = _load_skill_contract(root, args.route)
        response_text = Path(args.response).read_text(encoding="utf-8")
        errors = validate_response(response_text, args.token, config["response"])
        if errors:
            for error in errors:
                print(f"REJECTED: {error}", file=sys.stderr)
            return 1
        print(
            "ACCEPTED: envelope and required fields are structurally valid; "
            "this does not prove semantic execution of the Skill."
        )
        return 0
    except (SkillRunError, OSError, UnicodeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2

if __name__ == "__main__":
    raise SystemExit(main())
