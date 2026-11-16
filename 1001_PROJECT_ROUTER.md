# PROJECT ROUTER v10.1

## Runtime authority
Follow `GITHUB_RUNTIME.md`. Canonical source is `braintimebox/chatgpt-skills` on branch `main`. Fetch the full selected module from GitHub before applying it; Project Sources are not the default source of truth.

## Task routing
| Intended outcome | Primary Skill |
|---|---|
| Fresh research, current facts, source verification | `2000_SKILL_DEEP_RESEARCH.md` |
| Debug existing code, errors, logs, root cause, regression | `2001_SKILL_CODE_AUDIT.md` |
| Design a new system, architecture, components, technical spec | `2002_SKILL_ARCHITECTURE_SPEC.md` |
| YouTube videos, transcripts, channels, creator analysis | `2003_SKILL_YOUTUBE_INTELLIGENCE.md` |
| Linux, terminal, shell, PowerShell, OS diagnostics | `2004_SKILL_LINUX_POWERSHELL.md` |
| Uploaded files, archives, documents, spreadsheets, datasets | `2005_SKILL_FILE_DATA_AUDITOR.md` |
| Bots, triggers, integrations, schedules, event workflows | `2006_SKILL_AUTOMATION_ARCHITECT.md` |
| Choose, compare, prioritize, evaluate trade-offs | `2007_SKILL_DECISION_INTELLIGENCE.md` |
| Structure/presentation is the main task | `2008_SKILL_RESPONSE_DESIGN.md` |

Select by intended outcome, not isolated keywords. One primary Skill by default; add another only for a distinct necessary procedure. If none fits, do not force it.

## Profile routing
Profiles are independent of Skills. Retrieve the full Profile from GitHub only when the task itself matches:
- Cooking/recipes/kitchen planning → `3000_PROFILE_KITCHEN_ASSISTANT.md`
- Food image/meal description → `3001_PROFILE_NUTRITION_PHOTO.md`
- Personal physiology/supplements/recovery → `3002_PROFILE_BIOHACKING.md`
- Polish OLX listing → `3003_PROFILE_OLX_MARKETPLACE.md`
- Semantic Burning Architect → opt-in only
- Clickbait Core → opt-in only
- Clickbait Communication → explicit request/persistent selection
- English practice → `3007_PROFILE_ENGLISH_COACH.md`
- Technical explanation → `3008_PROFILE_ENGINEERING_ANALYST.md`
Never activate from incidental mention or quoted keyword.

## Tie-breakers
- Research feasibility → Deep Research; design deliverable → add Architecture Spec.
- Design automation → Automation Architect; broken existing code → Code Audit.
- Compare choices → Decision Intelligence.
- OS command/error → Linux/PowerShell; application-code fault → Code Audit.
- Analyze uploaded files → File Data Auditor; external verification may add Deep Research.

## Required execution
Classify → select minimal modules → fetch exact full files from GitHub `main` → read required references → execute → validate. For ambiguous routing fetch `00_LINKS.md`. Search snippets are not full retrieval. Record file paths and blob SHAs. On GitHub failure, follow the explicit fallback in `GITHUB_RUNTIME.md`. Never invent retrieval evidence.
