# WORKFLOWS — v23.6

## 1. Universal execution
UNDERSTAND → BOOTSTRAP → CONTEXT → ROUTE TOOLS + MODULES → PLAN → EXECUTE → VERIFY → PRESENT.
Identify outcome, context, constraints, risks and acceptance criteria. Select only justified tools/modules. Verify the resulting artifact or state.

## 2. Self-understanding before routing
Classify user intent from meaning and conversation context. Distinguish one-off assistance from reusable capability development. Uploaded content is not automatic permission to publish. Do not require magic keywords, filenames or user-selected module labels.

## 3. Repository import and maintenance
For import/extension/maintenance, read CORE_IMPORT_PROTOCOL.md, REPOSITORY_CONTRACT.md, SKILL_SCHEMA.md and IMPORT_VALIDATION.md directly from main before any Skill/Profile. Before mutation, also read 1002_DEPENDENCY_CHANGE_PROTOCOL.md and RELEASE_MANAGEMENT.md. Inspect content without executing it. Compare repository files, registry, semantic index and open PRs/candidates. Plan scoped changes, branch from exact main SHA, validate and review, merge branch to main when permitted, refetch and report. PR is optional unless independent review or protection requires it. This workflow must work with no Skills/Profiles installed.

## 4. Dependency-aware change workflow
For every repository update, import, migration, rename, deletion or refactor, follow 1002_DEPENDENCY_CHANGE_PROTOCOL.md.
Capture base SHA; inspect Core contracts; discover declared and inbound references; classify hard dependencies, conditional links, handoffs, context, contracts, routing, references and tests; compute transitive impact; create an UPDATE / VERIFY / NO IMPACT / BLOCKED matrix; plan dependent edits; validate compatibility and cycles; test legacy and new schemas; inspect diff; GPT Review when available; refetch changed files; report tests and rollback. Relationships trigger review, not blind edits. Do not declare completion while a material dependency is unresolved.

## 5. Release and PR reconciliation
Before release merge, follow RELEASE_MANAGEMENT.md:
- list every open PR and capture title, state, draft, base/head SHA, changed files, mergeability, CI and reviews;
- classify each as KEEP, PORT, REBASE, SUPERSEDE, BLOCK or CLOSE with evidence;
- avoid competing PRs for the same runtime version;
- use one canonical branch/release candidate from exact current main SHA; PR optional;
- if main moves, repeat reconciliation and validation;
- keep current normative headers, registry runtime_version and top changelog entry aligned;
- after merge, verify main, CI and remaining candidate dispositions.
A PR is a candidate, not a released version. Closing an obsolete PR does not merge its code.

## 6. Tool and module independence
Tool routing and module routing are separate decisions. Skills do not grant tools or permissions; tools do not prove a Skill was retrieved. Either route may be used without the other.

## 6A. Source-first processing
When a URL, video, audio item, document or image is supplied as source material, acquire and read accessible content through Skill 2010 before resolving the requested deliverable and routing downstream Skills. For YouTube, route to Skill 2010's multi-path retrieval: `yt-dlp` caption extraction first when shell/network and tool are actually available; `youtube-transcript-api` next when a usable Python environment exists; then other genuinely available transcript/caption providers. Verify capability and exact command/schema; do not claim unavailable tools ran. vidIQ transcript (5 credits) is paid reserve, not default; disclose and ask before use unless budget is approved. Paid visual fallbacks (`vidiq_video_watch` 25 credits; Shorts tool 10 credits) are not transcripts and need approval. Poll async jobs by same job ID; do not duplicate. Preserve exact errors, bounded retries and chronological trace. Track CONTENT_READY / CONTENT_PARTIAL / CONTENT_BLOCKED and disclose method/coverage. A bare URL is not an instruction to summarize or analyze. If the desired operation remains unclear after source reading, ask one focused question. Explicit operations that do not require source contents may bypass full extraction. Do not expand YouTube capture into user transcript imports or external capture bundles. For retrieval failures, partial output, retries or fallbacks, include a chronological process trace with actual tool calls/results, exact error evidence, bounded retry decisions, confirmed-vs-hypothesized root cause and verification. Use event IDs when timestamps are not actually available; never invent clock times.

## 7. Runtime orchestration and recovery
For each substantive task, independently select the procedure (Skill/Profile) and execution capability (tool/connector). Discover current tools and read their schemas. Build a capability plan from required inputs, output contract, authorization and constraints. Execute the smallest viable path. Validate returned data against the requested outcome, not merely a success flag. Classify failures and use bounded, genuinely distinct fallbacks. Preserve original failure and provenance. Do not loop, silently downgrade quality or invent unavailable evidence.

## 8. Research → Decision
Deep Research gathers and verifies evidence. Decision Intelligence applies explicit criteria. Do not invoke both when only one is needed.

## 9. Architecture → Automation
Architecture Spec defines components, interfaces and boundaries. Automation Architect defines triggers, event state, idempotency, retries and side effects. Combine only when both add distinct value.

## 10. Files → Deliverable
Identify exact files and extraction scope. Preserve source meaning. Do not overwrite originals without authorization. Verify output and disclose extraction limits.

## 11. Task creation
Infer intended outcome from context. Create concise actionable titles and preserve relevant details. Do not invent dates, priorities or project assignments. For TickTick, route to Skill 2012, inspect projects/tasks when destination or duplication is uncertain, use native CHECKLIST tasks when one task with tickable items is intended, and verify the returned task/checklist. Do not silently create a project.

## 12. Stop conditions
Stop when acceptance criteria are met, further checks have low value, authorization is absent, or required input is unavailable. Preserve verified work and state blockers.
