# ChatGPT Skills Library v25.0

A GitHub-backed, ChatGPT-native Runtime with one Core Contract and optional specialized modules.

[00 System](00_LINKS.md#00-system) · [20 Skills](00_LINKS.md#20-skills) · [30 Profiles](00_LINKS.md#30-profiles)

[Changelog][changes] · [History][history] · [Roadmap](#roadmap)

## Architecture

- CHATGPT_CUSTOM_INSTRUCTIONS.md is the compact entry point. Replace {SHA} with the reviewed 40-character Git commit before installation. Verify the resulting hash and length in an isolated project. Never install an unresolved placeholder.
- 1000_SYSTEM_CONFIG.md is the sole normative Runtime Contract.
- 00_LINKS.md displays the route map generated from MODULE_REGISTRY.json. Edit routes there, then run python scripts/validate_library.py --render-routes and review the diff.
- MODULE_REGISTRY.json contains structured module metadata and dependency declarations.
- Skills define procedures; Profiles add context; References supply information; Workflows compose procedures; Tool Adapters describe exposed operations.
- Core Runtime owns context, task decomposition, recovery, verification and task outcomes.

## Improvement history

The optional maintenance record docs/SYSTEM_HISTORY.md tracks goals, past results, explanations, pending implementation and acceptance checks for Content Capture, NEWS and CORE loading. See CORE §4 for maintenance rules.

## Initial release scope

The v25.0 repository release targets Core loading and routing, ordinary webpages, supported user-supplied files and supported YouTube video/Shorts routes. Each claim depends on the corresponding live check in ordinary ChatGPT against the exact review revision. A route or connector being listed is not a promise that it can retrieve a given source.

**Not supported in this release: automatic capture from X post URLs or YouTube Community post URLs.** The current routing and honest failure handling remain in place, but neither counts as support for URL-only capture. User-supplied text or screenshots can still be handled as supplied material, not as verified live capture. This scope does not relax access rules, cost limits, human review or post-merge verification.

## Two separate processes

User tasks follow the single Runtime lifecycle defined in 1000_SYSTEM_CONFIG.md. Repository changes follow the separate eight-stage development process in 1002_DEPENDENCY_CHANGE_PROTOCOL.md. They are not interchangeable.

## Platform boundary

This project does not ship or require a deployed orchestrator, custom API/MCP client, credentials, server, database, scheduler or background service. The Runtime operates through instructions and tools/Connectors exposed by ChatGPT in the current session. Instruction-level rules cannot guarantee durable state or technical transition enforcement.

NEWS replay is an offline engineering test with optional local SQLite storage. It is not a deployed service. The sole approved local runtime helper is scripts/skillrun.py, a dependency-free Windows utility for building a Skill-bound prompt and copying Unicode text to the clipboard. Its checker validates structure only; it does not prove that the audit was meaningfully performed or that its findings are correct.

## Validation

- python scripts/validate_library.py
- python -m unittest discover -s tests -v
- .github/workflows/ci.yml

CI validates repository structure and deterministic tests. It cannot prove live ChatGPT routing, module application or real-chat adherence. A branch or PR is a candidate, not a released Runtime.

## Maintenance and deployment

- Consult the architecture rationale in docs/ARCHITECTURE_REMINDER.md before changing routing or tool boundaries. See the [glossary](6000_GLOSSARY_COMPATIBILITY.md) for compatibility and evidence terms.
- Library CI runs on pull requests to main, pushes to main, `patch/**` and `release/**`, a weekly schedule and manual dispatch. Dependabot proposes weekly Actions updates. Review changes and keep actions pinned. CI uses read-only repository access.
- Follow [release management](RELEASE_MANAGEMENT.md) for approvals, verification and rollback. Merging does not update installed ChatGPT instructions. Even module-only changes require a new reviewed commit SHA in the deployment copy. Verify it in isolation, retain the previous copy and confirm the installed SHA after an approved UI update.

## ROADMAP

[Changelog][changes] records shipped changes. [History][history] records observations and causes. This section owns priorities and acceptance gates. A track’s Next field describes its immediate experiment.

| Priority | Track and evidence | Remaining work |
|---|---|---|
| P0 | [CORE loading][load] · LOAD-02 | Verify complete reads in five consecutive fresh chats at one installed SHA. |
| P0 | [Content Capture][capture] · CAPTURE-02, CAPTURE-03 | Verify actual speech coverage and Short visuals under the approved budget. |
| P1 | [NEWS][news] · NEWS-07, NEWS-08 | Test real source coverage, relevance and receipt reconciliation before enabling delivery. |

[changes]: 9000_CHANGELOG.md
[history]: docs/SYSTEM_HISTORY.md
[load]: docs/SYSTEM_HISTORY.md#core-loading
[capture]: docs/SYSTEM_HISTORY.md#content-capture
[news]: docs/SYSTEM_HISTORY.md#news

### Release gates

| ID | Stage | Exit evidence |
|---|---|---|
| A | Baseline measured, acceptance failed | 41 observed runs on CORE 3.2.3. Community capture failed all six attempts. Full loading evidence unavailable. |
| B | Repository consolidation merged in #40 | Check consumers and rollback for every retirement. Preserve history, all 23 module paths and negative tests. Validate the generated route map against the registry. |
| C | Runtime migration pending | One pinned installation within 1500 characters. Resolve video and workflow precedence, permissions, fallback and loading evidence. Verify external consumers before removal. |
| D | Verification pending | Review pending changes by defect. Require clean CI, independent review, matched live trials (30/30, 6/6, 5/5), no critical failures or unexplained regressions. |
| E | Installed release verification pending | Verify rollback in isolation, record approval, version and SHA, then verify the installed release. |
