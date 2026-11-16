# CHANGELOG — v21\n\n## v21 — Unified Source Capture\n- Adds 2010 Source Capture as a semantic Skill route for links, media, documents and images.\n- Makes ChatGPT-side extraction with currently available tools the default; Hermes Capture Bundle is an optional fallback/parallel path, not a prerequisite.\n- Aligns YouTube Intelligence and File/Data Auditor with the shared capture workflow.\n- Standardizes one Capture Card output regardless of extraction path.\n- Separates extraction status/coverage from content quality; flags incomplete PDF tables, OCR/ASR uncertainty and unavailable remote media.\n- Adds source-capture regression scenarios.\n- Leaves Custom Instructions and the V20 Core bootstrap/security model unchanged.\n\n## v20 — Self-Understanding Bootstrap

## v20 — Self-Understanding Bootstrap
- Adds Core-level intent recognition before tool and Skill/Profile routing.
- Adds a Skill-independent Core Import Protocol for archives, documents and natural-language capability requests.
- Adds repository contract, module schema, import validation and clean-room acceptance scenarios.
- Adds MODULE_REGISTRY.json as structured module inventory alongside the semantic 00_LINKS.md route map.
- Makes zero-Skill/zero-Profile operation an explicit invariant and release gate.
- Requires safe archive inspection, no execution of imported code, isolated branches, PR review and post-write refetch verification.
- Adds a Core-only validator mode and automated regression test that removes all Skill/Profile modules from a temporary fixture.
- Strengthens GitHub Actions CI triggers and runs the Core independence regression with the standard test suite.

## Acceptance status
V20 changes are staged on branch v20-self-understanding-bootstrap in PR #3. The deterministic zero-extension fixture test is now part of the test suite but has not yet been confirmed by a GitHub Actions run. Full behavioral import acceptance (real ZIP ingestion and semantic decision quality) still requires a live ChatGPT test. Custom Instructions must be pasted manually into ChatGPT Settings → Personalization.
