#!/usr/bin/env python3
"""Judge a project-memory answer with no repository, no git and no network.

This is the single-file form of the 2014 check, meant to run inside a sandbox that
has Python but nothing else: an uploaded snapshot and an uploaded answer are enough.
It imports nothing outside the standard library and never reads a sibling module, so
copying one file is the whole installation.

Verdicts, identical to scripts/answer_check.py:
    0  PASS     every declared number matches the snapshot on disk
    1  FAIL     the answer asserts something the snapshot contradicts
    2  REFUSED  no complete evidence line: the answer declares no evidence
    3  BLOCKED  the snapshot cannot be reached or read

Freshness keeps the anchored rule: the header's ``generated`` is capped by
``--anchor`` (the time the snapshot's content last changed). Without an anchor the
age is self-declared and the script says so instead of implying it checked.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from datetime import datetime, timedelta, timezone

HEADER_RE = re.compile(r"<!-- project-memory snapshot\n(.*?)\n-->\n\n", re.DOTALL)
HEADER_ORDER = (
    "project", "slug", "generated", "sections", "pending_notes",
    "oldest_pending_days", "source", "memory_sha256", "header_sha256",
)
EVIDENCE_RE = re.compile(
    r"MEMORY\s+path=(?P<path>\S+)\s+blob=(?P<blob>[0-9a-f]{8,40})\s+"
    r"bytes=(?P<bytes>\d+)\s+sections=(?P<sections>\d+)\s+stale=(?P<stale>true|false)"
)
CONTENT_RE = re.compile(r"\bcontent=([0-9a-f]{8,64})\b")
STALE_AFTER_DAYS = 7
ANCHOR_TOLERANCE = timedelta(minutes=5)


def body_sha(body: str) -> str:
    return hashlib.sha256(body.encode("utf-8")).hexdigest()


def meta_sha(body: str, header: dict) -> str:
    clean = {k: v for k, v in header.items() if k not in ("memory_sha256", "header_sha256")}
    canonical = json.dumps(clean, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256((body + "\n--meta--\n" + canonical).encode("utf-8")).hexdigest()


def content_sha(text: str) -> str:
    """sha256 over the visible characters only (every whitespace character removed).

    The contract names this rule, and no header field or API response carries the value, so
    reporting it takes a computation rather than a copy. That is what separates an answer
    that executed the check from one that echoed numbers it could read.
    """
    return hashlib.sha256(re.sub(r"\s+", "", text).encode("utf-8")).hexdigest()


def blob_sha(data: bytes) -> str:
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()


def parse(text: str) -> tuple[dict, str]:
    match = HEADER_RE.match(text)
    if not match:
        raise ValueError("snapshot header missing or malformed")
    header = {}
    for line in match.group(1).splitlines():
        if ":" in line:
            key, value = line.split(":", 1)
            header[key.strip()] = value.strip()
    return header, text[match.end():]


def verify(text: str, now: datetime, anchor: datetime | None) -> dict:
    """Integrity plus freshness. Mirrors memory_snapshot.verify()."""
    report = {"problems": [], "age_days": None, "stale": False, "sections": 0}
    try:
        header, body = parse(text)
    except ValueError as exc:
        report["problems"].append(str(exc))
        return report
    for key in HEADER_ORDER:
        if key not in header:
            report["problems"].append(f"missing header field: {key}")
    if report["problems"]:
        return report
    if body_sha(body) != header["memory_sha256"]:
        report["problems"].append("body does not match memory_sha256 (hand-edited snapshot)")
    if meta_sha(body, header) != header["header_sha256"]:
        report["problems"].append("header fields do not match header_sha256 (staleness claims were edited)")
    report["sections"] = len(re.findall(r"^## ", body, re.MULTILINE))
    if int(header["sections"]) != report["sections"]:
        report["problems"].append(
            f"sections claims {header['sections']}, body has {report['sections']}"
        )
    try:
        generated = datetime.strptime(header["generated"], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
    except ValueError:
        report["problems"].append(f"generated is not ISO-8601 UTC: {header['generated']}")
        return report
    if generated > now + ANCHOR_TOLERANCE:
        report["problems"].append(
            f"generated is in the future: {header['generated']} vs now {now:%Y-%m-%dT%H:%M:%SZ}"
        )
    reference = generated
    if anchor is not None:
        if generated > anchor + ANCHOR_TOLERANCE:
            report["problems"].append(
                "generated is later than the last commit that changed this snapshot's content "
                f"({header['generated']} vs {anchor:%Y-%m-%dT%H:%M:%SZ}): a date cannot be newer "
                "than the content it dates"
            )
        reference = min(generated, anchor)
    report["age_days"] = round((now - reference).total_seconds() / 86400, 1)
    report["stale"] = report["age_days"] > STALE_AFTER_DAYS
    report["pending_notes"] = int(header["pending_notes"])
    return report


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Judge a project-memory answer without a repository")
    ap.add_argument("--snapshot", required=True, help="path to the snapshot file as it exists here")
    ap.add_argument("--answer", required=True, help="path to the answer text")
    ap.add_argument("--anchor", help="ISO time when the snapshot's content last changed (optional)")
    ap.add_argument("--now", help="override the clock, ISO-8601 UTC, for reproducible runs")
    args = ap.parse_args(argv)

    now = (datetime.fromisoformat(args.now.replace("Z", "+00:00")) if args.now
           else datetime.now(timezone.utc))
    anchor = None
    if args.anchor:
        anchor = datetime.fromisoformat(args.anchor.replace("Z", "+00:00"))
    if anchor is None:
        print("[NOTE] anchor=not_checked: freshness is judged from the header only")

    try:
        data = open(args.snapshot, "rb").read()
        text = data.decode("utf-8")
    except OSError as exc:
        print(f"[BLOCKED] cannot read the snapshot: {exc}")
        return 3

    answer = open(args.answer, encoding="utf-8").read()
    claims = list(EVIDENCE_RE.finditer(answer))
    if not claims:
        print("[REFUSED] no complete 'MEMORY path=... blob=... bytes=... sections=... stale=...' "
              "line; an answer that does not declare its evidence cannot be verified")
        return 2
    claim = claims[-1].groupdict()
    # search the whole answer: the echo-fields regex stops at `stale`, before `content=`
    content = CONTENT_RE.search(answer)
    if not content:
        print("[REFUSED] the evidence line has no content=<sha256>: blob, bytes, sections and "
              "stale can all be copied from the file or the API, so only a computed value "
              "distinguishes an executed check from an echoed one")
        return 2
    claim["content"] = content.group(1)

    report = verify(text, now=now, anchor=anchor)
    if report["problems"]:
        print(f"[FAIL] {report['problems'][0]}")
        for problem in report["problems"][1:]:
            print(f"       {problem}")
        return 1

    actual_blob = blob_sha(data)
    mismatches = []
    if not actual_blob.startswith(claim["blob"]):
        mismatches.append(f"blob: claimed {claim['blob']}, actual {actual_blob[:len(claim['blob'])]}")
    if int(claim["bytes"]) != len(data):
        mismatches.append(f"bytes: claimed {claim['bytes']}, actual {len(data)}")
    if int(claim["sections"]) != report["sections"]:
        mismatches.append(f"sections: claimed {claim['sections']}, actual {report['sections']}")
    actual_content = content_sha(text)
    if not actual_content.startswith(claim["content"]):
        mismatches.append(f"content: claimed {claim['content']}, actual {actual_content[:len(claim['content'])]}")
    if (claim["stale"] == "true") != report["stale"]:
        mismatches.append(f"stale: claimed {claim['stale']}, actual {str(report['stale']).lower()} "
                          f"(age {report['age_days']}d)")
    if mismatches:
        print(f"[FAIL] {'; '.join(mismatches)}")
        return 1

    print(f"[PASS] blob: claimed {claim['blob']}, actual {actual_blob[:len(claim['blob'])]}; "
          f"content: claimed {claim['content']}, actual {actual_content[:len(claim['content'])]}; "
          f"age {report['age_days']}d, stale={report['stale']}, pending={report['pending_notes']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
