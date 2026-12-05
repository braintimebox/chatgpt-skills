"""Contract tests for committed project-memory snapshots.

Three properties are enforced, because each one has a silent failure mode:
  * body vs memory_sha256    - the text the model reads was not edited by hand;
  * header vs header_sha256  - staleness fields (generated, pending_notes, sections) were not
                               "rejuvenated" without touching the body, which would make the
                               model report freshness it cannot have;
  * skill <-> files, both ways - a named snapshot that does not exist sends the model to a 404,
                               and a snapshot nobody names is never read at all.
"""
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MEMORY_DIR = ROOT / "memory"
SKILL = ROOT / "2014_SKILL_PROJECT_MEMORY.md"
REQUIRED_KEYS = (
    "project", "slug", "generated", "memory_sha256", "header_sha256",
    "sections", "pending_notes", "oldest_pending_days",
)
HEADER_RE = re.compile(r"<!-- project-memory snapshot\n(.*?)\n-->\n\n", re.DOTALL)
SNAPSHOT_RE = re.compile(r"memory/[a-z0-9][a-z0-9._-]*\.md")


def parse_snapshot(text: str) -> tuple[dict, str]:
    match = HEADER_RE.match(text)
    if not match:
        raise AssertionError("snapshot header missing or malformed")
    header = {}
    for line in match.group(1).splitlines():
        if ":" in line:
            key, value = line.split(":", 1)
            header[key.strip()] = value.strip()
    return header, text[match.end():]


