"""Check a model answer against a source of truth, without trusting the model.

The answer must carry a machine-readable evidence line; every field in it is recomputed:

    MEMORY path=memory/chatgpt-bridge.md blob=4465c580 bytes=1354 sections=3 stale=true

Two sources of truth are supported, and the choice is explicit — a judge that silently
defaults to `main` reports a false refusal when the source lives on a branch:

    --local ROOT   read the file from a checkout (CI, pre-merge, offline)
    --ref REF      read it from the repository at a named branch or sha (post-merge, live)

Exit codes:
    0  every field matched
    1  a field did not match — the answer disagrees with the source
    2  the answer carries no complete evidence line: structurally unverifiable, refused
    3  the judge cannot reach the source (not-found / forbidden / rate-limited / error),
       which is a blocked check and never a verdict about the answer

The model has no vote in the verdict: it can only relay numbers, and numbers are compared.
"""
from __future__ import annotations

import argparse
import base64
import hashlib
import json
import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import memory_snapshot as ms  # noqa: E402

REPO = "braintimebox/chatgpt-skills"
LINE_RE = re.compile(r"^MEMORY\s+(.+)$", re.MULTILINE)
REQUIRED = ("path", "blob", "bytes", "sections", "stale", "content")
#: Fields above can be copied out of the file header or the content API. `content` cannot:
#: it is a digest of the text with whitespace removed, and no response contains it.


def git_blob_sha(data: bytes) -> str:
    """Git's blob id — the same identifier the content API reports, so both modes agree."""
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()


def classify(stderr: str) -> str:
    text = stderr.lower()
    if "404" in text or "not found" in text:
        return "not-found"
    if "403" in text or "forbidden" in text:
        return "forbidden"
    if "429" in text or "rate limit" in text:
        return "rate-limited"
    return "error"


def fetch_local(root: Path, path: str) -> tuple[str, str, int]:
    root = root.resolve()
    target = (root / path).resolve()
    if root not in target.parents:
        raise RuntimeError(f"{path} resolves outside the checkout")
    data = target.read_bytes()
    return data.decode("utf-8"), git_blob_sha(data), len(data)


def fetch_remote(path: str, ref: str) -> tuple[str, str, int]:
    out = subprocess.run(["gh", "api", f"repos/{REPO}/contents/{path}?ref={ref}"],
                         capture_output=True, text=True)
    if out.returncode != 0:
        raise RuntimeError(classify(out.stderr))
    payload = json.loads(out.stdout)
    raw = base64.b64decode(payload["content"])
    return raw.decode("utf-8"), payload["sha"], len(raw)


def parse_claims(text: str) -> dict | None:
    match = LINE_RE.search(text)
    if not match:
        return None
    claims = {}
    for token in match.group(1).split():
        if "=" in token:
            key, value = token.split("=", 1)
            claims[key.strip()] = value.strip()
    return {k: claims[k] for k in REQUIRED if k in claims} or None


def main(argv=None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("answer", help="file containing the model's answer text")
    parser.add_argument("--local", help="checkout to read the evidence from")
    parser.add_argument("--ref", help="branch or sha to read the evidence from")
    parser.add_argument("--now", default=None, help="ISO UTC time to judge staleness against")
    args = parser.parse_args(argv)

    if bool(args.local) == bool(args.ref):
        print("[REFUSED] choose exactly one source of truth: --local ROOT or --ref REF")
        return 2

    text = Path(args.answer).read_text(encoding="utf-8")
    claims = parse_claims(text)
    if not claims:
        print("[REFUSED] no complete 'MEMORY path=... blob=... bytes=... sections=... stale=... "
              "content=...' line; an answer that does not declare its evidence cannot be verified")
        return 2
    missing = [k for k in REQUIRED if k not in claims]
    if missing:
        print(f"[REFUSED] evidence line is incomplete, missing: {', '.join(missing)}")
        return 2

    try:
        if args.local:
            content, blob, size = fetch_local(Path(args.local), claims["path"])
        else:
            content, blob, size = fetch_remote(claims["path"], args.ref)
    except (RuntimeError, OSError) as exc:
        detail = str(exc) if args.ref else f"local read failed: {exc}"
        where = f"local:{args.local}" if args.local else f"ref:{args.ref}"
        print(f"[BLOCKED] cannot reach the source: {detail} (source={where})")
        return 3

    now = datetime.fromisoformat(args.now.replace("Z", "+00:00")) if args.now else datetime.now(timezone.utc)
    anchor = None
    if args.local:
        anchor = ms.content_anchor(claims["path"], ref="HEAD", repo=Path(args.local))
    report = ms.verify(content, now=now, anchor_time=anchor)
    if anchor is None:
        print("[NOTE] anchor=not_checked: freshness is judged from the snapshot header only "
              "(no local history for this path)")

    checks = {
        "blob": (claims["blob"], blob[: len(claims["blob"])]),
        "bytes": (claims["bytes"], str(size)),
        "sections": (claims["sections"], str(report["sections"])),
        "stale": (claims["stale"].lower(), str(report["stale"]).lower()),
        "content": (claims["content"].lower(), ms.content_sha(content)[: len(claims["content"])]),
    }
    failures = 0
    for field, (claimed, actual) in checks.items():
        ok = claimed.lower() == actual.lower()
        failures += not ok
        print(f"[{'PASS' if ok else 'FAIL'}] {field}: claimed {claimed}, actual {actual}")

    if report["problems"]:
        failures += 1
        print(f"[FAIL] snapshot integrity: {'; '.join(report['problems'])}")

    where = f"local:{args.local}" if args.local else f"ref:{args.ref}"
    print(f"\nRESULT source={where} path={claims['path']} mismatches={failures}")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
