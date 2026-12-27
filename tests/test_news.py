import json
import unittest
from scripts.news_replay import observe


class NewsReplayTests(unittest.TestCase):
    def setUp(self):
        self.base = {"github": {"repo/v1": "a"}, "web": {"page": "1"}}

    def test_loss_replay_recovery(self):
        update = {"github": {"repo/v2": "b"}, "web": None}
        state, changes, gaps = observe(self.base, update)
        self.assertEqual(changes, [("github", "repo/v2", "b")])
        self.assertEqual(gaps, ["web"])
        self.assertEqual(state["web"], {"page": "1"})
        self.assertEqual(state["github"]["repo/v1"], "a")
        self.assertNotIn("repo/v2", self.base["github"])
        restored = json.loads(json.dumps(state))
        self.assertEqual(observe(restored, update), (state, [], ["web"]))
        self.assertEqual(observe(state, self.base), (state, [], []))

    def test_partial_or_omitted_source_and_empty_window(self):
        for bad in (None, {"ok": "2", "bad": ""}, [], {" ": "1"}):
            self.assertEqual(observe(self.base, {"web": bad}),
                             (self.base, [], ["github", "web"]))
        self.assertEqual(observe(self.base, {"web": {}, "github": {}}),
                         (self.base, [], []))

    def test_initial_seed_and_revision(self):
        self.assertEqual(observe({}, self.base), (self.base, [], []))
        state, changes, _ = observe(self.base, {"web": {"page": "2"}})
        self.assertEqual(changes, [("web", "page", "2")])
        self.assertEqual(observe(state, {"web": {"page": "2"}})[1], [])