def meta_sha(body: str, header: dict) -> str:
    """Canonical hash over the body plus every header field except the two hashes."""
    clean = {k: v for k, v in header.items() if k not in ("memory_sha256", "header_sha256")}
    canonical = json.dumps(clean, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256((body + "\n--meta--\n" + canonical).encode("utf-8")).hexdigest()


class ProjectMemorySnapshotTests(unittest.TestCase):
    def test_skill_exists_and_is_indexed(self):
        self.assertTrue(SKILL.is_file())
        index = (ROOT / "00_LINKS.md").read_text(encoding="utf-8")
        self.assertIn("2014_SKILL_PROJECT_MEMORY.md", index)

    def test_skill_names_only_existing_snapshots(self):
        skill_text = SKILL.read_text(encoding="utf-8")
        for name in sorted(set(SNAPSHOT_RE.findall(skill_text))):
            self.assertTrue((ROOT / name).is_file(), f"skill names a missing snapshot: {name}")

    def test_every_snapshot_is_referenced_by_the_skill(self):
        skill_text = SKILL.read_text(encoding="utf-8")
        for path in sorted(MEMORY_DIR.glob("*.md")):
            self.assertIn(f"memory/{path.name}", skill_text)

    def test_snapshot_headers_are_complete_and_signed(self):
        for path in sorted(MEMORY_DIR.glob("*.md")):
            header, body = parse_snapshot(path.read_text(encoding="utf-8"))
            for key in REQUIRED_KEYS:
                self.assertIn(key, header, f"{path.name}: missing {key}")

            self.assertRegex(header["memory_sha256"], r"^[0-9a-f]{64}$")
            self.assertRegex(header["header_sha256"], r"^[0-9a-f]{64}$")
            self.assertRegex(header["generated"], r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$")

            body_sha = hashlib.sha256(body.encode("utf-8")).hexdigest()
            self.assertEqual(body_sha, header["memory_sha256"],
                             f"{path.name}: body does not match memory_sha256")
            self.assertEqual(meta_sha(body, header), header["header_sha256"],
                             f"{path.name}: header fields were edited without re-signing")

            actual_sections = len(re.findall(r"^## ", body, re.MULTILINE))
            self.assertEqual(int(header["sections"]), actual_sections,
                             f"{path.name}: header claims {header['sections']} sections, body has {actual_sections}")
            self.assertGreaterEqual(int(header["pending_notes"]), 0)


if __name__ == "__main__":
    unittest.main()


class FreshnessAnchorTests(unittest.TestCase):
    """Freshness must be anchored to history, not to a field the producer writes.

    A signed header protects against a third party editing the file; it cannot stop the
    producer from writing a later date. Two rules close that: a date in the future is
    refused, and a date later than the last commit that changed the content is refused.
    """

    def setUp(self):
        sys.path.insert(0, str(ROOT / "scripts"))
        import memory_snapshot
        self.ms = memory_snapshot
        self.tmp = Path(tempfile.mkdtemp(prefix="anchor-test-"))
        (self.tmp / "memory").mkdir(parents=True)

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def _commit(self, when, message):
        stamp = when.strftime("%Y-%m-%dT%H:%M:%SZ")
        env = {**os.environ, "GIT_AUTHOR_DATE": stamp, "GIT_COMMITTER_DATE": stamp,
               "GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@example.invalid",
               "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@example.invalid"}
        subprocess.run(["git", "add", "-A"], cwd=str(self.tmp), check=True, capture_output=True)
        subprocess.run(["git", "commit", "-q", "-m", message], cwd=str(self.tmp), check=True,
                       capture_output=True, env=env)

    def _write(self, generated):
        meta = {"project": "t", "slug": "fx", "generated": generated.strftime("%Y-%m-%dT%H:%M:%SZ"),
                "pending_notes": 0, "oldest_pending_days": 0.0, "source": "t"}
        body = "## Состояние\n\n- факт\n\n## Решения\n\n- решение\n"
        (self.tmp / "memory" / "fx.md").write_text(self.ms.render(meta, body), encoding="utf-8")

    def test_generated_in_the_future_is_refused(self):
        now = datetime.now(timezone.utc).replace(microsecond=0)
        self._write(now + timedelta(days=2))
        report = self.ms.verify((self.tmp / "memory" / "fx.md").read_text(encoding="utf-8"), now=now)
        self.assertTrue(any("in the future" in p for p in report["problems"]), report["problems"])

    def test_date_only_commit_does_not_move_the_anchor(self):
        subprocess.run(["git", "init", "-q"], cwd=str(self.tmp), check=True, capture_output=True)
        now = datetime.now(timezone.utc).replace(microsecond=0)
        month_ago = now - timedelta(days=30)
        self._write(month_ago)
        self._commit(month_ago, "facts of a month ago")
        self._write(now)
        self._commit(now, "rewrite the date only")

        anchor = self.ms.content_anchor("memory/fx.md", ref="HEAD", repo=self.tmp)
        self.assertIsNotNone(anchor)
        self.assertLess(abs((anchor - month_ago).total_seconds()), 120,
                        f"anchor followed the re-dating: {anchor} vs {month_ago}")
        report = self.ms.verify((self.tmp / "memory" / "fx.md").read_text(encoding="utf-8"),
                                now=now, anchor_time=anchor)
        self.assertTrue(report["stale"], "a re-dated old body was reported as fresh")
        self.assertTrue(any("last commit that changed" in p for p in report["problems"]),
                        report["problems"])


class StandaloneJudgeParityTests(unittest.TestCase):
    """The single-file judge must decide exactly like the in-repo judge.

    Two implementations of one rule drift silently; the sandbox copy is the one that
    runs where nobody can inspect it, so parity is asserted on the same fixtures.
    """

    def setUp(self):
        self.repo = ROOT
        self.snapshot = ROOT / "memory" / "chatgpt-bridge.md"
        self.tmp = Path(tempfile.mkdtemp(prefix="parity-"))
        data = self.snapshot.read_bytes()
        blob = hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()[:8]
        sections = len(re.findall(r"^## ", data.decode("utf-8"), re.MULTILINE))
        content = hashlib.sha256(re.sub(r"\s+", "", data.decode("utf-8")).encode("utf-8")).hexdigest()
        (self.tmp / "ok.txt").write_text(
            "Снимок.\n\nMEMORY path=memory/chatgpt-bridge.md "
            f"blob={blob} bytes={len(data)} sections={sections} stale=true content={content}\n",
            encoding="utf-8")
        (self.tmp / "bad.txt").write_text(
            "Снимок.\n\nMEMORY path=memory/chatgpt-bridge.md "
            f"blob=deadbeef bytes={len(data)} sections={sections} stale=false content={content}\n",
            encoding="utf-8")
        (self.tmp / "none.txt").write_text("Ответ без строки доказательств.\n", encoding="utf-8")

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def _code(self, cmd):
        out = subprocess.run(cmd, cwd=str(self.repo), capture_output=True, text=True)
        return out.returncode

    def test_verdicts_agree_on_all_three_arms(self):
        for name, expected in (("ok", 0), ("bad", 1), ("none", 2)):
            answer = self.tmp / f"{name}.txt"
            in_repo = self._code([sys.executable, "scripts/answer_check.py", "--local", ".", str(answer)])
            standalone = self._code([sys.executable, "scripts/judge_standalone.py",
                                     "--snapshot", "memory/chatgpt-bridge.md", "--answer", str(answer)])
            self.assertEqual(in_repo, expected, f"{name}: in-repo judge returned {in_repo}")
            self.assertEqual(standalone, expected, f"{name}: standalone judge returned {standalone}")
