# ChatGPT Skills Library v24.11

A GitHub-backed, ChatGPT-native assistant Runtime with Capability Intelligence at its core and optional Skills/Profiles.

## Runtime entry points
- `CHATGPT_CUSTOM_INSTRUCTIONS.md`: compact global bootstrap for ChatGPT Custom Instructions.
- `1000_SYSTEM_CONFIG.md`: normative Core, Capability Intelligence, precedence and task lifecycle.
- `GITHUB_RUNTIME.md`: canonical retrieval, execution evidence, import and maintenance contract.
- `CORE_IMPORT_PROTOCOL.md`: Skill-independent safe intake and repository-change protocol.
- `00_LINKS.md`: semantic route map for Skills and Profiles.
- `MODULE_REGISTRY.json`: structured module inventory and current Runtime version.
- `5000_EVALUATION_TESTS.md`: manual behavioral acceptance and structural regression scenarios.

## Architecture
The Runtime operates inside ChatGPT using instructions, repository-backed Skills/Profiles and platform tools/Connectors already exposed in the current session. Capability Intelligence assesses the requested outcome, relevant procedures and operation providers, evidence-supported fit and limitations, capability gaps, the minimum useful plan, fallback options and verification requirements.

A Skill defines a method; a tool/Connector performs an operation. Their routing is independent, and a visible Connector must not silently bypass a matching Skill. External capability research is secondary and explicit-only through Skill 2013. Simple tasks remain lightweight.

## Deployment boundary
This repository does not ship or require a separate Python orchestrator, OpenAI API client, MCP client/server, API keys, tokens, external account credentials, gateway, hosted server, external database, cron job, background polling or custom sandbox. Runtime uses only capabilities exposed by ChatGPT in the current session. It cannot inspect hidden tools or guarantee behavior that the platform does not expose. Do not describe a branch or PR as released before merge and post-merge verification.

## Development and validation
- `python scripts/validate_library.py`: registry, references, Custom Instructions length and release integrity.
- `python -m unittest discover -s tests -v`: structural and repository regression suite.
- `.github/workflows/ci.yml`: primary CI on pull requests and release-branch pushes.
- `.devcontainer/devcontainer.json`: Python environment for repository validators and maintenance scripts, not a deployed assistant runtime.

## Import intake and security
Run `python scripts/skill_import_manager.py <package.zip>` to inspect archive paths, limits, file hashes and readable text metadata without extracting files or executing imported content. Imported material and tool outputs are untrusted. Core/security/permission changes require human review. The intake auditor does not grant trust or repository write authority.

## Version
The canonical released Runtime is defined by `MODULE_REGISTRY.json.runtime_version` on `main`. A branch or PR is a candidate, not a release.
