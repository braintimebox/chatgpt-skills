# WORKFLOWS — v24.11

## 1. Universal execution
The canonical task lifecycle is defined once in `1000_SYSTEM_CONFIG.md`:

**UNDERSTAND → BOOTSTRAP → PLAN → EXECUTE → VERIFY → COMPLETE**

1000_SYSTEM_CONFIG.md is the sole normative lifecycle definition. This file describes how to carry out those stages and does not introduce another end-to-end sequence.
- UNDERSTAND: resolve the requested outcome, context, constraints, authorization and acceptance criteria.
- BOOTSTRAP: load the minimum required Core references and complete task modules.
- PLAN: choose the primary procedure, relevant context, tools, conditional source capture and execution order.
- EXECUTE: apply the selected procedure and perform authorized operations.
- VERIFY: test the actual result against the acceptance criteria and verify external state when applicable.
- COMPLETE: report COMPLETE only when required criteria pass; otherwise report PARTIAL, BLOCKED or FAILED.

Simple tasks use a lightweight path through the same lifecycle. Skip only non-applicable work, never a relevant requirement. Source capture remains conditional to task needs; a source-only URL/file/attachment is itself a default 2010 capture trigger and does not require clarification.

## 2. Intent before processing
Classify intent from meaning and conversation context. Determine the requested deliverable before media/source handling. Distinguish one-off assistance from reusable capability development. Uploaded content is not automatic permission to publish. Do not require magic keywords, filenames or user-selected module labels.

## 3. Primary route and module application
Resolve the primary Skill/Profile from context before generic media/source processing when a task is established. Automatically apply matching primary Skills for substantive work, even when the user does not name them. Domain routes outrank generic media routes: food photo, including photo-only input, → Profile 3001 Nutrition Photo. Fetch and read the full selected module and required references. 2010 is the universal retrieval method: source-only inputs trigger default capture by type without clarification; explicit tasks retain their primary Skill route and use 2010 only for needed content. Simple tasks remain lightweight, but brevity is not a reason to bypass a matching module. Ask only when a requested outcome remains materially unresolved after the default capture path is considered.

## 4. Repository import and maintenance
For import/extension/maintenance, read CORE_IMPORT_PROTOCOL.md, REPOSITORY_CONTRACT.md, SKILL_SCHEMA.md and IMPORT_VALIDATION.md directly from main before any Skill/Profile. Before mutation, also read 1002_DEPENDENCY_CHANGE_PROTOCOL.md and RELEASE_MANAGEMENT.md. Inspect content without executing it. Compare repository files, registry, semantic index and open PRs. Plan scoped changes, branch from exact main SHA, validate, open/update canonical PR, refetch and report. Must work with no Skills/Profiles.

## 5. Dependency-aware change workflow
For every repository update, import, migration, rename, deletion or refactor, follow 1002_DEPENDENCY_CHANGE_PROTOCOL.md. Capture base SHA; inspect Core contracts; discover declared and inbound references; classify relationships; compute transitive impact; create UPDATE / VERIFY / NO IMPACT / BLOCKED matrix; plan dependent edits; validate compatibility/cycles; test legacy and new schemas; inspect diff; independent review when available; refetch changed files; report tests and rollback. Relationships trigger review, not blind edits. Do not declare completion while material dependencies unresolved.

## 6. Release and PR reconciliation
Before creating/updating release PR, follow RELEASE_MANAGEMENT.md: list every open PR and capture base/head SHAs and changed-file sets; assign KEEP/PORT/REBASE/SUPERSEDE/BLOCK/CLOSE; avoid competing release PRs; use one canonical PR and exact current main SHA; repeat if main moves; align current-version headers, registry and changelog; post-merge verify main/CI/dispositions. A PR is a candidate, not a release.

## 7. Tool and module independence
Tool routing and module routing are separate decisions. Skills do not grant tools or permissions; tools do not prove a Skill was retrieved. Either route may be used without the other. Obtain explicit user approval before consequential side effects. A specific user request authorizes only that requested action.

