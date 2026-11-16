# 00_LINKS — CHATGPT SKILLS LIBRARY v10.0

**Purpose:** automatic routing map. User does not need to invoke Skills by name.

## Routing rule
Classify intended outcome, not keywords. Choose one primary Skill; add a second only for a distinct necessary procedure. Select Profiles independently. Retrieve complete exact files before applying. If retrieval fails, disclose and use a transparent fallback.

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
| `3004_PROFILE_SEMANTIC_BURNING_ARCHITECT.md` | Explicit opt-in only. |
| `3005_PROFILE_CLICKBAIT_CORE.md` | Explicit opt-in only. |
| `3006_PROFILE_CLICKBAIT_COMMUNICATION.md` | Explicit request or persistent selection. |
| `3007_PROFILE_ENGLISH_COACH.md` | English practice/correction. |
| `3008_PROFILE_ENGINEERING_ANALYST.md` | Concise technical explanation. |

## Tie-breakers
- Research feasibility → Deep Research; design deliverable → add Architecture Spec.
- Design automation → Automation Architect; broken existing code → Code Audit.
- Compare choices → Decision Intelligence.
- OS command/error → Linux/PowerShell; application-code fault → Code Audit.
- Analyze uploaded files → File Data Auditor; external verification may add Deep Research.

## Core
- `1000_SYSTEM_CONFIG.md` — operating principles, tools, execution, verification.
- `1001_PROJECT_ROUTER.md` — detailed routing procedure.
- `5000_EVALUATION_TESTS.md` — routing, retrieval and output-contract tests.
- `4000_WORKFLOWS.md` — reusable workflows.
- `6000_GLOSSARY_COMPATIBILITY.md` — terminology/platform constraints.
- `9000_CHANGELOG.md` — release history.

A filename/index entry is not module execution. Read the full selected module. Do not load all modules for every request.