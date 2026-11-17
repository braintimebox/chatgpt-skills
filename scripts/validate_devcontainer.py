#!/usr/bin/env python3
"""Validate the repository's Dev Container configuration without launching it."""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONFIG = ROOT / ".devcontainer" / "devcontainer.json"


def validate(path: Path = CONFIG) -> list[str]:
    errors: list[str] = []
    if not path.is_file():
        return [f"Missing Dev Container configuration: {path}"]
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        return [f"Cannot read valid JSON from {path}: {exc}"]
    if not isinstance(data, dict):
        return ["Dev Container configuration root must be an object"]
    for key in ("name", "image", "remoteUser"):
        if not isinstance(data.get(key), str) or not data[key].strip():
            errors.append(f"'{key}' must be a non-empty string")
    image = data.get("image", "")
    if isinstance(image, str) and "python" not in image.lower():
        errors.append("Dev Container image must provide Python")
    customizations = data.get("customizations", {})
    vscode = customizations.get("vscode", {}) if isinstance(customizations, dict) else {}
    extensions = vscode.get("extensions", []) if isinstance(vscode, dict) else []
    if not isinstance(extensions, list) or any(not isinstance(x, str) or not x.strip() for x in extensions):
        errors.append("VS Code extensions must be a list of non-empty strings")
    command = data.get("postCreateCommand")
    if command is not None and not isinstance(command, (str, list, dict)):
        errors.append("'postCreateCommand' must be a string, list, or object")
    return errors


if __name__ == "__main__":
    problems = validate()
    if problems:
        print("\n".join(f"ERROR: {item}" for item in problems), file=sys.stderr)
        raise SystemExit(1)
    print("Dev Container configuration validation passed.")
