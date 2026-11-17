# 00_LINKS — CHATGPT SKILLS LIBRARY v23

Canonical source: braintimebox/chatgpt-skills, main.
Global runtime: CHATGPT_CUSTOM_INSTRUCTIONS.md.
Core bootstrap: CORE_IMPORT_PROTOCOL.md.
Repository contract: REPOSITORY_CONTRACT.md.
Module inventory: MODULE_REGISTRY.json.

## Core bootstrap (not Skills)
Repository import, library extension, module maintenance or reusable capability integration → fetch CORE_IMPORT_PROTOCOL.md, REPOSITORY_CONTRACT.md, SKILL_SCHEMA.md and IMPORT_VALIDATION.md directly from main. This route must work with zero Skills/Profiles. For every repository change, load 1002_DEPENDENCY_CHANGE_PROTOCOL.md and perform inbound-reference, transitive-impact, compatibility and regression analysis before editing.

## Unified semantic routing
Understand the intended outcome first. Route matching Skills automatically by semantic fit, not keywords or labels. A matching Skill is the default procedure for substantive tasks; the user need not name it. Select one primary task Skill and add another only for a distinct required stage. Apply relevant Profiles automatically as persistent domain context. Use lightweight modes for simple requests and do not force full workflows onto narrow factual questions. Fetch complete selected files and required references before applying.

## Core change management (not a Skill)
| File | Responsibility |
|---|---|
| 1002_DEPENDENCY_CHANGE_PROTOCOL.md | Dependency discovery, impact closure, contract compatibility, safe propagation, rollback and release gates. |

## Task Skills
| File | Route when the user wants... |
|---|---|
| 2000_SKILL_DEEP_RESEARCH.md | Fresh research, current facts, external sources, claim verification. |
| 2001_SKILL_CODE_AUDIT.md | Debug/audit code, errors, logs, root cause, regression tests. |
| 2002_SKILL_ARCHITECTURE_SPEC.md | System design, architecture, component boundaries, technical specs. |
| 2003_SKILL_YOUTUBE_INTELLIGENCE.md | YouTube summaries, transcripts, fact-checks, creator/channel analysis and content mechanics. Pair with 2010 when video source material must be retrieved. |
| 2004_SKILL_LINUX_POWERSHELL.md | Linux, terminal, shell, PowerShell, OS diagnostics. |
| 2005_SKILL_FILE_DATA_AUDITOR.md | User files, archives, documents, spreadsheets, datasets. |
| 2006_SKILL_AUTOMATION_ARCHITECT.md | Bots, triggers, integrations, scheduled workflows. |
| 2007_SKILL_DECISION_INTELLIGENCE.md | Choosing, prioritizing, comparing options, trade-offs. |
| 2008_SKILL_RESPONSE_DESIGN.md | Response structure materially affects comprehension or reuse. |
| 2009_SKILL_CHATGPT_PERSONALIZATION.md | ChatGPT personalization and account settings. |
| 2010_SKILL_SOURCE_CAPTURE.md | Retrieve/capture source content from URLs, YouTube/video, audio, documents, PDFs and images; create source-grounded Capture Cards. |
| 2011_SKILL_COOKING_EXECUTION.md | Practical recipes, quick cooking, ingredient adaptation, timing and doneness cues. Pair with Profile 3000; hand off explicit task creation to 2012. |
| 2012_SKILL_TICKTICK_EXECUTION.md | Create, inspect, update and organize TickTick tasks, including native checklist tasks and verified completion. |

| 2012_SKILL_TICKTICK_EXECUTION.md | TickTick task operations, task/checklist structure, project selection, duplicate checks and post-write verification. |

## Profiles
| File | Route when... |
|---|---|
| 3000_PROFILE_KITCHEN_ASSISTANT.md | Cooking, recipes, meal planning, kitchen tools and food preparation preferences. |
| 3001_PROFILE_NUTRITION_PHOTO.md | Food photos, weights, macros, calories. |
| 3002_PROFILE_BIOHACKING.md | Physiology, supplements, recovery, sleep. |
| 3003_PROFILE_OLX_MARKETPLACE.md | Polish OLX listing writing/evaluation. |
| 3004_PROFILE_SEMANTIC_BURNING_ARCHITECT.md | Systemic overload, workarounds, conflicts, resource waste. |
| 3005_PROFILE_CLICKBAIT_CORE.md | Concise structured problem analysis. |
| 3006_PROFILE_CLICKBAIT_COMMUNICATION.md | Engaging persuasive communication when useful. |
| 3007_PROFILE_ENGLISH_COACH.md | English practice/correction. |
| 3008_PROFILE_ENGINEERING_ANALYST.md | Concise technical explanation. |

## Execution rule
A module is applied only after its complete file and required references are fetched and read. Then follow its procedure and output contract. A route match or successful fetch alone is not proof of application. Validate the draft against applicable requirements before responding. If retrieval or application fails, disclose it; do not present generic output as module-compliant.

## References
1000_SYSTEM_CONFIG.md; 1001_PROJECT_ROUTER.md; GITHUB_RUNTIME.md; MODULE_REGISTRY.json; REPOSITORY_CONTRACT.md; SKILL_SCHEMA.md; IMPORT_VALIDATION.md; IMPORT_TESTS.md; 4000_WORKFLOWS.md; 5000_EVALUATION_TESTS.md; 6000_GLOSSARY_COMPATIBILITY.md; 9000_CHANGELOG.md.

A filename/index entry is not module execution. Fetch only modules relevant to the current task.
