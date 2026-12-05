#!/usr/bin/env python3
"""Measure how much text must be read before the first fact of an answer.

The runtime's Custom Instructions start a chain: read the Core Contract, then the routing
table, then the Skill. This prints that chain with sizes, so the cost of "explaining how to
read" is a number that moves when the documents change, instead of an impression.

    python3 scripts/read_chain.py            # full chain, route 2014
    python3 scripts/read_chain.py --route 2014 --skip-entry
"""
from __future__ import annotations

import argparse
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TOKENS_PER_CHAR = 0.25


def size(path: Path) -> int:
    try:
        return len(path.read_text(encoding="utf-8"))
    except OSError:
        return 0


def entry_targets(custom_instructions: Path) -> list[str]:
    """Files the Custom Instructions order the model to read before answering."""
    text = custom_instructions.read_text(encoding="utf-8")
    ordered = []
    for line in text.splitlines():
        if line.startswith(("ENTRY:", "ROUTE:")):
            ordered += re.findall(r"\b(\d{4}_[A-Z0-9_]+\.md|0\d_LINKS\.md)\b", line)
    return list(dict.fromkeys(ordered))


def skill_for(route: str) -> Path | None:
    matches = sorted(ROOT.glob(f"{route}_SKILL_*.md"))
    return matches[0] if matches else None


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Print the meta-read chain before the first answer")
    ap.add_argument("--route", default="2014", help="Skill number whose route is measured")
    ap.add_argument("--skip-entry", action="store_true",
                    help="measure the chain as if ENTRY/ROUTE were not ordered (narrow route)")
    args = ap.parse_args(argv)

    chain: list[tuple[str, int]] = [("CHATGPT_CUSTOM_INSTRUCTIONS.md", size(ROOT / "CHATGPT_CUSTOM_INSTRUCTIONS.md"))]
    if not args.skip_entry:
        for name in entry_targets(ROOT / "CHATGPT_CUSTOM_INSTRUCTIONS.md"):
            chain.append((name, size(ROOT / name)))
    skill = skill_for(args.route)
    if skill:
        chain.append((skill.name, size(skill)))
    else:
        print(f"no Skill file for route {args.route}")

    total = sum(chars for _, chars in chain)
    for name, chars in chain:
        print(f"{chars:>7}  {name}")
    print(f"{total:>7}  total characters, ~{int(total * TOKENS_PER_CHAR)} tokens before the first fact")
    print(f"hops before the first fact: {len(chain)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
