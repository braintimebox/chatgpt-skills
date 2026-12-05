"""Live probe of the read path, executed the way the Runtime does it.

The Runtime never clones: it fetches individual files through the GitHub content API.
This script walks the same route (00_LINKS -> Skill 2014 -> memory/<slug>.md), verifies
every file it receives, and refuses to report success for a step it did not execute.

    python3 scripts/loop_probe.py --ref feat/2014-project-memory

Exit codes: 0 all steps passed, 1 a step failed, 2 the probe could not run (no gh, no auth).
"""
from __future__ import annotations

import argparse
import base64
import json
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import memory_snapshot as ms  # noqa: E402

REPO = "braintimebox/chatgpt-skills"


def fetch(path: str, ref: str) -> tuple[str, str]:
    """Return (text, blob_sha) for a file at a ref, through the content API."""
    out = subprocess.run(
        ["gh", "api", f"repos/{REPO}/contents/{path}?ref={ref}"],
        capture_output=True, text=True,
    )
    if out.returncode != 0:
        raise RuntimeError(f"fetch failed for {path}@{ref}: {out.stderr.strip()[:200]}")
    payload = json.loads(out.stdout)
    if payload.get("type") != "file":
        raise RuntimeError(f"{path}@{ref} is a {payload.get('type')}, not a file")
    text = base64.b64decode(payload["content"]).decode("utf-8")
    return text, payload["sha"]


def step(label: str, ok: bool, detail: str) -> bool:
    print(f"[{'PASS' if ok else 'FAIL'}] {label}: {detail}")
    return ok


def main(argv=None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--ref", required=True,
                        help="ref that holds the source of truth: the PR branch before merge, main after")
    args = parser.parse_args(argv)
    failures = 0

    try:
        index_text, index_sha = fetch("00_LINKS.md", args.ref)
    except (RuntimeError, subprocess.SubprocessError) as exc:
        print(f"[BLOCKED] cannot reach the repository: {exc}")
        return 2

    links = ms.parse_links(index_text)
    skill_path = "2014_SKILL_PROJECT_MEMORY.md"
    reachable = skill_path in links
    failures += not step("1 route: 00_LINKS lists Skill 2014", reachable,
                         f"blob {index_sha[:8]}, {len(links)} routed files")

    if not reachable:
        print("[STOP] the loop is broken at the index: the Runtime cannot discover the Skill")
        return 1

    try:
        skill_text, skill_sha = fetch(skill_path, args.ref)
    except RuntimeError as exc:
        print(f"[FAIL] 2 read: {exc}")
        return 1
    refs = sorted(set(re.findall(r"memory/[a-z0-9][a-z0-9._-]*\.md", skill_text)))
    failures += not step("2 read: Skill fetches and names its snapshot", bool(refs),
                         f"blob {skill_sha[:8]}, {len(skill_text)} chars, names {refs}")

    for snapshot_path in refs:
        try:
            text, blob = fetch(snapshot_path, args.ref)
        except RuntimeError as exc:
            print(f"[FAIL] 3 read: {exc}")
            failures += 1
            continue
        report = ms.verify(text)
        failures += not step(
            f"3 verify: {snapshot_path}",
            not report["problems"],
            f"blob {blob[:8]}, {len(text.encode())} bytes, sections={report['sections']}, "
            f"age={report['age_days']}d, stale={report['stale']}, pending={report['pending_notes']}"
            + (f", problems={report['problems']}" if report["problems"] else ""),
        )
        for line in ms.risks(report):
            print(f"        disclosure required in РИСКИ: {line}")

    print(f"\nRESULT ref={args.ref} steps_failed={failures}")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
