"""End-to-end test of the project-memory loop.

The loop is exercised as five executed steps, not described:

    source -> build -> published snapshot -> verify -> route -> answer -> promote -> source

Each step asserts the property that would otherwise be declarative: reproducibility of the
published file, tamper detection in both body and header, computed routing, and refusal of a
promotion that has no human approval behind it.
"""
import json
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import memory_snapshot as ms  # noqa: E402

SLUG = "chatgpt-bridge"
PUBLISHED = ROOT / "memory" / f"{SLUG}.md"


class LoopStepTests(unittest.TestCase):
    def setUp(self):
        self.text = PUBLISHED.read_text(encoding="utf-8")
        self.header, self.body = ms.parse(self.text)

    # step 1: the published file is produced by the generator, not written by hand
    def test_published_snapshot_is_reproducible_from_source(self):
        self.assertEqual(ms.build(SLUG), self.text,
                         "published snapshot differs from its generated form")

    # step 2: integrity covers the body and the header separately
    def test_body_tampering_is_detected(self):
        tampered = self.text.replace("Транспорт знания", "Транспорт знания (edited)")
        report = ms.verify(tampered)
        self.assertTrue(report["problems"])
        self.assertIn("body does not match memory_sha256", " ".join(report["problems"]))

    def test_header_tampering_is_detected(self):
        tampered = self.text.replace(
            f"generated: {self.header['generated']}", "generated: 2030-01-01T00:00:00Z")
        report = ms.verify(tampered)
        self.assertIn("header fields do not match header_sha256", " ".join(report["problems"]),
                      "rejuvenating the header must not pass")

    def test_section_count_must_match_the_body(self):
        tampered = self.text.replace(f"sections: {self.header['sections']}", "sections: 9")
        report = ms.verify(tampered)
        self.assertIn("sections claims 9", " ".join(report["problems"]))

    # step 3: reachability is computed from the index and the registry
    def test_memory_query_routes_to_skill_2014(self):
        index_text = (ROOT / "00_LINKS.md").read_text(encoding="utf-8")
        registry = json.loads((ROOT / "MODULE_REGISTRY.json").read_text(encoding="utf-8"))
        ranked = ms.resolve(index_text, registry, "what do we know about the project memory decisions")
        self.assertTrue(ranked, "no route matched a project-memory query")
        self.assertEqual(ranked[0][1], "2014")

        ranked_code = ms.resolve(index_text, registry, "debug this python traceback")
        self.assertNotEqual(ranked_code[0][1], "2014", "memory Skill must not swallow unrelated queries")

    def test_skill_names_the_snapshot_it_is_read_with(self):
        skill = (ROOT / "2014_SKILL_PROJECT_MEMORY.md").read_text(encoding="utf-8")
        self.assertIn(f"memory/{SLUG}.md", skill)

    # step 4: freshness is data, and it reaches the answer as a disclosure
    def test_staleness_and_pending_notes_reach_the_answer(self):
        generated = datetime.strptime(self.header["generated"], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
        report = ms.verify(self.text, now=generated + timedelta(days=10))
        self.assertTrue(report["stale"])
        self.assertTrue(any("days old" in line for line in ms.risks(report)))

        fresh = ms.verify(self.text, now=datetime(2026, 11, 22, 18, 0, tzinfo=timezone.utc))
        self.assertFalse(fresh["stale"])
        self.assertEqual(ms.risks(fresh), [])

    # step 5: the write path refuses the model and accepts the human
    def test_promotion_without_approval_is_refused(self):
        with self.assertRaises(PermissionError):
            ms.promote(self.text, "the bridge also needs a webhook", approved=False)

    def test_approved_promotion_produces_a_valid_new_snapshot(self):
        now = datetime(2026, 12, 1, 9, 0, tzinfo=timezone.utc)
        updated = ms.promote(self.text, "owner approved the weekly snapshot refresh", approved=True, now=now)

        report = ms.verify(updated, now=now)
        self.assertEqual(report["problems"], [])
        self.assertFalse(report["stale"])
        self.assertEqual(report["age_days"], 0.0)
        self.assertEqual(report["sections"], int(self.header["sections"]),
                         "promotion must append inside an existing section, never invent one")
        _head, new_body = ms.parse(updated)
        self.assertIn("owner approved the weekly snapshot refresh", new_body)
        self.assertIn("## Открытые вопросы", new_body.split("owner approved")[0][-400:] or new_body,
                      "the approved fact must sit under a section heading")
        self.assertNotEqual(ms.parse(updated)[0]["memory_sha256"], self.header["memory_sha256"])

    # the loop closes: the promoted text becomes source, and the source rebuilds to it
    def test_promoted_snapshot_round_trips_through_its_source(self):
        now = datetime(2026, 12, 2, 9, 0, tzinfo=timezone.utc)
        updated = ms.promote(self.text, "round-trip fact", approved=True, now=now)
        header, body = ms.parse(updated)
        meta = {
            "project": header["project"], "slug": header["slug"],
            "generated": header["generated"], "pending_notes": int(header["pending_notes"]),
            "oldest_pending_days": float(header["oldest_pending_days"]), "source": header["source"],
        }
        self.assertEqual(ms.render(meta, body), updated)


if __name__ == "__main__":
    unittest.main()