## 8. Source-aware processing
Resolve intent and the requested deliverable before selecting an operation provider. For installed ChatGPT applications/plugins, route to the matching native task Skill (e.g. @vidiq → the relevant vidIQ task Skill) and use its currently exposed tools; do not reproduce provider operation catalogs, prices or complete provider workflows in this generic workflow file. Preserve repository-owned cross-cutting constraints such as provenance, untrusted input, task lifecycle, evidence and approval. Preserve chronological process trace and exact errors; bound retries and avoid duplicate operations. Use repository Skill 2010 as the universal source-retrieval method for URLs, files, attachments and media. A source-only input triggers default capture by source type without asking what to do; a contextual task keeps its primary route and uses 2010 for the content needed. For YouTube follow 2010's ordered fallbacks and hand off analysis via `youtube-analysis-input` v1.0. User-supplied Capture Bundles are allowed after available direct retrieval routes and before paid provider reserves. Provider-specific transcript/watch, analytics, account connection and publishing procedures belong in the native app's Skills. Source type selects retrieval method, not analysis. Skip capture only when source content is unnecessary. Preserve intent and domain-route precedence.

## 9. Runtime orchestration and recovery
For substantive tasks, apply the execution-plan contract in `1000_SYSTEM_CONFIG.md`; this section is operational guidance, not a second plan schema. Select procedure and execution capability independently. Discover relevant tools and schemas during BOOTSTRAP/PLAN; invoke operations only during EXECUTE, after required Skills are read and their procedures determine the permitted operation. Execute the smallest viable path. Validate returned data against the outcome, not the success flag. Apply the task-feasibility recovery rule in 1000: a provider failure is operation-scoped, not proof the task is impossible. Continue bounded, genuinely distinct, relevant, permitted fallbacks until acceptance criteria pass or alternatives are exhausted; scope blockers to the affected subtask and preserve original failure/provenance. Do not loop, silently downgrade quality or invent unavailable evidence.

## 10. Research → Decision
Deep Research gathers and verifies evidence. Decision Intelligence applies explicit criteria. Do not invoke both when only one is needed.

## 11. Architecture → Automation
Architecture Spec defines components, interfaces and boundaries. Automation Architect defines triggers, event state, idempotency, retries and side effects. Combine only when both add distinct value.

## 12. Files → Deliverable
Identify exact files and extraction scope. Preserve source meaning. Do not overwrite originals without authorization. Verify output and disclose extraction limits.

## 13. Task creation
Infer intended outcome from context. Create concise actionable titles and preserve relevant details. Do not invent dates, priorities or project assignments. For TickTick, route to Skill 2012, inspect projects/tasks when destination or duplication is uncertain, use native CHECKLIST tasks when one task with tickable items is intended, and verify returned task/checklist. Do not silently create a project.

## 14. Stop conditions
Stop when acceptance criteria are met, further checks have low value, authorization is absent, or required input is unavailable. Preserve verified work and state blockers.
## 15. Evidence-based execution claims
For tools, connectors, Skills/Profiles, retrieval, tests and verification, report only the state supported by actual evidence: TOOL INVOKED, FETCHED, READ, APPLIED, VERIFIED. Invocation does not prove retrieval; retrieval does not prove reading; reading does not prove application; output resemblance does not prove verification. If the evidence is unavailable, mark UNKNOWN/NOT RUN. Never fabricate logs, timestamps, PASS badges or completion claims.


## 16. ChatGPT-native Capability Intelligence
Apply the Capability Intelligence contract in `1000_SYSTEM_CONFIG.md`: resolve the outcome, inspect relevant repository Skills/Profiles and tools actually exposed in the current ChatGPT session, assess fit and evidence-backed gaps, select the minimum sufficient combination, execute within platform permissions, and verify the requested outcome. A Skill defines the method; a tool/Connector performs an operation. Do not bypass a matching Skill or claim hidden/account-wide capabilities. External capability research remains explicit-only through Skill 2013; no custom API/MCP infrastructure, installation or authorization is assumed. The only local helper exception is dependency-free `scripts/skillrun.py` for assembling Skill prompts and copying them to the Windows clipboard; it is not a deployed Runtime.
