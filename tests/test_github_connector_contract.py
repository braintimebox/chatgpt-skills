"""Executable @GitHub retrieval contract for GitHub Actions CI.

This tests GitHub API access from Actions. It does not invoke the ChatGPT
connector UI; that connector is not callable from a GitHub Actions runner.
"""
import base64
import json
import os
import unittest
import urllib.error
import urllib.request


class GitHubConnectorContractTests(unittest.TestCase):
    def test_github_connector_retrieves_exact_commit_file(self):
        """@GitHub: fetch a file by exact repo + commit, then verify provenance."""
        token = os.environ.get("GITHUB_TOKEN")
        repository = os.environ.get("GITHUB_REPOSITORY")
        commit = os.environ.get("GITHUB_SHA")
        if not token:
            self.skipTest("GITHUB_TOKEN unavailable; API retrieval contract is NOT RUN")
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
            self.fail(f"@GitHub API retrieval failed: {type(exc).__name__}: {exc}")

        self.assertEqual(payload.get("type"), "file")
        self.assertEqual(payload.get("path"), path)
        self.assertEqual(payload.get("encoding"), "base64")
        encoded_content = "".join(payload.get("content", "").split())
        content = base64.b64decode(encoded_content, validate=True).decode("utf-8")
        self.assertTrue(content.strip(), "@GitHub returned empty content")
        self.assertIn("semantic", content.lower())
        self.assertTrue(payload.get("sha"), "Missing content blob SHA")
        self.assertTrue(payload.get("html_url", "").endswith(f"/blob/{commit}/{path}"))

if __name__ == "__main__":
    unittest.main()
