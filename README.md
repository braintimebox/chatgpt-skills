# ChatGPT Skills Library v23.10

A GitHub-backed assistant runtime with a capability-aware Core and optional Skills/Profiles.

## Runtime entry points
- `CHATGPT_CUSTOM_INSTRUCTIONS.md`: compact global bootstrap for ChatGPT Custom Instructions.
- `1000_SYSTEM_CONFIG.md`: full Core, intent recognition, tool architecture and orchestration.
- `GITHUB_RUNTIME.md`: bootstrap retrieval, import, security and maintenance contract.
- `CORE_IMPORT_PROTOCOL.md`: independent semantic import and repository-change protocol.
- `runtime/`: Python capability inventory, Skill catalog, deterministic router, orchestration and optional OpenAI/MCP adapters.
- `requirements-runtime.txt`: optional dependencies for live provider adapters.
- `scripts/skill_import_manager.py`: safe, non-executing intake audit for text files and ZIP packages.
- `00_LINKS.md`: semantic route map for optional modules.

## Architecture
Every task follows one Core lifecycle: UNDERSTAND → BOOTSTRAP → PLAN → EXECUTE → VERIFY → COMPLETE. 1000_SYSTEM_CONFIG.md is its single normative definition. The Python runtime adds a capability-aware sub-pipeline: intent → inventory → bounded BM25 retrieval → optional embedding reranking → plan → gap analysis → policy gate → context load → execution → verification. The cached catalog supports folder Skills and flat repository Markdown Skills/Profiles. Tool capabilities are inferred conservatively from names, descriptions and JSON Schemas; planner context is bounded by BM25 retrieval, with optional embedding reranking and cached vectors; inference is a candidate, not permission or proof. Provider self-reported verification is ignored; only trusted operator evidence can independently verify a capability. Explicit-only modules stay out of ordinary routing; external Capability Expansion runs only on explicit request. Full selected modules are loaded before application. Missing independent verification evidence means PARTIAL, not COMPLETE. Ordinary ChatGPT messages are not intercepted by repository code; guaranteed routing needs a deployed application/API entrypoint.

## Optional live adapters
Install `requirements-runtime.txt` in a controlled environment. Configure `OpenAIResponsesPlanner` and `OpenAIResponsesExecutor` with an OpenAI async client, and `MCPToolProvider` with authorized MCP server configurations. The executor requires an application-owned independent verifier for COMPLETE. Never commit credentials. MCP auth/custom transports can be injected through `client_factory`.

## Development and validation
- `python -m unittest discover -s tests -v`: local regression suite.
- `python -m compileall -q runtime tests`: syntax check.
- `scripts/validate_library.py`: registry, references and release integrity.
- `.github/workflows/ci.yml`: primary CI on pull requests and release-branch pushes.
- `.devcontainer/devcontainer.json`: Codespaces-compatible Python 3.12 environment.

GitHub Actions and Codespaces are the initial development infrastructure. CircleCI and Cloudflare are deferred until a concrete need justifies the added complexity or cost.

## Import intake and security
Run `python scripts/skill_import_manager.py <package.zip>` to inspect archive paths, limits, file hashes and readable text metadata without extracting files or executing imported content. Imported material and tool outputs are untrusted. Core/security/permission changes require human review. The intake auditor does not grant trust or repository write authority.

## Version
The canonical released runtime is defined by `MODULE_REGISTRY.json.runtime_version` on `main`. A branch or PR is a candidate, not a release.
