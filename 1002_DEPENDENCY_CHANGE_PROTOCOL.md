# V24.11 Dependency & Change Impact Protocol

Status: normative Core maintenance protocol. This file is not a Skill and must remain usable when all Skills and Profiles are absent.

## 1. Purpose

Ensure every repository change is complete, compatible, traceable and regression-checked. A component update must trigger discovery and review of all affected consumers and repository surfaces. Release-wide integrity and pull-request lifecycle are governed by RELEASE_MANAGEMENT.md. Before changing Skills, Profiles, Global Instructions, Runtime, routing or tool/Connector integration, read `docs/ARCHITECTURE_REMINDER.md` as maintenance context; it preserves design rationale but is not Runtime policy or a task lifecycle.

## 2. Dependency model

Keep the legacy `dependencies` array as the list of mandatory module-path dependencies. It remains valid and defaults to an empty array.

Optional `relationships` describe non-hard links and use objects:
- `target`: stable module ID or canonical repository path;
- `type`: `handoff`, `conditional`, `context`, `contract`, `routing`, `reference`, or `test`;
- `when`: optional condition for a conditional relationship;
- `contract`: optional interface/contract identifier;
- `version`: optional contract version.

Optional module metadata:
- `module_version`: semantic version for the module; existing modules migrate to `1.0.0` only as a baseline, not as evidence of historical release history;
- `min_runtime_version`: minimum compatible runtime;
- `provides`: capability identifiers;
- `requires_capabilities`: capability identifiers required from other modules/tools.

The registry root may declare `schema_version` and `runtime_version`. Unknown optional fields must be preserved by tooling. Do not infer a hard dependency from a mention, link or handoff.

## 3. Dependency discovery

For every proposed change:
1. Read the Core bootstrap files and this protocol from the target base branch.
2. Inventory the changed component's declared dependencies and relationships.
3. Search the entire repository for inbound references: module IDs, paths, capability IDs, contract IDs, routing entries, workflow references and test IDs.
4. Inspect the semantic index, registry, compatibility map, Core instructions, workflows, validators, tests and changelog.
5. Classify each discovered link as hard dependency, conditional dependency, handoff, context, contract, routing, reference or test coverage.
6. Record provenance and confidence. Textual mention alone is a candidate link, not proof of dependency.
7. Resolve the transitive impact closure. Detect missing targets and cycles among hard dependencies.

## 4. Executable implementation

The repository implementation lives in `scripts/dependency_graph.py`:
- `validate_registry(registry)` validates legacy and v2 registry records, typed relationship targets, conditional predicates, semantic versions, capability providers and hard-dependency cycles.
- `analyze_impact(registry, changed, repository_root)` resolves reverse consumers and transitive impact closure. Textual matches are emitted only as candidate references, never silently promoted to hard dependencies.
- `scripts/validate_library.py` invokes registry validation and release-integrity checks as part of the normal CI gate.
- Unit tests in `tests/test_library.py` exercise legacy compatibility, malformed links, cycles, capability ambiguity, no-impact, multi-hop propagation and version alignment.

The engine reports impact evidence and does not mutate consumer files. UPDATE / VERIFY / NO IMPACT / BLOCKED remains a review decision, not an automatic mass-edit operation.

## 5. Impact analysis and update propagation

Produce a Change Impact Matrix with columns: component, relationship, impact, required action, evidence, status.

Each affected surface receives one disposition:
- UPDATE: its content or metadata must change to remain correct;
- VERIFY: inspect and test, but no edit is needed;
- NO IMPACT: explain why the relationship does not affect it;
- BLOCKED: evidence or permission is missing.

Update all required dependent components in the same branch/PR. Do not update every consumer automatically: update only when its contract, behavior, route, reference or test expectation actually changes. Never silently leave a known affected dependency stale.

## 6. Contracts and compatibility

For every cross-module handoff or shared interface that materially affects behavior, define a stable contract ID and version with:
- producer and consumer;
- required inputs and outputs;
- required/optional fields and allowed values;
- failure and fallback behavior;
- compatibility policy.

A compatible additive change may retain the contract version. A breaking change requires a new contract version, migration notes, consumer updates and regression tests. Avoid speculative contract formalization for incidental references.

## 7. Safe migration

- Preserve stable module IDs and canonical paths.
- Preserve legacy `dependencies` semantics and accept old records with no new fields.
- Add schema fields as optional first; validate legacy and new fixtures.
- Do not fabricate historical module versions. A migration baseline is explicitly labelled as such.
- Do not delete or rename a module until all inbound references and migration paths are resolved.
- Do not auto-upgrade `min_runtime_version` without compatibility evidence.
- Do not mass-edit domain Skills merely to make their metadata look uniform.

## 8. Change execution

1. Capture the exact current `main` SHA and fetch every target file with its blob SHA.
2. Read RELEASE_MANAGEMENT.md and reconcile every open PR before creating or updating a release PR.
3. Build the impact matrix and explicit change plan before writes.
4. Create an isolated branch from the verified base SHA.
5. Apply the smallest coherent set of edits. Update Core, registry, semantic index, compatibility references, tests and changelog where affected.
6. Validate JSON/schema, unique IDs/paths, target resolution, hard-dependency cycles, inbound references, local links, instruction length and release-version consistency.
7. Run targeted tests, then relevant regression and end-to-end tests.
8. Inspect the complete diff; run GPT Review as an independent review pass when available. Do not substitute Codex Review.
9. Refetch every changed file from the branch and compare it with the intended content.
10. Open or update the single canonical release PR with base SHA, open-PR reconciliation, impact matrix, migration notes, tests (PASS/FAIL/NOT RUN), risks and rollback plan.
11. Never merge Core, security, permission, routing or runtime changes without human review.

## 9. Failure, rollback and reporting

- A failed validation blocks release readiness.
- If a test cannot run, mark it NOT RUN; never call it passed.
- If a dependent component cannot be inspected, mark it BLOCKED and explain the exact gap.
- On partial writes, fetch branch state before any retry. Never blindly repeat a mutation.
- Preserve the base commit and changed-file list for rollback. Revert only after checking subsequent commits and dependent changes.
- Report UPDATE, VERIFY, NO IMPACT and BLOCKED dispositions, plus all test outcomes.
- If PR inventory or base-SHA verification is unavailable, do not create a competing release PR; report the blocker.

## 10. Release invariant

A component change is complete only when all identified affected dependencies have an explicit disposition, required updates are included, compatibility and regression checks are reported, and the resulting branch state has been refetched and verified. An unverified dependency means the change is not fully verified.

Release-wide version, PR and post-merge closure requirements are defined by RELEASE_MANAGEMENT.md and are mandatory for every release candidate.
