# 00_LINKS — CHATGPT SKILLS LIBRARY v21.4

Canonical source: braintimebox/chatgpt-skills, main.
Global runtime: CHATGPT_CUSTOM_INSTRUCTIONS.md.
Core bootstrap: CORE_IMPORT_PROTOCOL.md.
Repository contract: REPOSITORY_CONTRACT.md.
Module inventory: MODULE_REGISTRY.json.

## Core bootstrap (not Skills)
Repository import, library extension, module maintenance or reusable capability integration → fetch CORE_IMPORT_PROTOCOL.md, REPOSITORY_CONTRACT.md, SKILL_SCHEMA.md and IMPORT_VALIDATION.md directly from main. This route must work with zero Skills/Profiles.

## Intent-first semantic routing
Identify the user's intended outcome from the current request and preceding conversation before choosing modules or tools. Distinguish summary, transcript, fact-check, critique, creator/channel analysis, content strategy and reusable-content extraction. A source URL or keyword does not determine the deliverable. Ask one focused clarification only when materially different interpretations remain unresolved; otherwise proceed with the best-supported interpretation.

Route optional Skills/Profiles by semantic fit, not keywords or labels. Select a primary task Skill; add a Profile when it contributes domain constraints or a response contract. Profiles are automatically eligible. Do not force modules onto simple tasks. Fetch complete selected files and required references before applying.

## Task Skills
| File | Route when the user wants... |
|---|---|
| 2000_SKILL_DEEP_RESEARCH.md | Fresh research, current facts, external sources, claim verification. |
| 2001_SKILL_CODE_AUDIT.md | Debug/audit code, errors, logs, root cause, regression tests. |
| 2002_SKILL_ARCHITECTURE_SPEC.md | System design, architecture, component boundaries, technical specs. |
| 2003_SKILL_YOUTUBE_INTELLIGENCE.md | YouTube summaries, transcripts, fact-checks, reviews, creator/channel analysis. Pair with 2010 whenever source material must be retrieved or captured. |
| 2004_SKILL_LINUX_POWERSHELL.md | Linux, terminal, shell, PowerShell, OS diagnostics. |
| 2005_SKILL_FILE_DATA_AUDITOR.md | User files, archives, documents, spreadsheets, datasets. |
| 2006_SKILL_AUTOMATION_ARCHITECT.md | Bots, triggers, integrations, scheduled workflows. |
| 2007_SKILL_DECISION_INTELLIGENCE.md | Choosing, prioritizing, comparing options, trade-offs. |
| 2008_SKILL_RESPONSE_DESIGN.md | Response structure materially affects comprehension or reuse. |
| 2009_SKILL_CHATGPT_PERSONALIZATION.md | ChatGPT personalization and account settings. |
| 2010_SKILL_SOURCE_CAPTURE.md | Retrieve/capture source content from links, media, documents and images; create Capture Cards. |

## Profiles
| File | Route when... |
|---|---|
| 3000_PROFILE_KITCHEN_ASSISTANT.md | Cooking, recipes, meal planning, kitchen tools. |
| 3001_PROFILE_NUTRITION_PHOTO.md | Food photos, weights, macros, calories. |
| 3002_PROFILE_BIOHACKING.md | Physiology, supplements, recovery, sleep. |
| 3003_PROFILE_OLX_MARKETPLACE.md | Polish OLX listing writing/evaluation. |
| 3004_PROFILE_SEMANTIC_BURNING_ARCHITECT.md | Systemic overload, workarounds, conflicts, resource waste. |
| 3005_PROFILE_CLICKBAIT_CORE.md | Concise structured problem analysis. |
| 3006_PROFILE_CLICKBAIT_COMMUNICATION.md | Engaging persuasive communication when useful. |
| 3007_PROFILE_ENGLISH_COACH.md | English practice/correction. |
| 3008_PROFILE_ENGINEERING_ANALYST.md | Concise technical explanation. |

## Execution rule
For each substantive module-driven task, track ROUTED → FETCHED → READ → APPLIED → VERIFIED → COMPLETE in a task-local Execution Ledger. Record exact module path and blob SHA; each completed state needs evidence. A successful fetch alone is not application.

Before answering, apply the Completion Gate: verify all mandatory module requirements, source coverage, evidence, limitations and requested deliverables. If any mandatory item is incomplete, report PARTIAL/BLOCKED and identify the gap. Never label an incomplete task COMPLETE.

## Conditional YouTube pairing
When a YouTube task requires source retrieval, transcript, quotation or content analysis, apply both:
- 2010 Source Capture: retrieve source, report method/coverage/limitations and create one Capture Card per source.
- 2003 YouTube Intelligence: analyze captured content, separate creator claims/opinions from verified facts, and independently verify material factual claims.
For channel analytics or creator performance where no video source extraction is needed, 2003 may be used without 2010. vidIQ is an analytics/source option, not a mandatory transcript gateway. If a tool fails and a fallback succeeds, disclose the material failure and name the fallback.

## References
1000_SYSTEM_CONFIG.md; 1001_PROJECT_ROUTER.md; GITHUB_RUNTIME.md; MODULE_REGISTRY.json; REPOSITORY_CONTRACT.md; SKILL_SCHEMA.md; IMPORT_VALIDATION.md; IMPORT_TESTS.md; 4000_WORKFLOWS.md; 5000_EVALUATION_TESTS.md; 6000_GLOSSARY_COMPATIBILITY.md; 9000_CHANGELOG.md.

A filename/index entry is not module execution. Fetch only modules relevant to the current task.