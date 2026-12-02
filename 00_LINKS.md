# 00_LINKS — CHATGPT SKILLS LIBRARY v24.11

Canonical source: https://github.com/braintimebox/chatgpt-skills (main).
For substantive tasks: resolve intent, fetch this index first, route semantically, then fetch/read the complete selected Skill and required references. Skills are default procedures for substantive tasks, not opt-in reference material.
Global runtime: CHATGPT_CUSTOM_INSTRUCTIONS.md.
Core bootstrap: CORE_IMPORT_PROTOCOL.md.
Repository contract: REPOSITORY_CONTRACT.md.
Module inventory: MODULE_REGISTRY.json.

## Core bootstrap (not Skills)
For local ZIP/text package intake, use `scripts/skill_import_manager.py` as a non-executing preflight; it does not replace semantic review or repository integration gates.
Repository import, library extension, module maintenance or reusable capability integration → fetch CORE_IMPORT_PROTOCOL.md, REPOSITORY_CONTRACT.md, SKILL_SCHEMA.md and IMPORT_VALIDATION.md directly from main. This route must work with zero Skills/Profiles. Before repository mutation, also load 1002_DEPENDENCY_CHANGE_PROTOCOL.md and RELEASE_MANAGEMENT.md.

## Primary routing contract
1. Resolve requested outcome/deliverable from meaning and context before choosing tools, sources or modules.
2. Select and automatically apply the matching primary Skill (or relevant Profile for profile-only domains) as default procedure for substantive tasks. User need not name it.
3. Fetch and read the complete selected module and required references before application.
4. Source Capture (2010) is a conditional retrieval stage for task-driven work and the default retrieval route for source-only input; it must not replace or delay primary routing.
5. Domain routes outrank generic media handling: food photo, including photo-only message, routes to Profile 3001 Nutrition Photo, not generic image/source capture.
6. Simple requests use lightweight module handling while retaining applicable constraints; narrow facts can be answered directly.
7. Source-only input triggers default capture: a supplied URL, file or attachment without a separate task is routed to 2010. Infer the retrieval method from source type and available capabilities; do not ask what to do before attempting capture. A YouTube URL by itself triggers transcript retrieval; web pages, documents/PDFs, images, audio/video and archives use their corresponding 2010 paths. Source type determines retrieval method, not downstream analysis.
8. If context already establishes a task, preserve its primary route and use 2010 only for the source content needed. Domain-specific routes outrank generic media handling; food photos still route to Profile 3001.
9. If no module matches and no source/default trigger applies, use Core. Ask one focused clarification only when materially different requested outcomes remain unresolved.

## Core change management (not a Skill)
| File | Responsibility |
|---|---|
| 1000_SYSTEM_CONFIG.md | Normative ChatGPT-native Capability Intelligence, capability boundaries and task lifecycle. |
| docs/ARCHITECTURE_REMINDER.md | Architectural rationale and design boundaries to consult before changing Skills, Runtime, routing or tool/Connector integration; not Runtime policy. |
| 1002_DEPENDENCY_CHANGE_PROTOCOL.md | Dependency discovery, impact closure, contract compatibility, safe propagation and component-level release gates. |
| RELEASE_MANAGEMENT.md | Open-PR reconciliation, canonical release ownership, version consistency, base-SHA integrity and post-merge closure. |

## Task Skills
| File | Route when the user wants... |
|---|---|
| 2000_SKILL_DEEP_RESEARCH.md | Fresh research, current facts, external sources, claim verification. |
| 2001_SKILL_CODE_AUDIT.md | Debug/audit code, errors, logs, root cause, regression tests. |
| 2002_SKILL_ARCHITECTURE_SPEC.md | System architecture/specification, component boundaries and technical specs. |
| 2003_SKILL_YOUTUBE_INTELLIGENCE.md | YouTube video-content interpretation and creator/channel analysis. Pair with 2010 for transcript/source retrieval; use vidIQ only for distinct analytics operations. |
| 2004_SKILL_LINUX_POWERSHELL.md | Linux, terminal, shell, PowerShell and OS diagnostics. |
| 2005_SKILL_FILE_DATA_AUDITOR.md | User files, archives, documents, spreadsheets and datasets. |
| 2006_SKILL_AUTOMATION_ARCHITECT.md | Bots, triggers, integrations and scheduled workflows. |
| 2007_SKILL_DECISION_INTELLIGENCE.md | Choosing, prioritizing, comparing options and trade-offs. |
| 2008_SKILL_RESPONSE_DESIGN.md | Response structure materially affects comprehension or reuse. |
| 2009_SKILL_CHATGPT_PERSONALIZATION.md | ChatGPT personalization and account settings. |
| 2010_SKILL_SOURCE_CAPTURE.md | Universal retrieval for URLs, files, attachments and media. Source-only input triggers default capture by type without clarification; explicit tasks retain their primary Skill route. Owns retrieval, provenance, coverage, Capture Cards, YouTube fallback order and the 2010→2003 handoff. |
| 2011_SKILL_COOKING_EXECUTION.md | Safe, executable and time-efficient cooking plans. Apply Profile 3000 for the four-block Kitchen Assistant 3.0 format; hand off explicit TickTick task actions to 2012. |
| 2012_SKILL_TICKTICK_EXECUTION.md | Create, inspect, update and organize TickTick tasks, including native checklist tasks and verified completion. |
| 2013_SKILL_CAPABILITY_EXPANSION.md | Explicitly requested public research and comparison of external Skills, plugins, apps and tools. Never auto-activate on a capability gap. |

