# ROUTING REFERENCE v24.11

Compatibility/reference map; 00_LINKS.md is the semantic route map.

## Core bootstrap
Repository import, module creation/update or library maintenance → fetch CORE_IMPORT_PROTOCOL.md, REPOSITORY_CONTRACT.md, SKILL_SCHEMA.md and IMPORT_VALIDATION.md from main before Skills. Before repository mutation also load 1002_DEPENDENCY_CHANGE_PROTOCOL.md and RELEASE_MANAGEMENT.md. This must work without extensions.

## Primary routing
Trigger Skills from the user's intent, using simple semantic matching rather than a separate classifier. Auto-apply the matching primary procedure for substantive tasks; installed app task Skills are valid routes too. Fetch/read repository Skills and required references; read installed app Skills when available. Use exposed app tools as operations, not substitutes for task procedures. Domain routes outrank generic media handling. Food photo, including image-only input → Profile 3001 Nutrition Photo. A source-only URL/file/attachment → 2010 default capture by source type, without clarification; explicit/contextual tasks keep their primary Skill route and use 2010 for needed source content. For YouTube, transcript/caption retrieval always belongs to 2010; 2003 analyzes captured video content; vidIQ is optional and only for distinct analytics operations. A YouTube URL by itself triggers transcript retrieval. Web pages, documents/PDFs, images, audio/video and archives use their corresponding 2010 retrieval paths. Source type selects retrieval, not analysis. Simple/narrow requests stay lightweight without skipping an applicable route.

## Task Skills
| Intent | Primary module |
|---|---|
| Fresh research/current facts | 2000_SKILL_DEEP_RESEARCH.md |
| Debug/audit code | 2001_SKILL_CODE_AUDIT.md |
| System architecture/specification | 2002_SKILL_ARCHITECTURE_SPEC.md |
| URLs, files, attachments, media and Capture Bundle retrieval | 2010_SKILL_SOURCE_CAPTURE.md; pair with the matching downstream analysis Skill when analysis is requested |
| YouTube content analysis within this library | 2003_SKILL_YOUTUBE_INTELLIGENCE.md; use 2010 for transcript/source retrieval |
| YouTube channel/video analytics or creator workflows requiring provider-specific metrics/actions | Prefer the matching native task Skill (e.g. @vidiq → the relevant vidIQ task Skill); this does not own transcript acquisition or replace 2010/2003 |
| Linux/PowerShell/OS | 2004_SKILL_LINUX_POWERSHELL.md |
| Files and datasets | 2005_SKILL_FILE_DATA_AUDITOR.md |
| Automation design | 2006_SKILL_AUTOMATION_ARCHITECT.md |
| Decisions and comparisons | 2007_SKILL_DECISION_INTELLIGENCE.md |
| Response design | 2008_SKILL_RESPONSE_DESIGN.md |
| ChatGPT personalization | 2009_SKILL_CHATGPT_PERSONALIZATION.md |
| Cooking execution and recipes | 2011_SKILL_COOKING_EXECUTION.md; add Profile 3000; hand off explicit TickTick task creation to 2012 |
| TickTick task/list creation, lookup, updates and completion | 2012_SKILL_TICKTICK_EXECUTION.md |

## Cross-source Architect overlay
When Architect mode is requested or materially fits the source's central mechanism, apply Profile 3004 after selecting the task-specific primary Skill:
- YouTube/video analysis → 2003; add 2010 for required transcript/source capture.
- Fresh web research or independent claim verification → 2000; add 2010 when full source-page capture is needed.
- User documents, PDFs, spreadsheets or datasets → 2005; add 2010 when source extraction/capture is needed.
- Mixed sources → combine only the Skills needed for distinct stages, retain per-source provenance/coverage, then use 3004 for the compact high-clickbait, evidence-bound synthesis.
Profile 3004 is not a source retriever and must not replace the primary Skill.

Profiles are eligible when relevant, not mandatory on every matching task: Kitchen 3000; Nutrition Photo 3001; Biohacking 3002; OLX 3003; Semantic Burning Architect 3004; Clickbait Core 3005; Communication 3006; English Coach 3007; Engineering Analyst 3008.

## Execution
The task lifecycle is defined only in `1000_SYSTEM_CONFIG.md`: UNDERSTAND → BOOTSTRAP → PLAN → EXECUTE → VERIFY → COMPLETE. This router selects modules; it does not define a separate task sequence.
Fetch and read complete selected files and required references before application. For multi-step, high-risk, repository or explicitly audited work, use ROUTED → FETCHED → READ → APPLIED → VERIFIED as evidence markers with exact path, blob SHA and result. These markers are not task states. Validate procedures and output contracts. Disclose retrieval/application failures; never present generic output as module-compliant.

## Release
For repository updates, reconcile all open PRs before creating/updating a release candidate. Use one canonical PR per runtime version, exact current main SHA, consistent version headers and post-merge verification. See RELEASE_MANAGEMENT.md.

## Source-aware handoff
Resolve intent and primary Skill first. Use 2010 as a retrieval stage only when source content is needed, then hand off to the primary Skill. Source type alone does not determine intent.