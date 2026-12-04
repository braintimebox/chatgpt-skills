"""Project-memory snapshot pipeline: build, verify, route, promote.

One module holds every step of the loop so that the repository, the CI check and the
runtime probe cannot drift apart:

    source memory  --build-->  memory/<slug>.md  --route-->  Skill 2014  --verify-->  answer
                       ^                                                              |
                       +------------------ promote (human approval) <------------------+

Design rules enforced here rather than described in prose:
  * the published snapshot is regenerated from its source and compared byte for byte,
    so the file cannot be hand-edited into a state no generator can reproduce;
  * the header is signed together with the body, so staleness fields cannot be rejuvenated;
  * promotion without an explicit human approval flag is refused, because the model may
    propose text but must never change what the next reader will treat as fact;
  * routing resolves a query against MODULE_REGISTRY route_when phrases, so "the Skill is
    reachable" is a computed result rather than a claim about the index table.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MEMORY_DIR = ROOT / "memory"
SOURCE_DIR = MEMORY_DIR / "sources"
HEADER_ORDER = (
    "project", "slug", "generated", "memory_sha256", "header_sha256",
    "sections", "pending_notes", "oldest_pending_days", "source",
)
HEADER_RE = re.compile(r"<!-- project-memory snapshot\n(.*?)\n-->\n\n", re.DOTALL)
STALE_AFTER_DAYS = 7
ANCHOR_TOLERANCE = timedelta(minutes=5)

#: Contract for the non-echo field. Stated here once, quoted by the Skill, computed by the
#: judges: sha256 over the file text with every whitespace character removed. No such value
#: exists in the header or in any API response, so reporting it requires running the rule.
CONTENT_SHA_RULE = ("sha256 of the file text with every whitespace character removed "
                    "(re.sub(r'\\s+', '', text)), UTF-8, lowercase hex")


def content_sha(text: str) -> str:
    """Digest of the visible characters only — the value that cannot be echoed."""
    return hashlib.sha256(re.sub(r"\s+", "", text).encode("utf-8")).hexdigest()


# --------------------------------------------------------------------------- hashing

def body_sha(body: str) -> str:
    return hashlib.sha256(body.encode("utf-8")).hexdigest()


def meta_sha(body: str, header: dict) -> str:
    """Hash over the body plus every header field except the two hashes."""
    clean = {k: v for k, v in header.items() if k not in ("memory_sha256", "header_sha256")}
    canonical = json.dumps(clean, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256((body + "\n--meta--\n" + canonical).encode("utf-8")).hexdigest()


def count_sections(body: str) -> int:
    return len(re.findall(r"^## ", body, re.MULTILINE))


# --------------------------------------------------------------------------- render/parse

def render(meta: dict, body: str) -> str:
    header = {
        "project": meta["project"],
        "slug": meta["slug"],
        "generated": meta["generated"],
        "sections": str(count_sections(body)),
        "pending_notes": str(meta["pending_notes"]),
        "oldest_pending_days": str(meta["oldest_pending_days"]),
        "source": meta["source"],
    }
    header["memory_sha256"] = body_sha(body)
    header["header_sha256"] = meta_sha(body, header)
    lines = "\n".join(f"{key}: {header[key]}" for key in HEADER_ORDER)
    return f"<!-- project-memory snapshot\n{lines}\n-->\n\n{body}"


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


# --------------------------------------------------------------------------- anchor

def _git(*args: str, repo: Path = ROOT) -> str | None:
    """Run git and return stdout, or None when git or the object is unavailable."""
    try:
        out = subprocess.run(["git", *args], cwd=str(repo), capture_output=True, text=True, check=True)
    except (OSError, subprocess.CalledProcessError):
        return None
    return out.stdout


def content_anchor(rel_path: str, ref: str = "HEAD", repo: Path = ROOT, limit: int = 40) -> datetime | None:
    """Time of the last commit that changed this file's content.

    A commit that only rewrites the header date does not move the anchor: the
    bodies of that commit and of its parent are identical. So a snapshot can look
    fresh only by gaining new content, not by editing a timestamp. Returns None
    when history is too shallow to tell — the caller must report that instead of
    assuming the file is fine.
    """
    log = _git("log", "--format=%H %ct", "-n", str(limit), ref, "--", rel_path, repo=repo)
    if not log:
        return None
    rows = [line.split() for line in log.splitlines() if line.strip()]
    if not rows:
        return None
    bodies = []
    for sha, _ts in rows:
        text = _git("show", f"{sha}:{rel_path}", repo=repo)
        if text is None:
            return None
        try:
            _, body = parse(text)
        except ValueError:
            body = text
        bodies.append(body_sha(body))
    for index in range(len(rows) - 1):
        if bodies[index] != bodies[index + 1]:
            return datetime.fromtimestamp(int(rows[index][1]), tz=timezone.utc)
    # every known commit carries the same body: the file entered history at the oldest
    # of them, so that is the last moment its content provably existed unchanged
    return datetime.fromtimestamp(int(rows[-1][1]), tz=timezone.utc)


# --------------------------------------------------------------------------- verify

def verify(text: str, now: datetime | None = None, anchor_time: datetime | None = None) -> dict:
    """Verify a snapshot.

    ``anchor_time`` is the time of the last commit that actually changed this
    file's **content** (resolved by the caller from git history). It caps the
    header's ``generated``: a date later than that commit is refused, and age is
    measured from the earlier of the two, so a rewritten date cannot make an old
    body look new. Without it the report says ``anchor: None`` rather than
    pretending it checked.
    """
    now = now or datetime.now(timezone.utc)
    report = {"problems": [], "stale": False, "age_days": None, "pending_notes": 0,
              "sections": 0, "anchor": None}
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

    actual = count_sections(body)
    report["sections"] = actual
    if int(header["sections"]) != actual:
        report["problems"].append(f"sections claims {header['sections']}, body has {actual}")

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
    if anchor_time is not None:
        report["anchor"] = anchor_time.strftime("%Y-%m-%dT%H:%M:%SZ")
        if generated > anchor_time + ANCHOR_TOLERANCE:
            report["problems"].append(
                "generated is later than the last commit that changed this snapshot's content "
                f"({header['generated']} vs {report['anchor']}): a date cannot be newer than the "
                "content it dates, so freshness must come from a content change"
            )
        # age is measured from the earlier of the two claims: a snapshot can never be
        # younger than the evidence that produced it
        reference = min(generated, anchor_time)

    report["age_days"] = round((now - reference).total_seconds() / 86400, 1)
    report["stale"] = report["age_days"] > STALE_AFTER_DAYS
    report["pending_notes"] = int(header["pending_notes"])
    return report


def risks(report: dict) -> list[str]:
    """The lines the Skill obliges the model to disclose in РИСКИ."""
    out = []
    if report["problems"]:
        out.extend(f"snapshot integrity: {p}" for p in report["problems"])
    if report["stale"]:
        out.append(f"snapshot is {report['age_days']} days old; facts may have changed since generation")
    if report["pending_notes"]:
        out.append(f"{report['pending_notes']} proposed facts are not reviewed and are not part of the snapshot")
    return out


# --------------------------------------------------------------------------- routing

def parse_links(links_text: str) -> dict[str, str]:
    """Row of 00_LINKS tables: file name -> 'route when' description."""
    table = {}
    for line in links_text.splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) >= 2 and re.match(r"^\d{4}[A-Za-z0-9_.-]*\.md$", cells[0]):
            table[cells[0]] = cells[1]
    return table


def _tokens(text: str) -> set[str]:
    return {t for t in re.findall(r"[a-z0-9]+", text.lower()) if len(t) > 2}


def resolve(index_text: str, registry: dict, query: str) -> list[tuple[int, str, str]]:
    """Score every routed module against the query; return ranked (score, id, path)."""
    links = parse_links(index_text)
    query_tokens = _tokens(query)
    ranked = []
    for module in registry.get("modules", []):
        path, module_id = module.get("path", ""), str(module.get("id", ""))
        if path not in links:
            continue
        phrase = f"{links[path]} {module.get('route_when', '')} {module.get('purpose', '')} {module.get('name', '')}"
        score = len(query_tokens & _tokens(phrase))
        if score:
            ranked.append((score, module_id, path))
    ranked.sort(key=lambda item: (-item[0], item[1]))
    return ranked


# --------------------------------------------------------------------------- promote

def promote(snapshot_text: str, proposal: str, approved: bool, now: datetime | None = None) -> str:
    """Return the updated snapshot, or refuse. Only a human approval flag turns text into fact."""
    if not approved:
        raise PermissionError(
            "refused: a model-proposed fact cannot enter a snapshot without explicit human approval"
        )
    now = now or datetime.now(timezone.utc)
    header, body = parse(snapshot_text)
    body = body.rstrip("\n") + f"\n- [approved {now:%Y-%m-%d}] {proposal.strip()}\n"
    meta = {
        "project": header["project"],
        "slug": header["slug"],
        "generated": now.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "pending_notes": 0,
        "oldest_pending_days": 0.0,
        "source": header["source"],
    }
    return render(meta, body)


# --------------------------------------------------------------------------- CLI

def _meta_path(slug: str) -> Path:
    return SOURCE_DIR / f"{slug}.meta.json"


def _source_path(slug: str) -> Path:
    return SOURCE_DIR / f"{slug}.md"


def build(slug: str, generated: str | None = None) -> str:
    meta = json.loads(_meta_path(slug).read_text(encoding="utf-8"))
    body = _source_path(slug).read_text(encoding="utf-8")
    if generated:
        meta["generated"] = generated
    return render(meta, body)


def cmd_build(args) -> int:
    text = build(args.slug, args.generated)
    target = MEMORY_DIR / f"{args.slug}.md"
    target.write_text(text, encoding="utf-8")
    print(f"built {target.relative_to(ROOT)} ({len(text)} bytes)")
    return 0


def cmd_check(args) -> int:
    """Regenerate every snapshot from its source and compare bytes with the published file."""
    failures = 0
    for meta_file in sorted(SOURCE_DIR.glob("*.meta.json")):
        slug = meta_file.name[: -len(".meta.json")]
        published = MEMORY_DIR / f"{slug}.md"
        expected = build(slug)
        if not published.is_file():
            print(f"FAIL {slug}: published snapshot missing")
            failures += 1
            continue
        actual = published.read_text(encoding="utf-8")
        if actual != expected:
            print(f"FAIL {slug}: published snapshot is not reproducible from its source")
            failures += 1
            continue
        anchor = content_anchor(f"memory/{slug}.md", ref=args.ref)
        report = verify(actual, anchor_time=anchor)
        if report["problems"]:
            print(f"FAIL {slug}: {'; '.join(report['problems'])}")
            failures += 1
            continue
        where = report["anchor"] or "not_checked (history too shallow to prove a content change)"
        print(f"ok {slug}: reproducible, signed, {report['sections']} sections, "
              f"age {report['age_days']}d, stale={report['stale']}, pending={report['pending_notes']}, "
              f"anchor={where}, content={content_sha(actual)[:12]}")
    return 1 if failures else 0


def cmd_verify(args) -> int:
    text = Path(args.path).read_text(encoding="utf-8")
    report = verify(text)
    print(json.dumps(report, ensure_ascii=False, indent=2))
    for line in risks(report):
        print(f"risk: {line}")
    return 1 if report["problems"] else 0


def cmd_route(args) -> int:
    index_text = (ROOT / "00_LINKS.md").read_text(encoding="utf-8")
    registry = json.loads((ROOT / "MODULE_REGISTRY.json").read_text(encoding="utf-8"))
    ranked = resolve(index_text, registry, args.query)
    if not ranked:
        print("no route matched")
        return 1
    for score, module_id, path in ranked[:3]:
        print(f"{score:>3}  {module_id}  {path}")
    return 0


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Project-memory loop pipeline")
    sub = parser.add_subparsers(dest="command", required=True)

    p_build = sub.add_parser("build")
    p_build.add_argument("--slug", required=True)
    p_build.add_argument("--generated", default=None)
    p_build.set_defaults(func=cmd_build)

    p_check = sub.add_parser("check")
    p_check.add_argument("--ref", default="HEAD", help="ref whose history anchors freshness")
    p_check.set_defaults(func=cmd_check)

    p_verify = sub.add_parser("verify")
    p_verify.add_argument("path")
    p_verify.set_defaults(func=cmd_verify)

    p_route = sub.add_parser("route")
    p_route.add_argument("query")
    p_route.set_defaults(func=cmd_route)

    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
