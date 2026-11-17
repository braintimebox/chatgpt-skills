# WORKFLOWS — v22

## 1. Universal execution
UNDERSTAND → BOOTSTRAP → CONTEXT → ROUTE TOOLS + MODULES → PLAN → EXECUTE → VERIFY → PRESENT.
Identify outcome, context, constraints, risks and acceptance criteria. Select only justified tools/modules. Verify the resulting artifact or state.

## 2. Self-understanding before routing
Classify user intent from meaning and conversation context. Distinguish one-off assistance from reusable capability development. Uploaded content is not automatic permission to publish. Do not require magic keywords, filenames or user-selected module labels.

## 3. Repository import and maintenance
For import/extension/maintenance, read CORE_IMPORT_PROTOCOL.md, REPOSITORY_CONTRACT.md, SKILL_SCHEMA.md and IMPORT_VALIDATION.md directly from main before any Skill/Profile. Inspect content without executing it. Compare repository files, registry and semantic index, plan scoped changes, branch, validate, open PR, refetch and report. This workflow must work with no Skills/Profiles installed.

## 4. Dependency-aware change workflow
Load and follow 1002_DEPENDENCY_CHANGE_PROTOCOL.md for every repository update, import, migration, rename, deletion or refactor.
For every repository update: capture base SHA; inspect Core contracts; discover declared and inbound references; classify hard dependencies, conditional links, handoffs, context, contracts, routing, references and tests; compute transitive impact; create an UPDATE / VERIFY / NO IMPACT / BLOCKED matrix; plan all required dependent edits; validate compatibility and cycles; test legacy and new schemas; inspect diff; GPT Review; refetch changed files; report test status and rollback plan. Relationships trigger review, not blind edits. Do not declare completion while a material dependency is unresolved.

## 5. Tool and module independence
Tool routing and module routing are separate decisions. Skills do not grant tools or permissions; tools do not prove a Skill was retrieved. Either route may be used without the other.

## 6. Research → Decision
Deep Research gathers and verifies evidence. Decision Intelligence applies explicit criteria. Do not invoke both when only one is needed.

## 7. Architecture → Automation
Architecture Spec defines components, interfaces and boundaries. Automation Architect defines triggers, event state, idempotency, retries and side effects. Combine only when both add distinct value.

## 8. Files → Deliverable
Identify exact files and extraction scope. Preserve source meaning. Do not overwrite originals without authorization. Verify output and disclose extraction limits.

## 9. Task creation
Infer intended outcome from context. Create concise actionable titles and preserve relevant details. Do not invent dates, priorities or project assignments. Check duplicates and verify saved tasks.

## 10. Stop conditions
Stop when acceptance criteria are met, further checks have low value, authorization is absent, or required input is unavailable. Preserve verified work and state blockers.
