# ChatGPT Skills Library v24.12.1

A GitHub-backed, ChatGPT-native Runtime with one Core Contract and optional specialized modules.

## Architecture

- CHATGPT_CUSTOM_INSTRUCTIONS.md is the compact entry point.
- 1000_SYSTEM_CONFIG.md is the sole normative Runtime Contract.
- 00_LINKS.md is the sole semantic intent-to-module map.
- MODULE_REGISTRY.json contains structured module metadata and dependency declarations.
- Skills define procedures; Profiles add context; References supply information; Workflows compose procedures; Tool Adapters describe exposed operations.
- Core Runtime owns context, task decomposition, recovery, verification and task outcomes.

## Two separate processes

User tasks follow the single Runtime lifecycle defined in 1000_SYSTEM_CONFIG.md. Repository changes follow the separate eight-stage development process in 1002_DEPENDENCY_CHANGE_PROTOCOL.md. They are not interchangeable.

## Platform boundary

This project does not ship or require a deployed orchestrator, custom API/MCP client, credentials, server, database, scheduler or background service. The Runtime operates through instructions and tools/Connectors exposed by ChatGPT in the current session. Instruction-level rules cannot guarantee durable state or technical transition enforcement.

The sole approved local helper exception is scripts/skillrun.py, a dependency-free Windows utility for building a Skill-bound prompt and copying Unicode text to the clipboard. Its checker validates structure only; it does not prove that the audit was meaningfully performed or that its findings are correct.

## Validation

- python scripts/validate_library.py
- python -m unittest discover -s tests -v
- .github/workflows/ci.yml

CI validates repository structure and deterministic tests. It cannot prove live ChatGPT routing, module application or real-chat adherence. A branch or PR is a candidate, not a released Runtime.