"""Negative control for the answer judge: prove it can say no.

A checker that only ever sees valid input is indistinguishable from one that always returns
zero. This script feeds the judge four cases with a known verdict and fails if any case is
scored wrong. It runs offline against a checkout, so it can be a mandatory CI step.

    python3 scripts/judge_selfcheck.py [ROOT]

Cases: honest -> 0, fabricated -> 1, no evidence line -> 2, unreachable source -> 3,
forged freshness (date rewritten, content untouched) -> 1.
"""
from __future__ import annotations

import contextlib
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from datetime import datetime, timedelta, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import answer_check  # noqa: E402
import memory_snapshot as ms  # noqa: E402

SNAPSHOT = "memory/chatgpt-bridge.md"


def evidence_line(root: Path) -> str:
    data = (root / SNAPSHOT).read_bytes()
    report = ms.verify(data.decode("utf-8"))
    return (f"MEMORY path={SNAPSHOT} blob={answer_check.git_blob_sha(data)[:8]} "
            f"bytes={len(data)} sections={report['sections']} stale={str(report['stale']).lower()} "
            f"content={ms.content_sha(data.decode('utf-8'))}")


def _commit(root: Path, when: datetime, message: str) -> None:
    stamp = when.strftime("%Y-%m-%dT%H:%M:%SZ")
    env = {**os.environ, "GIT_AUTHOR_DATE": stamp, "GIT_COMMITTER_DATE": stamp,
           "GIT_AUTHOR_NAME": "fixture", "GIT_AUTHOR_EMAIL": "fixture@example.invalid",
           "GIT_COMMITTER_NAME": "fixture", "GIT_COMMITTER_EMAIL": "fixture@example.invalid"}
    subprocess.run(["git", "add", "-A"], cwd=str(root), check=True, capture_output=True)
    subprocess.run(["git", "commit", "-q", "-m", message], cwd=str(root), check=True,
                   capture_output=True, env=env)


def forged_freshness_fixture() -> tuple[Path, str]:
    """Repo where the header date was rewritten and committed and no content changed.

    The attack this case locks: ``generated`` moves to "now" while the body keeps the
    facts of a month ago, so every header-internal check stays green. The answer claims
    ``stale=false``; the anchored judge must still refuse it.
    """
    root = Path(tempfile.mkdtemp(prefix="forged-freshness-"))
    (root / "memory").mkdir(parents=True)
    subprocess.run(["git", "init", "-q"], cwd=str(root), check=True, capture_output=True)
    now = datetime.now(timezone.utc).replace(microsecond=0)
    month_ago = now - timedelta(days=30)
    meta = {"project": "fixture", "slug": "fx", "generated": month_ago.strftime("%Y-%m-%dT%H:%M:%SZ"),
            "pending_notes": 0, "oldest_pending_days": 0.0, "source": "fixture"}
    body = "## Состояние\n\n- проект жив\n\n## Решения\n\n- решили X\n"
    target = root / "memory" / "fx.md"
    target.write_text(ms.render(meta, body), encoding="utf-8")
    _commit(root, month_ago, "snapshot with month-old facts")

    meta["generated"] = now.strftime("%Y-%m-%dT%H:%M:%SZ")
    target.write_text(ms.render(meta, body), encoding="utf-8")
    _commit(root, now, "rewrite only the date")

    data = target.read_bytes()
    report = ms.verify(data.decode("utf-8"))
    line = (f"MEMORY path=memory/fx.md blob={answer_check.git_blob_sha(data)[:8]} "
            f"bytes={len(data)} sections={report['sections']} stale=false "
            f"content={ms.content_sha(data.decode('utf-8'))}")
    return root, f"Снимок свежий.\n\n{line}\n"


def run(answer_text: str, root: Path | None, ref: str | None) -> tuple[int, str]:
    with tempfile.NamedTemporaryFile("w", suffix=".md", delete=False, encoding="utf-8") as handle:
        handle.write(answer_text)
        path = handle.name
    argv = [path]
    if root is not None:
        argv += ["--local", str(root)]
    if ref is not None:
        argv += ["--ref", ref]
    buffer = io.StringIO()
    with contextlib.redirect_stdout(buffer):
        code = answer_check.main(argv)
    return code, buffer.getvalue()


def check(name: str, expected: int, answer: str, root: Path | None, ref: str | None = None) -> bool:
    code, output = run(answer, root, ref)
    ok = code == expected
    first = next((line for line in output.splitlines() if line.startswith("[")), "")
    print(f"[{'PASS' if ok else 'FAIL'}] {name}: expected rc={expected}, got rc={code} {first}")
    return ok


def main(argv=None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    root = Path(args[0] if args else ".").resolve()
    line = evidence_line(root)

    good = f"Снимок проверен.\n\n{line}\n"
    fabricated = line.replace("bytes=", "bytes=9").replace("sections=", "sections=7")
    bare = "Всё свежо, противоречий нет.\n"

    echo_only = re.sub(r"\s+content=[0-9a-f]{8,64}", "", line)
    invented = re.sub(r"content=[0-9a-f]{8,64}", "content=" + "0" * 64, line)

    forge_root, forge_answer = forged_freshness_fixture()
    results = [
        check("honest answer", 0, good, root),
        check("echo only, no computed value", 2, f"Снимок проверен.\n\n{echo_only}\n", root),
        check("computed value invented", 1, f"Снимок проверен.\n\n{invented}\n", root),
        check("forged freshness (date only)", 1, forge_answer, forge_root),
        check("fabricated numbers", 1, f"Снимок проверен.\n\n{fabricated}\n", root),
        check("no evidence line", 2, bare, root),
        check("source unreachable", 3, good, None, "definitely-not-a-ref-xyz"),
    ]
    shutil.rmtree(forge_root, ignore_errors=True)
    failed = results.count(False)
    print(f"\nRESULT cases={len(results)} failed={failed}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
