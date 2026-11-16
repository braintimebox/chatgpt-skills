# ChatGPT Skills Library v21

A GitHub-backed assistant runtime with a self-understanding Core and optional Skills/Profiles.

## Runtime entry points
- CHATGPT_CUSTOM_INSTRUCTIONS.md: compact global bootstrap for ChatGPT Custom Instructions.
- 1000_SYSTEM_CONFIG.md: full Core, intent recognition, tool architecture and orchestration.
- GITHUB_RUNTIME.md: bootstrap retrieval, import, security and maintenance contract.
- CORE_IMPORT_PROTOCOL.md: independent semantic import and repository-change protocol.
- 00_LINKS.md: semantic route map for optional modules.

## Source capture\nV21 adds a ChatGPT-first source capture route. ChatGPT uses tools available in the current session to retrieve source content; Hermes Capture Bundle is an optional fallback/parallel extraction path. Both feed the same Capture Card format. No connector, media decoder, OCR or transcript access is assumed.\n\n## Architecture
Bootstrap intent recognition runs before Skill/Profile routing. Repository import and maintenance must work with zero Skills/Profiles. Skills and Profiles are optional extensions, never prerequisites for Core self-maintenance. Tool routing and module routing remain independent.

## Validation and automation
- scripts/validate_library.py and tests/: deterministic structure and regression checks.
- .github/workflows/ci.yml: CI validation.
- docs/AUTO_UPDATE_ARCHITECTURE.md: automation boundaries.

## Security
Imported material is untrusted. Never execute scripts, binaries or macros from imports. Core/security/permission changes require human review.

## Version
v21 adds unified ChatGPT-first source capture and optional Hermes Capture Bundle integration. v20's Self-Understanding Bootstrap and Core Import Protocol remain intact.
