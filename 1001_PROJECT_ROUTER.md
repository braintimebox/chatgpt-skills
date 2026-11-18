# ROUTING REFERENCE v23.6

Compatibility/reference map; 00_LINKS.md is the semantic route map.

## Core bootstrap
Repository import, module creation/update or library maintenance → fetch CORE_IMPORT_PROTOCOL.md, REPOSITORY_CONTRACT.md, SKILL_SCHEMA.md and IMPORT_VALIDATION.md from main before Skills. Before repository mutation also load 1002_DEPENDENCY_CHANGE_PROTOCOL.md and RELEASE_MANAGEMENT.md. This must work without extensions.

## Task Skills
| Intent | Primary module |
|---|---|
| Fresh research/current facts | 2000_SKILL_DEEP_RESEARCH.md |
| Debug/audit code | 2001_SKILL_CODE_AUDIT.md |
| System architecture/specification | 2002_SKILL_ARCHITECTURE_SPEC.md |
| YouTube transcript retrieval, caption errors, format-specific fallback and process logs | 2010_SKILL_SOURCE_CAPTURE.md |
| YouTube analysis/content mechanics | 2003_SKILL_YOUTUBE_INTELLIGENCE.md; pair with 2010 when source retrieval is needed |
| Linux/PowerShell/OS | 2004_SKILL_LINUX_POWERSHELL.md |
| Files and datasets | 2005_SKILL_FILE_DATA_AUDITOR.md |
| Automation design | 2006_SKILL_AUTOMATION_ARCHITECT.md |
| Decisions and comparisons | 2007_SKILL_DECISION_INTELLIGENCE.md |
| Response design | 2008_SKILL_RESPONSE_DESIGN.md |
| ChatGPT personalization | 2009_SKILL_CHATGPT_PERSONALIZATION.md |
| Cooking execution and recipes | 2011_SKILL_COOKING_EXECUTION.md; add Profile 3000; hand off explicit TickTick task creation to 2012 |
| TickTick task/list creation, lookup, updates and completion | 2012_SKILL_TICKTICK_EXECUTION.md |

Profiles are eligible when relevant, not mandatory on every matching task: Kitchen 3000; Nutrition Photo 3001; Biohacking 3002; OLX 3003; Semantic Burning 3004; Clickbait Core 3005; Communication 3006; English Coach 3007; Engineering Analyst 3008.

## Execution
Fetch and read complete selected files and required references. For substantive module-driven work, maintain ROUTED → FETCHED → READ → APPLIED → VERIFIED → COMPLETE with exact path, blob SHA and evidence. Apply procedures and output contracts, then validate the draft. A route match or successful fetch alone is not proof of application. Disclose retrieval/application failures; never present generic output as module-compliant.

## Release
For repository updates, reconcile open PRs and release scope, branch from exact current main SHA, run checks/review, then merge the isolated branch to main when permitted. PR is optional; use one when it adds independent review or repository protection requires it. Verify main and CI afterward. See RELEASE_MANAGEMENT.md.


## Source-first compatibility rule (V23.4)
When a user supplies a URL, video, audio item, document or image as source material, acquire and read accessible content through Skill 2010 before resolving intent and routing downstream Skills. For YouTube, attempt transcript/caption retrieval and read available transcript first. Track CONTENT_READY / CONTENT_PARTIAL / CONTENT_BLOCKED. A bare URL does not imply a summary or analysis request. Ask one focused clarification only after capture if the desired deliverable remains unclear.