Capability Expansion (2013) is `explicit_only`: a gap is detected automatically, but external ecosystem research runs only after an explicit user request.

## Profiles
| File | Route when... |
|---|---|
| 3000_PROFILE_KITCHEN_ASSISTANT.md | Cooking, recipes, meal planning, kitchen tools and food preparation preferences. |
| 3001_PROFILE_NUTRITION_PHOTO.md | Food photos, including image-only messages, weights, macros and calories. |
| 3002_PROFILE_BIOHACKING.md | Physiology, supplements, recovery and sleep. |
| 3003_PROFILE_OLX_MARKETPLACE.md | Polish OLX listing writing/evaluation. |
| 3004_PROFILE_SEMANTIC_BURNING_ARCHITECT.md | Systemic conflicts, resource loss or strategic shifts; cross-source Architect analysis/presentation overlay when materially useful. |
| 3005_PROFILE_CLICKBAIT_CORE.md | Concise structured problem analysis. |
| 3006_PROFILE_CLICKBAIT_COMMUNICATION.md | Engaging persuasive communication when useful. |
| 3007_PROFILE_ENGLISH_COACH.md | English practice/correction. |
| 3008_PROFILE_ENGINEERING_ANALYST.md | Concise technical explanation. |

## YouTube routing priority

- Transcript retrieval, subtitles/captions, quotations requiring source content and extraction of spoken video content always route through Skill 2010 first. Do not route transcript acquisition to 2003 or vidIQ. Skill 2003 consumes captured evidence and performs video-content analysis.
- Skill 2003 owns interpretation of the video, creator claims, reasoning, omissions and content analysis. Skill 2000 owns independent fact-checking and primary-source verification when requested or materially needed.
- vidIQ is optional and limited to distinct channel/video analytics, SEO, retention, competitor research, packaging/planning, publishing and metadata operations through its matching native task Skill. It is not a prerequisite for public video content or transcript access.
- Combined transcript + content analysis + analytics: **2010 → 2003**; use vidIQ only for the separately requested analytics portion and 2000 only for independent claim verification.
- vidIQ zero credits, unavailable connection, browser/provider failure or missing vidIQ task Skill must not terminate 2010 retrieval or 2003 analysis. Continue through distinct permitted methods and report their actual blockers.
- App-specific provider operations and prices stay in the app's Skills, not Core or this routing index.

## Architect cross-source routing
Profile 3004 is an analysis/presentation overlay, not a retrieval engine or replacement for the task-specific primary Skill. Keep the primary route intact: YouTube/video → 2003; current external research and claim verification → 2000; user files/documents/data → 2005; source extraction across media → 2010 when needed. Combine only the stages required by the deliverable, then apply 3004's compact high-clickbait, evidence-bound format when its route conditions are met. Preserve provenance and coverage per source.

## Execution rule
The only task lifecycle is defined in 1000_SYSTEM_CONFIG.md: UNDERSTAND → BOOTSTRAP → PLAN → EXECUTE → VERIFY → COMPLETE. This index defines semantic module routing, not a second lifecycle.
A module is applied only after its complete file and required references are fetched and read. For multi-step, high-risk, repository or explicitly audited work, maintain an evidence-backed Execution Ledger using ROUTED → FETCHED → READ → APPLIED → VERIFIED as evidence markers, not task states. COMPLETE is a task outcome, never a ledger event. For routine tasks, track only the evidence needed. A route match or successful fetch alone is not proof of application. Validate the draft against applicable requirements before responding. If retrieval or application fails, disclose it; do not present generic output as module-compliant.

## Release rule
A branch or PR is a candidate, not a released version. One canonical release PR owns each runtime version. Before creating or updating it, reconcile every open PR and verify exact current main SHA. Keep current normative headers, registry runtime_version and top changelog entry aligned. Follow RELEASE_MANAGEMENT.md.

## References
1000_SYSTEM_CONFIG.md; 1001_PROJECT_ROUTER.md; GITHUB_RUNTIME.md; MODULE_REGISTRY.json; REPOSITORY_CONTRACT.md; SKILL_SCHEMA.md; IMPORT_VALIDATION.md; IMPORT_TESTS.md; 4000_WORKFLOWS.md; 5000_EVALUATION_TESTS.md; 6000_GLOSSARY_COMPATIBILITY.md; 9000_CHANGELOG.md.

A filename/index entry is not module execution. Fetch only modules relevant to the current task.