# CHANGELOG — v23.1

## v23.1.0 — Release integrity and update governance
- Adds RELEASE_MANAGEMENT.md as a normative Core protocol for repository-wide release integrity, open-PR reconciliation, single release ownership, exact base-SHA handling, version consistency and post-merge closure.
- Extends 1002_DEPENDENCY_CHANGE_PROTOCOL.md to require release preflight and open-PR disposition before repository release changes.
- Aligns current Core, routing, workflow, evaluation and changelog headers with MODULE_REGISTRY.json.runtime_version.
- Adds an evidence-backed task-local Execution Ledger and Completion Gate, porting compatible intent/execution requirements from the stale V21.4.1 PR #7.
- Adds regression scenarios for stale bases, overlapping PRs, supersession, release version drift and post-merge verification.
- Adds CI validation for required Core release protocols and current-version consistency.
- Preserves historical V21/V22 changelog entries, stable module IDs, legacy registry compatibility and the V23.0 TickTick/Codespaces changes.
- Does not close or merge any PR automatically; PR #7 disposition is documented in the release candidate.

## v23.0 — Runtime orchestration and task execution
- Adds Core runtime orchestration for capability discovery, schema inspection, output validation, error classification and bounded fallback across execution environments.
- Adds environment-aware YouTube transcript fallback guidance; separates no-caption, rate-limit, network and runtime failures and preserves provider provenance.
- Adds Skill 2012 TickTick Execution for project/task discovery, native checklist creation, duplicate checks, safe updates and post-write verification.
- Clarifies Skill 2011 → 2012 handoff: cooking owns recipe/inventory math; TickTick owns task API execution. Shopping lists default to one native CHECKLIST task when appropriate.
- Updates semantic routing, compatibility router, workflow and regression tests; preserves existing module IDs and legacy registry fields.

