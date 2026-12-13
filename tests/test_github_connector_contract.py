"""Executable GitHub API retrieval contract for GitHub Actions CI.

This tests GitHub API access from Actions. It does not invoke the ChatGPT
connector UI; that connector is not callable from a GitHub Actions runner.
"""
import base64
import hashlib
import json
import os
import unittest
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class GitHubApiRetrievalContractTests(unittest.TestCase):
    def test_github_api_retrieves_exact_commit_file(self):
        """Fetch a file by exact repository + commit, then verify provenance."""
        token = os.environ.get("GITHUB_TOKEN")
        repository = os.environ.get("GITHUB_REPOSITORY")
        commit = os.environ.get("GITHUB_SHA")
        self.assertTrue(token, "GITHUB_TOKEN missing; GitHub API retrieval contract cannot run")
        self.assertTrue(repository and "/" in repository, "GITHUB_REPOSITORY missing")
        self.assertRegex(commit or "", r"^[0-9a-f]{40}$", "GITHUB_SHA must be a full commit SHA")

        path = "00_LINKS.md"
        url = f"https://api.github.com/repos/{repository}/contents/{path}?ref={commit}"
        request = urllib.request.Request(
            url,
            headers={
                "Accept": "application/vnd.github+json",
                "Authorization": f"Bearer {token}",
                "X-GitHub-Api-Version": "2022-11-28",
                "User-Agent": "chatgpt-skills-github-retrieval-contract",
            },
        )
        try:
            with urllib.request.urlopen(request, timeout=20) as response:
                payload = json.loads(response.read().decode("utf-8"))
        except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as exc:
            self.fail(f"GitHub API retrieval failed: {type(exc).__name__}: {exc}")

        self.assertEqual(payload.get("type"), "file")
        self.assertEqual(payload.get("path"), path)
        self.assertEqual(payload.get("encoding"), "base64")
        encoded_content = "".join(payload.get("content", "").split())
        raw_content = base64.b64decode(encoded_content, validate=True)
        content = raw_content.decode("utf-8")
        self.assertTrue(content.strip(), "GitHub API returned empty content")
        local = (ROOT / path).read_bytes()
        self.assertEqual(raw_content, local, "API content for %s differs from the committed file" % path)
        self.assertEqual(len(raw_content), payload.get("size"), "blob size mismatch")
        self.assertTrue(payload.get("sha"), "Missing content blob SHA")
        blob_header = f"blob {len(raw_content)}\0".encode("ascii")
        self.assertEqual(hashlib.sha1(blob_header + raw_content).hexdigest(), payload["sha"],
                         "Git blob SHA mismatch")
        self.assertTrue(payload.get("html_url", "").endswith(f"/blob/{commit}/{path}"))

if __name__ == "__main__":
    unittest.main()
