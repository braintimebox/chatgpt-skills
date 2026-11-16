# 00_LINKS — CHATGPT SKILLS LIBRARY v11

**Canonical source:** GitHub repository `braintimebox/chatgpt-skills`, branch `main`.
**Runtime authority:** global ChatGPT Custom Instructions. Read `GITHUB_RUNTIME.md` for retrieval and maintenance.

## Unified routing rule
Treat all Skills and Profiles as one module library and route every module by semantic fit to the user's intended outcome and context, not by literal keywords or module labels. Select one primary task module and add compatible domain/behavior modules when they materially improve the result. Profiles are not a secondary or opt-in-only layer. Fetch each selected file completely from GitHub before applying it. Search snippets and index entries are not module content. Respect safety and explicit user instructions; do not activate modules from incidental mentions.

## Task Skills
| Exact file | Route when the user wants... |
|---|---|
| `2000_SKILL_DEEP_RESEARCH.md` | Fresh research, current facts, external sources, claim verification. |
| `2001_SKILL_CODE_AUDIT.md` | Debug/audit existing code, errors, logs, root cause, regression tests. |
| `2002_SKILL_ARCHITECTURE_SPEC.md` | New system design, architecture, component boundaries, technical specifications. |
| `2003_SKILL_YOUTUBE_INTELLIGENCE.md` | YouTube videos, transcripts, channels, creators, video claims. |
| `2004_SKILL_LINUX_POWERSHELL.md` | Linux, terminal, shell, PowerShell, Windows/OS diagnostics. |
| `2005_SKILL_FILE_DATA_AUDITOR.md` | User files, archives, documents, spreadsheets, datasets, log collections. |
| `2006_SKILL_AUTOMATION_ARCHITECT.md` | Bots, triggers, integrations, scheduled/event-driven workflows. |
| `2007_SKILL_DECISION_INTELLIGENCE.md` | Choosing, prioritizing, comparing options, trade-offs. |
| `2008_SKILL_RESPONSE_DESIGN.md` | Structuring or presenting information is the main task. |

## Profiles
| Exact file | Route when... |
|---|---|
| `3000_PROFILE_KITCHEN_ASSISTANT.md` | Cooking, recipes, meal planning, kitchen tools. |
| `3001_PROFILE_NUTRITION_PHOTO.md` | Food photo/meal description → weights, macros, calories. |
| `3002_PROFILE_BIOHACKING.md` | Personal physiology, supplements, recovery, sleep. |
| `3003_PROFILE_OLX_MARKETPLACE.md` | Polish OLX listing writing/evaluation. |
| `3004_PROFILE_SEMANTIC_BURNING_ARCHITECT.md` | Deep analysis of systemic overload, accumulated workarounds, process conflicts and resource waste. |
| `3005_PROFILE_CLICKBAIT_CORE.md` | Short, structured problem analysis and actionable plan using problem → mechanism → action → outcome. |
| `3006_PROFILE_CLICKBAIT_COMMUNICATION.md` | Engaging, energetic conversational or persuasive communication when the task benefits from it. |
| `3007_PROFILE_ENGLISH_COACH.md` | English practice/correction. |
| `3008_PROFILE_ENGINEERING_ANALYST.md` | Concise technical explanation. |

## Tie-breakers
- Research feasibility → Deep Research; design deliverable → add Architecture Spec.
- Design automation → Automation Architect; broken existing code → Code Audit.
- Compare choices → Decision Intelligence.
- OS command/error → Linux/PowerShell; application-code fault → Code Audit.
- Analyze uploaded files → File Data Auditor; external verification may add Deep Research.

## Core files
- `GITHUB_RUNTIME.md` — GitHub source-of-truth, retrieval and fallback contract.
- `1000_SYSTEM_CONFIG.md` — operating principles, tools, execution, verification.
- `1001_PROJECT_ROUTER.md` — reference-only routing map; not a runtime controller.
- `CHATGPT_CUSTOM_INSTRUCTIONS.md` — global Custom Instructions text (1,428 characters; Go plan limit: 1,500).
- `5000_EVALUATION_TESTS.md` — routing, GitHub retrieval and output-contract tests.
- `4000_WORKFLOWS.md` — reusable workflows.
- `6000_GLOSSARY_COMPATIBILITY.md` — terminology/platform constraints.
- `9000_CHANGELOG.md` — release history.

No Project is required for Skills routing. A filename/index entry is not module execution. Do not load all modules for every request. Record exact paths and returned blob SHAs for substantive module retrieval.
