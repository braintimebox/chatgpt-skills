# V24.12 Repository Contract

## Authority and layers
- Core bootstrap files define how the repository is understood and changed.
- Tool routing and module routing are independent.
- Skills and Profiles are optional extensions.
- The registry is machine-readable metadata; 00_LINKS.md is the human-readable semantic route map generated from Registry routes.
- GitHub main is canonical. Branches and pull requests stage changes.
- RELEASE_MANAGEMENT.md defines release ownership, PR reconciliation and post-merge closure.
- docs/ARCHITECTURE_REMINDER.md preserves design rationale for maintainers; it is consulted for relevant changes but is not Runtime policy, a Skill or a task lifecycle.

## Required invariants
1. Core import and maintenance work with zero Skills/Profiles.
2. Every module has one stable unique numeric ID and one canonical path.
3. Every active module is indexed and registered; every index/registry entry resolves to a file.
4. Hard dependencies are explicit, resolvable and acyclic; non-hard relationships are typed and traceable. Every change includes inbound-reference and transitive impact analysis.
5. No imported script or binary is executed as part of ingestion.
6. Changes are scoped, reviewable and verifiable.
7. Runtime text remains within the user's applicable Custom Instructions limit.
8. Every changed dependency/consumer receives UPDATE, VERIFY, NO IMPACT or BLOCKED disposition; no known affected consumer may be silently omitted.
9. No undocumented connector access, permission, background execution or platform capability is assumed.
10. MODULE_REGISTRY.json.runtime_version and all current normative release headers agree; historical changelog entries remain historical.
11. Every release PR is based on an exact recorded main SHA and includes a reconciliation of all open PRs.
12. One canonical release PR owns a given runtime release. Competing PRs for the same release must be ported, rebased, superseded or blocked explicitly.
13. Superseded PRs remain traceable to the replacement; no PR is closed before replacement content is checked.
14. Post-merge verification confirms the merge SHA, current main files, CI and remaining open-PR dispositions.
15. 1000_SYSTEM_CONFIG.md is the sole normative user-task lifecycle; other documents may define scoped subprocedures but must not duplicate, reorder or replace it.
16. Task outcomes and module application evidence are separate status systems. Their only authoritative vocabularies are defined in 1000_SYSTEM_CONFIG.md; COMPLETE is a lifecycle stage, not a task outcome.
17. Repository development is a nested procedure inside the outer Runtime chain. Its AUDIT/DESIGN outputs feed PLAN, implementation runs in EXECUTE, validation/review feed VERIFY, and release disposition feeds COMPLETE. It must not create a competing orchestrator.

## Change policy
- Add/update module + registry + semantic index + tests + changelog together.
- Before any update, apply 1002_DEPENDENCY_CHANGE_PROTOCOL.md and RELEASE_MANAGEMENT.md.
- Before changing Skills, Profiles, Global Instructions, Runtime, routing or tool/Connector integration, read docs/ARCHITECTURE_REMINDER.md and preserve or explicitly revise its architectural boundaries.
- Dependency discovery distinguishes hard requirements from conditional handoffs, context links and incidental mentions. A relationship requires review, not automatic rewriting.
- Core, bootstrap, security, permission and routing changes require human review.
- Routine isolated extension changes may be proposed in PR; merging remains governed by repository protection and user authorization.
- Deletion requires checking inbound references and migration impact.
- Preserve provenance when known. Do not invent it.
- Do not write directly to main.

## Layout
- CORE_IMPORT_PROTOCOL.md, REPOSITORY_CONTRACT.md, SKILL_SCHEMA.md, IMPORT_VALIDATION.md, IMPORT_TESTS.md, 1002_DEPENDENCY_CHANGE_PROTOCOL.md, RELEASE_MANAGEMENT.md: Core import, dependency and release-management subsystem.
- MODULE_REGISTRY.json: canonical structured module inventory.
- 1xxx: Core/reference; 2xxx: Skills; 3xxx: Profiles; 4xxx: Workflows; 5xxx: Evaluation; 6xxx: compatibility/reference; 9xxx: changelog.
