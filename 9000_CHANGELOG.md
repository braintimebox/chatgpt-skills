# CHANGELOG — v10.1

## v10.1 — GitHub-backed Skill Runtime
- Declared `braintimebox/chatgpt-skills` / `main` as the canonical library source.
- Added `GITHUB_RUNTIME.md` with exact retrieval, full-file, freshness, blob-SHA trace, fallback, write authorization and security rules.
- Replaced the v10.0 Project Source-only retrieval instruction with explicit GitHub Connector retrieval using exact paths and full-file fetches.
- Clarified that search excerpts are discovery only, not module retrieval.
- Added explicit failure behavior and a labelled stale-copy fallback.
- Updated routing and regression tests for real GitHub retrieval and changed-file freshness.
- No automatic synchronization of ChatGPT Project Instructions or Project Sources is claimed; UI settings still require manual changes.

## Known platform boundary
Project Instructions can direct ChatGPT to use an available connected GitHub tool, but cannot guarantee connector availability in every chat or automatically synchronize ChatGPT UI settings. The runtime must report retrieval failures honestly.

## Release status
**Implementation committed; behavioral acceptance tests still required in the target ChatGPT Project.**
