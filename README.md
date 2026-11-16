# ChatGPT Skills Library v18

A GitHub-backed library of task Skills and Profiles extending a stable universal Core without replacing its tool architecture.

## Runtime entry points
- CHATGPT_CUSTOM_INSTRUCTIONS.md: compact global runtime for Settings → Personalization → Custom Instructions.
- 1000_SYSTEM_CONFIG.md: full Core, Tool Architecture, module routing and orchestration.
- GITHUB_RUNTIME.md: retrieval, freshness, security and maintenance contract.
- 00_LINKS.md: canonical module index and semantic routing map.

## Library
- 2000_*.md: task Skills, including ChatGPT Personalization.
- 3000_*.md: Profiles.
- 4000_WORKFLOWS.md: reusable execution patterns.
- 5000_EVALUATION_TESTS.md: regression tests.
- 6000_GLOSSARY_COMPATIBILITY.md: terminology and platform boundaries.
- 9000_CHANGELOG.md: release history.

## Automation
- .github/workflows/ci.yml: pull-request/push validation and weekly integrity checks.
- .github/dependabot.yml: weekly GitHub Actions dependency update PRs.
- docs/AUTO_UPDATE_ARCHITECTURE.md: automation boundaries and update design.

## Operating model
Global Core governs every task. Tool routing and Skill/Profile routing are independent. A module is applied only after its complete GitHub file and required references have been retrieved and read. A filename, index entry, memory summary or search excerpt is not evidence of module execution.

## Version
v18 restores the v8.9 fixed-Core/dynamic-extension architecture, integrates GitHub-backed Skills and Profiles, and adds explicit task-quality and response-design standards.