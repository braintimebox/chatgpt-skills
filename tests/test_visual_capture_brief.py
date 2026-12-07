from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


class VisualKnowledgeBriefCaptureTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.design = (ROOT / "2008_SKILL_RESPONSE_DESIGN.md").read_text(encoding="utf-8")
        cls.capture = (ROOT / "2010_SKILL_SOURCE_CAPTURE.md").read_text(encoding="utf-8")
        cls.youtube = (ROOT / "2003_SKILL_YOUTUBE_INTELLIGENCE.md").read_text(encoding="utf-8")
        cls.routes = (ROOT / "00_LINKS.md").read_text(encoding="utf-8")

    def test_visual_brief_covers_all_four_requested_source_families(self):
        for source_type in ("WWW/web pages", "X.com posts and threads", "YouTube video notes", "YouTube Community posts"):
            with self.subTest(source_type=source_type):
                self.assertIn(source_type, self.design)
        self.assertIn("Visual Knowledge Brief presentation", self.routes)

    def test_x_capture_preserves_thread_and_media_scope(self):
        self.assertIn("X.com posts and threads", self.capture)
        self.assertIn("author/handle", self.capture)
        self.assertIn("quoted-post/reply context", self.capture)
        self.assertIn("engagement metrics as time-sensitive observations", self.capture)
        self.assertIn("CONTENT_PARTIAL", self.capture)

    def test_youtube_video_notes_keep_the_configured_capture_route_and_detail(self):
        self.assertIn("A standalone YouTube URL", self.capture)
        self.assertIn("active configured Lecture Notes/transcript path", self.capture)
        self.assertIn("transcript-only or full verbatim output", self.capture)
        self.assertIn("preserving the lecture's substantive detail", self.youtube)

    def test_community_posts_keep_the_media_inspection_handoff(self):
        self.assertIn("youtube-community-input", self.capture)
        self.assertIn("every attached image/video", self.capture)
        self.assertIn("Community post briefs", self.youtube)

    def test_brief_is_presentation_not_unrequested_fact_checking(self):
        self.assertIn("does not silently add independent fact-checking", self.design)
        self.assertIn("canonical source link and capture/coverage note", self.design)
        self.assertIn("Do not add independent fact-checking", self.capture)
        self.assertIn("Never fabricate missing text, numbers, citations, image content or causal explanations", self.design)

    def test_explicit_full_transcript_or_verbatim_requests_are_not_compressed(self):
        self.assertIn("do not compress it into a brief", self.design)
        self.assertIn("transcript-only or full verbatim output", self.capture)


if __name__ == "__main__":
    unittest.main()
