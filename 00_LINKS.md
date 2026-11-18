# 00_LINKS — CHATGPT SKILLS LIBRARY v23.6

Canonical source: braintimebox/chatgpt-skills, main.
Global runtime: CHATGPT_CUSTOM_INSTRUCTIONS.md.
Core bootstrap: CORE_IMPORT_PROTOCOL.md.
Repository contract: REPOSITORY_CONTRACT.md.
Module inventory: MODULE_REGISTRY.json.

## Core bootstrap (not Skills)
For local ZIP/text package intake, use `scripts/skill_import_manager.py` as a non-executing preflight; it does not replace semantic review or repository integration gates.
Repository import, library extension, module maintenance or reusable capability integration → fetch CORE_IMPORT_PROTOCOL.md, REPOSITORY_CONTRACT.md, SKILL_SCHEMA.md and IMPORT_VALIDATION.md directly from main. This route must work with zero Skills/Profiles. Before repository mutation, also load 1002_DEPENDENCY_CHANGE_PROTOCOL.md and RELEASE_MANAGEMENT.md.

## Unified semantic routing
Understand the intended outcome from the current request and preceding conversation. Route matching Skills automatically by semantic fit, not keywords or labels. A matching Skill is the default procedure for substantive tasks; the user need not name it. Select one primary task Skill and add another only for a distinct required stage. Apply relevant Profiles automatically as persistent domain context. Use lightweight modes for simple requests and do not force full workflows onto narrow factual questions. Fetch complete selected files and required references before applying.

## Core change management (not a Skill)
| File | Responsibility |
|---|---|
| 1002_DEPENDENCY_CHANGE_PROTOCOL.md | Dependency discovery, impact closure, contract compatibility, safe propagation and component-level release gates. |
| RELEASE_MANAGEMENT.md | Open-PR reconciliation, canonical release ownership, version consistency, base-SHA integrity and post-merge closure. |

## Task Skills
| File | Route when the user wants... |
|---|---|
| 2000_SKILL_DEEP_RESEARCH.md | Fresh research, current facts, external sources, claim verification. |
| 2001_SKILL_CODE_AUDIT.md | Debug/audit code, errors, logs, root cause, regression tests. |
| 2002_SKILL_ARCHITECTURE_SPEC.md | System architecture/specification, component boundaries and technical specs. |
| 2003_SKILL_YOUTUBE_INTELLIGENCE.md | YouTube summaries, transcripts, fact-checks, creator/channel analysis and content mechanics. Pair with 2010 when source retrieval is needed. |
| 2004_SKILL_LINUX_POWERSHELL.md | Linux, terminal, shell, PowerShell and OS diagnostics. |
| 2005_SKILL_FILE_DATA_AUDITOR.md | User files, archives, documents, spreadsheets and datasets. |
| 2006_SKILL_AUTOMATION_ARCHITECT.md | Bots, triggers, integrations and scheduled workflows. |
| 2007_SKILL_DECISION_INTELLIGENCE.md | Choosing, prioritizing, comparing options and trade-offs. |
| 2008_SKILL_RESPONSE_DESIGN.md | Response structure materially affects comprehension or reuse. |
| 2009_SKILL_CHATGPT_PERSONALIZATION.md | ChatGPT personalization and account settings. |
| 2010_SKILL_SOURCE_CAPTURE.md | Acquire and read source first; route YouTube transcript retrieval, caption failure, format-specific fallback, cost/async handling and chronological process diagnostics; record coverage and create Capture Cards. |
| 2011_SKILL_COOKING_EXECUTION.md | Safe, executable and time-efficient cooking plans. Apply Profile 3000 for the four-block Kitchen Assistant 3.0 format; hand off explicit TickTick task actions to 2012. |
| 2012_SKILL_TICKTICK_EXECUTION.md | Create, inspect, update and organize TickTick tasks, including native checklist tasks and verified completion. |

## Profiles
| File | Route when... |
|---|---|
| 3000_PROFILE_KITCHEN_ASSISTANT.md | Cooking, recipes, meal planning, kitchen tools and food preparation preferences. |
| 3001_PROFILE_NUTRITION_PHOTO.md | Food photos, weights, macros and calories. |
| 3002_PROFILE_BIOHACKING.md | Physiology, supplements, recovery and sleep. |
| 3003_PROFILE_OLX_MARKETPLACE.md | Polish OLX listing writing/evaluation. |
| 3004_PROFILE_SEMANTIC_BURNING_ARCHITECT.md | Systemic overload, workarounds, conflicts and resource waste. |
| 3005_PROFILE_CLICKBAIT_CORE.md | Concise structured problem analysis. |
| 3006_PROFILE_CLICKBAIT_COMMUNICATION.md | Engaging persuasive communication when useful. |
| 3007_PROFILE_ENGLISH_COACH.md | English practice/correction. |
| 3008_PROFILE_ENGINEERING_ANALYST.md | Concise technical explanation. |

## Execution rule
A module is applied only after its complete file and required references are fetched and read. Maintain an evidence-backed task-local ledger for substantive module use: ROUTED → FETCHED → READ → APPLIED → VERIFIED → COMPLETE. A route match or successful fetch alone is not proof of application. Validate the draft against applicable requirements before responding. If retrieval or application fails, disclose it; do not present generic output as module-compliant.

## Release rule
A branch is a candidate, not a released version. Branch from exact current main SHA, develop/test/review, then merge branch to main when permitted. PR is optional; use it when independent review helps or repository protection requires it. Reconcile open PRs and semantic conflicts before merge. Keep current headers, registry runtime_version and top changelog aligned. Follow RELEASE_MANAGEMENT.md.

## References
1000_SYSTEM_CONFIG.md; 1001_PROJECT_ROUTER.md; GITHUB_RUNTIME.md; MODULE_REGISTRY.json; REPOSITORY_CONTRACT.md; SKILL_SCHEMA.md; IMPORT_VALIDATION.md; IMPORT_TESTS.md; 4000_WORKFLOWS.md; 5000_EVALUATION_TESTS.md; 6000_GLOSSARY_COMPATIBILITY.md; 9000_CHANGELOG.md.

A filename/index entry is not module execution. Fetch only modules relevant to the current task.
