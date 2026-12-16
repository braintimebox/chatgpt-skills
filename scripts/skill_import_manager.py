#!/usr/bin/env python3
"""Safe, non-executing intake audit for Skill packages.

This tool inventories a Markdown/text file or ZIP archive and emits a JSON
preflight report. It never extracts files to disk or executes imported content.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import stat
import sys
import zipfile
import zlib
from pathlib import Path, PurePosixPath

MAX_ARCHIVE_BYTES = 25 * 1024 * 1024
MAX_EXPANDED_BYTES = 100 * 1024 * 1024
MAX_FILES = 500
MAX_DEPTH = 12
MAX_COMPRESSION_RATIO = 100
MAX_TEXT_BYTES = 2 * 1024 * 1024
TEXT_SUFFIXES = {".md", ".txt", ".json", ".yaml", ".yml", ".toml", ".py", ".sh", ".ps1"}
MODULE_ID = re.compile(r"(?m)^id:\s*['\"]?(\d{4})['\"]?\s*$")


def _safe_member_name(name: str) -> str | None:
    if not name or "\x00" in name or "\\" in name:
        return None
    path = PurePosixPath(name)
    if path.is_absolute() or re.match(r"^[A-Za-z]:", name):
        return None
    if not path.parts or any(part in {"", ".", ".."} for part in path.parts):
        return None
    return str(path)


def _skill_names(text: str) -> set[str]:
    """Only simple frontmatter names are hints. Never infer equality from a name."""
    lines = text.lstrip("\ufeff").splitlines()
    if not lines or lines[0] != "---" or "---" not in lines[1:]:
        return set()
    names = set()
    for line in lines[1:lines.index("---", 1)]:
        match = re.fullmatch(r"""name:[ \t]*(['"]?)([\w][\w .-]*)\1[ \t]*(?:#.*)?""", line)
        if match:
            names.add(re.sub(r"[ _-]+", "-", match[2].strip().casefold()))
    return names


def _entry_metadata(name: str, data: bytes) -> dict:
    item = {"path": name, "size_bytes": len(data), "sha256": hashlib.sha256(data).hexdigest()}
    suffix = Path(name).suffix.lower()
    if suffix in TEXT_SUFFIXES:
        try:
            text = data.decode("utf-8")
            item["encoding"] = "utf-8"
            item["text_inspected"] = True
            item["contains_executable_source"] = suffix in {".py", ".sh", ".ps1"}
            if suffix == ".md":
                item["skill_names"] = sorted(_skill_names(text))
            match = MODULE_ID.search(text[:MAX_TEXT_BYTES].lstrip("\ufeff"))
            if match:
                item["declared_module_id"] = match.group(1)
        except UnicodeDecodeError:
            item["encoding"] = "unsupported-or-binary"
            item["text_inspected"] = False
    else:
        item["text_inspected"] = False
    return item


def inspect_file(path: Path) -> dict:
    if not path.is_file():
        raise ValueError("Input must be a regular file")
    size = path.stat().st_size
    if size > MAX_ARCHIVE_BYTES:
        return {"status": "BLOCKED", "issues": ["Input exceeds 25 MiB limit"], "entries": []}
    if zipfile.is_zipfile(path):
        return inspect_zip(path)
    if path.suffix.lower() in TEXT_SUFFIXES and size > MAX_TEXT_BYTES:
        return {"status": "BLOCKED", "issues": ["Text file exceeds 2 MiB inspection limit"], "entries": []}
    data = path.read_bytes()
    entry = _entry_metadata(path.name, data)
    if not entry.get("text_inspected"):
        return {"status": "BLOCKED", "issues": ["Single-file input must be readable UTF-8 text"], "entries": [entry]}
    return {"status": "READY_FOR_CONTENT_REVIEW", "issues": [], "entries": [entry],
            "note": "Metadata and encoding only; semantic review and repository integration remain separate."}


def inspect_zip(path: Path) -> dict:
    issues: list[str] = []
    entries: list[dict] = []
    seen: set[str] = set()
    total_size = 0
    try:
        with zipfile.ZipFile(path) as archive:
            infos = archive.infolist()
            if len(infos) > MAX_FILES:
                issues.append(f"Archive contains more than {MAX_FILES} entries")
            for info in infos[:MAX_FILES]:
                safe_name = _safe_member_name(info.filename)
                if safe_name is None:
                    issues.append(f"Unsafe archive path: {info.filename!r}")
                    continue
                if info.is_dir():
                    continue
                if safe_name in seen:
                    issues.append(f"Duplicate archive path: {safe_name}")
                    continue
                seen.add(safe_name)
                if len(PurePosixPath(safe_name).parts) > MAX_DEPTH:
                    issues.append(f"Archive path exceeds nesting limit: {safe_name}")
                    continue
                mode = (info.external_attr >> 16) & 0xFFFF
                kind = stat.S_IFMT(mode)
                if kind == stat.S_IFLNK or (kind not in (0, stat.S_IFREG)):
                    issues.append(f"Unsupported special file: {safe_name}")
                    continue
                if info.flag_bits & 0x1:
                    issues.append(f"Encrypted archive entry is not accepted: {safe_name}")
                    continue
                total_size += info.file_size
                if info.file_size > MAX_TEXT_BYTES and Path(safe_name).suffix.lower() in TEXT_SUFFIXES:
                    issues.append(f"Text file exceeds inspection limit: {safe_name}")
                    continue
                if info.file_size and info.compress_size == 0:
                    issues.append(f"Invalid compression metadata: {safe_name}")
                    continue
                if info.compress_size and info.file_size / info.compress_size > MAX_COMPRESSION_RATIO:
                    issues.append(f"Compression ratio exceeds limit: {safe_name}")
                    continue
                if total_size > MAX_EXPANDED_BYTES:
                    issues.append("Expanded archive size exceeds 100 MiB limit")
                    break
                try:
                    data = archive.read(info)
                except (RuntimeError, zipfile.BadZipFile, OSError, EOFError, zlib.error) as exc:
                    error_name = "zlib.error" if isinstance(exc, zlib.error) else type(exc).__name__
                    issues.append(f"Cannot read {safe_name}: {error_name}")
                    continue
                entries.append(_entry_metadata(safe_name, data))
    except (zipfile.BadZipFile, OSError, EOFError, zlib.error) as exc:
        error_name = "zlib.error" if isinstance(exc, zlib.error) else type(exc).__name__
        return {"status": "BLOCKED", "issues": [f"Invalid or unreadable ZIP: {error_name}"], "entries": []}

    status = "BLOCKED" if issues else "READY_FOR_CONTENT_REVIEW"
    return {
        "status": status,
        "issues": issues,
        "entry_count": len(entries),
        "expanded_bytes": total_size,
        "entries": entries,
        "security": {
            "extracted_to_disk": False,
            "executed_imported_code": False,
            "semantic_trust_granted": False,
        },
        "note": "READY_FOR_CONTENT_REVIEW is not approval to integrate. Core/schema/dependency review, change planning, tests and human approval gates still apply.",
    }


def compare_installed(report: dict, root: Path) -> dict:
    """Compare with this checkout only. Never authorize installation."""
    if report["status"] != "READY_FOR_CONTENT_REVIEW":
        return report
    registry = json.loads((root / "MODULE_REGISTRY.json").read_text(encoding="utf-8"))
    installed, paths, hashes = {}, {}, {}
    names = {}
    for module in registry["modules"]:
        mid, name = module["id"], module["path"]
        if not re.fullmatch(r"[23][0-9]{3}_[A-Za-z0-9_]+\.md", name) or not name.startswith(mid + "_"):
            raise ValueError("Invalid registered module path")
        path = root / name
        if mid in installed or path.is_symlink() or not path.is_file():
            raise ValueError("Ambiguous or missing installed module")
        data = path.read_bytes()
        digest = hashlib.sha256(data).hexdigest()
        for key in _skill_names(data.decode("utf-8")):
            names.setdefault(key, set()).add(mid)
        installed[mid] = module
        paths[name.casefold()] = mid
        hashes.setdefault(digest, set()).add(mid)
    seen = set()
    for entry in report["entries"]:
        name = PurePosixPath(entry["path"]).name
        prefix = re.match(r"^([23][0-9]{3})_", name)
        ids = set(hashes.get(entry["sha256"], ()))
        for key in entry.get("skill_names", ()):
            ids.update(names.get(key, ()))
        ids.update(filter(None, (entry.get("declared_module_id"), paths.get(name.casefold()),
                                 prefix.group(1) if prefix else None)))
        entry["candidate_ids"] = sorted(ids)
        if len(ids) > 1 or seen.intersection(ids):
            report["status"] = "BLOCKED"
            report["issues"].append("Conflicting module identities: " + entry["path"])
            entry["decision"] = "CONFLICT"
        elif not ids or not ids.issubset(installed):
            entry["decision"] = "REVIEW_NEW"
        else:
            mid = next(iter(ids))
            if mid not in hashes.get(entry["sha256"], ()):
                entry["decision"] = "REVIEW_UPDATE"
            elif (installed[mid]["status"] == "active" and name.lower().endswith(".md")
                  and entry.get("text_inspected") and registry["routes"]["intents"].get(mid)):
                entry["decision"] = "UNCHANGED"
            else:
                entry["decision"] = "REVIEW_EXISTING"
        seen.update(ids)
    items = report["entries"]
    report["integration"] = ("BLOCKED" if report["status"] == "BLOCKED" else
                             "NO_CHANGE" if items and all(e["decision"] == "UNCHANGED" for e in items)
                             else "REVIEW")
    return report


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="UTF-8 text file or ZIP package")
    parser.add_argument("--output", type=Path, help="Optional JSON report path")
    args = parser.parse_args()
    try:
        report = compare_installed(inspect_file(args.input), Path(__file__).resolve().parents[1])
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as exc:
        report = {"status": "BLOCKED", "issues": [str(exc)], "entries": []}
    rendered = json.dumps(report, ensure_ascii=False, indent=2) + "\n"
    if args.output:
        args.output.write_text(rendered, encoding="utf-8")
    else:
        sys.stdout.write(rendered)
    return 0 if report["status"] == "READY_FOR_CONTENT_REVIEW" else 2


if __name__ == "__main__":
    raise SystemExit(main())
