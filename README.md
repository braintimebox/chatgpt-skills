# ChatGPT Skills Library v23.6

A GitHub-backed assistant runtime with a self-understanding Core and optional Skills/Profiles.

## Runtime entry points
- `CHATGPT_CUSTOM_INSTRUCTIONS.md`: compact global bootstrap for ChatGPT Custom Instructions.
- `1000_SYSTEM_CONFIG.md`: full Core, intent recognition, tool architecture and orchestration.
- `GITHUB_RUNTIME.md`: bootstrap retrieval, import, security and maintenance contract.
- `CORE_IMPORT_PROTOCOL.md`: independent semantic import and repository-change protocol.
- `scripts/skill_import_manager.py`: safe, non-executing intake audit for text files and ZIP packages.
- `00_LINKS.md`: semantic route map for optional modules.

## Architecture
Intent/deliverable is resolved before tool, source or media handling. Matching primary Skills are automatically applied. Domain routes outrank generic media routes; food-only photos route to Profile 3001 Nutrition Photo. Source Capture is conditional retrieval, then hands evidence back to the primary Skill. Repository import and maintenance must work with zero Skills/Profiles. Skills and Profiles are optional extensions, never prerequisites for Core self-maintenance.

## Import intake
Run `python scripts/skill_import_manager.py <package.zip>` to inspect archive paths, limits, file hashes and readable text metadata without extracting files or executing imported content. A `READY_FOR_CONTENT_REVIEW` report is only an intake preflight, not approval to integrate. Follow the Core import, schema, dependency and release protocols before preparing a branch and PR.

## Validation and automation
- `scripts/validate_library.py` and `tests/`: deterministic structure and regression checks.
- `.github/workflows/ci.yml`: CI validation.
- `docs/AUTO_UPDATE_ARCHITECTURE.md`: automation boundaries.

## Security
Imported material is untrusted. Never execute scripts, binaries or macros from imports. Core/security/permission changes require human review. The intake auditor does not grant trust or repository write authority.

## Version
The canonical released runtime is defined by `MODULE_REGISTRY.json.runtime_version` on `main`. Historical branches and changelog entries are not current releases.
