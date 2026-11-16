# 00_LINKS — CHATGPT SKILLS LIBRARY v18

Canonical source: braintimebox/chatgpt-skills, branch main.
Runtime entry point: CHATGPT_CUSTOM_INSTRUCTIONS.md.
Retrieval contract: GITHUB_RUNTIME.md.

## Unified routing
Treat Skills and Profiles as one module library. Route by semantic fit to intended outcome and context, not literal keywords or module labels. Select one primary task Skill; add a Profile or another Skill only when it contributes a distinct useful procedure, domain constraint or response behavior. Profiles are eligible for automatic routing, not opt-in-only. Do not activate modules from incidental mentions or quoted text. Fetch complete selected files and required references before applying them.

## Task Skills
| File | Route when the user wants... |
|---|---|
| 2000_SKILL_DEEP_RESEARCH.md | Fresh research, current facts, external sources, claim verification. |
| 2001_SKILL_CODE_AUDIT.md | Debug/audit existing code, errors, logs, root cause, regression tests. |
| 2002_SKILL_ARCHITECTURE_SPEC.md | New system design, architecture, component boundaries, technical specifications. |
| 2003_SKILL_YOUTUBE_INTELLIGENCE.md | YouTube videos, transcripts, channels, creators, video claims. |
| 2004_SKILL_LINUX_POWERSHELL.md | Linux, terminal, shell, PowerShell, Windows/OS diagnostics. |
| 2005_SKILL_FILE_DATA_AUDITOR.md | User files, archives, documents, spreadsheets, datasets, log collections. |
| 2006_SKILL_AUTOMATION_ARCHITECT.md | Bots, triggers, integrations, scheduled/event-driven workflows. |
| 2007_SKILL_DECISION_INTELLIGENCE.md | Choosing, prioritizing, comparing options, trade-offs. |
| 2008_SKILL_RESPONSE_DESIGN.md | Response structure materially affects comprehension, decisions or reuse. |
| 2009_SKILL_CHATGPT_PERSONALIZATION.md | Configure ChatGPT personalization, personality, characteristics, Custom Instructions, Memory and Project settings. |

## Profiles
| File | Route when... |
|---|---|
| 3000_PROFILE_KITCHEN_ASSISTANT.md | Cooking, recipes, meal planning, kitchen tools. |
| 3001_PROFILE_NUTRITION_PHOTO.md | Food photo/meal description → weights, macros, calories. |
| 3002_PROFILE_BIOHACKING.md | Personal physiology, supplements, recovery, sleep. |
| 3003_PROFILE_OLX_MARKETPLACE.md | Polish OLX listing writing/evaluation. |
| 3004_PROFILE_SEMANTIC_BURNING_ARCHITECT.md | Deep analysis of systemic overload, workarounds, process conflicts and resource waste. |
| 3005_PROFILE_CLICKBAIT_CORE.md | Short, structured problem analysis and actionable plan. |
| 3006_PROFILE_CLICKBAIT_COMMUNICATION.md | Engaging conversational/persuasive communication when useful. |
| 3007_PROFILE_ENGLISH_COACH.md | English practice/correction. |
| 3008_PROFILE_ENGINEERING_ANALYST.md | Concise technical explanation. |

## References
- 1000_SYSTEM_CONFIG.md: Global Core, tools, orchestration and verification.
- 1001_PROJECT_ROUTER.md: Reference router, not runtime controller.
- 4000_WORKFLOWS.md: Reusable execution patterns.
- 5000_EVALUATION_TESTS.md: Regression tests.
- 6000_GLOSSARY_COMPATIBILITY.md: Definitions and platform boundaries.
- 9000_CHANGELOG.md: Release history.

A filename/index entry is not module execution. No Project is required. Fetch only modules relevant to the current task.