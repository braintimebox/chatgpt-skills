# CHANGELOG — v18

## v18 — Restore the Universal Core; modularize execution
- Restores the v8.9 architecture: stable Core, fixed Core tool families, dynamic tool discovery and explicit orchestration.
- Separates Tool Router from Skills/Profile Router; neither replaces or controls the other.
- Retains GitHub as mandatory source of truth for every applied Skill/Profile.
- Clarifies that GitHub retrieval failure blocks module claims, not safe ordinary Core assistance.
- Unifies semantic Skills/Profile routing and removes contradictory opt-in-only routing from the reference router.
- Expands Response Design Skill for readability, hierarchy, tables, checklists, visual structure and reusable artifacts.
- Adds GitHub Actions CI, structural regression checks, weekly integrity validation and Dependabot updates for workflow dependencies.
- Documents GitHub Agentic Workflows as the next layer for autonomous semantic maintenance, PR review and CI-failure triage.
- Adds ChatGPT Personalization Skill to map natural-language requests to actual account controls, clarify unsupported direct changes and distinguish native Skills availability from the GitHub module workaround.
- Adds task-quality rules: recipe shopping lists derived from ingredients, no invented dates/priorities, duplicate checks and post-save verification.
- Updates runtime, routing, workflows, tests, compatibility and README to v18.
- Removes deprecated Project Instructions file; global Custom Instructions are the runtime entry point.

## Preserved
Existing specialist Skills and Profiles retain their IDs and content unless specifically revised. Historical release notes remain for traceability.

## Acceptance status
Repository edits are verified on the v18-runtime-rebuild branch. Custom Instructions must be pasted manually into ChatGPT settings; GitHub cannot update the UI. Behavior tests in the target ChatGPT runtime remain required.