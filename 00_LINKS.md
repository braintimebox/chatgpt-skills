# CHATGPT SKILLS LIBRARY v24.12.1 — Semantic Route Map

This file maps user intent to relevant modules and provides canonical links. Core Runtime in 1000_SYSTEM_CONFIG.md owns all routing decisions, lifecycle, context, permissions, recovery and verification. This file does not define those rules. Skills are default procedures for substantive tasks, not opt-in reference material.

## Core and repository references

| File | Responsibility |
|---|---|
| 1000_SYSTEM_CONFIG.md | Sole normative Runtime Contract |
| COMMON.md | Shared POST/CHECK procedure for routed modules and Lecture Notes; no routing or Runtime authority |
| CORE_IMPORT_PROTOCOL.md | Repository bootstrap, intent classification and safe intake |
| REPOSITORY_CONTRACT.md | Repository structure and invariants |
| SKILL_SCHEMA.md | Module metadata and content schema |
| IMPORT_VALIDATION.md | Import and change validation criteria |
| 1002_DEPENDENCY_CHANGE_PROTOCOL.md | Canonical repository change process and dependency impact |
| RELEASE_MANAGEMENT.md | Release and pull-request gates |
| MODULE_REGISTRY.json | Structured module inventory and dependency metadata |
| GITHUB_RUNTIME.md | GitHub-specific operation adapter/reference |
| 1001_PROJECT_ROUTER.md | Compatibility pointer to this semantic route map |
| 4000_WORKFLOWS.md | Reusable cross-module workflow compositions |
| 5000_EVALUATION_TESTS.md | Behavioral acceptance and regression scenarios |

## Task Skills

| Module | Route when the user wants... |
|---|---|
| 2000_SKILL_DEEP_RESEARCH.md | Fresh research, current facts, external sources or independent claim verification |
| 2001_SKILL_CODE_AUDIT.md | Code debugging, audit, errors, logs, root cause or regression tests |
| 2002_SKILL_ARCHITECTURE_SPEC.md | System architecture, technical specifications, component boundaries or reliability design |
| 2003_SKILL_YOUTUBE_INTELLIGENCE.md | YouTube video-content interpretation, creator/channel strategy or analytics analysis |
| 2004_SKILL_LINUX_POWERSHELL.md | Linux, terminal, shell, PowerShell or OS diagnostics |
| 2005_SKILL_FILE_DATA_AUDITOR.md | User files, archives, documents, spreadsheets or datasets |
| 2006_SKILL_AUTOMATION_ARCHITECT.md | Bots, triggers, integrations or scheduled workflows |
| 2007_SKILL_DECISION_INTELLIGENCE.md | Choosing, prioritizing, comparing options or trade-offs |
| 2008_SKILL_RESPONSE_DESIGN.md | Response structure materially affects comprehension or reuse |
| 2009_SKILL_CHATGPT_PERSONALIZATION.md | ChatGPT personalization and account settings |
| 2010_SKILL_SOURCE_CAPTURE.md | Retrieval of URLs, files, attachments and media when source content is needed; source-only input defaults to capture by type |
| 2011_SKILL_COOKING_EXECUTION.md | Safe, executable and time-efficient cooking plans |
| 2012_SKILL_TICKTICK_EXECUTION.md | Create, inspect, update or organize TickTick tasks |
| 2013_SKILL_CAPABILITY_EXPANSION.md | Explicitly requested public research and comparison of external Skills, apps, plugins and tools; explicit-only |

## Profiles

| Module | Route when... |
|---|---|
| 3000_PROFILE_KITCHEN_ASSISTANT.md | Cooking, recipes, meal planning, kitchen tools and food preparation context |
| 3001_PROFILE_NUTRITION_PHOTO.md | Food photos, including image-only messages, weights, macros and calories |
| 3002_PROFILE_BIOHACKING.md | Physiology, supplements, recovery and sleep context |
| 3003_PROFILE_OLX_MARKETPLACE.md | Polish OLX listing writing or evaluation |
| 3004_PROFILE_SEMANTIC_BURNING_ARCHITECT.md | Cross-source systemic analysis/presentation overlay when materially useful |
| 3005_PROFILE_CLICKBAIT_CORE.md | Concise structured problem analysis |
| 3006_PROFILE_CLICKBAIT_COMMUNICATION.md | Engaging persuasive communication when useful |
| 3007_PROFILE_ENGLISH_COACH.md | English practice and correction |
| 3008_PROFILE_ENGINEERING_ANALYST.md | Concise technical explanations |

## Route disambiguation

Apply these rules before selecting from the module table. The user’s requested outcome owns the route. An established task continues unless the deliverable changes. A photo of food without a different explicit task uses 3001. A source-only input uses its source-type route; an explicit task with a source keeps its task-specific primary and only the needed capture/inspection helper. Select the most specific applicable domain route; if two distinct outputs are explicitly requested, compose rather than compete.

- Explicit TickTick action → 2012; cooking calculation is 2011 only when needed. Cooking/full recipe → 2011, with 3000 for default full-recipe presentation. Narrow cooking questions do not require the full template.
- ChatGPT settings → 2009; explicitly requested external tool/capability research → 2013, not ordinary research or automatic installation.
- Existing bug/code/log → 2001; shell command/OS operation itself → 2004 unless debugging existing code is the actual task; architecture/design → 2002; trigger/schedule/automation → 2006. Distinguish a design from an actual external action.
- Explicit compare/choose → 2007; add 2000 only for necessary fresh evidence. Research/fact-check → 2000. Structured file work → 2005 unless file inspection is a helper for a different explicit task. Requested response layout → 2008 when layout itself is the requested work; otherwise apply as a presentation helper only when required.
- Physiology/biohacking analysis → 2000 when research is required, with 3002 context; OLX listing → 3003; English coaching/practice → 3007; technical explanation → 3008 when no more specific method owns it. 3005 applies to concise systemic problem analysis, 3004 to evidence-based cross-source Architect overlay, 3006 to requested or materially useful persuasive presentation. Do not let an overlay replace the subject method or force multiple competing output formats.
- No matching specialized route → Core-only. Do not classify a failed required load as no matching route.

## Conditional routing relationships

- Food photo, including a photo-only message → Profile 3001; it takes precedence over generic image/source capture. This is a Profile-only domain route, so its bounded estimation method and output contract apply.
- Source-only input triggers default capture by type: ordinary URL → Skill 2010; document, archive, file/data → Skill 2005; food photo → Profile 3001. A contextual task retains its primary Skill and uses 2010 only for required source content; 2005 handles structured file inspection. Do not run both for the same extraction.
- Public X/Twitter status URL → 2010; its source-specific procedure owns the approved bounded Firecrawl/FxTwitter route.
- YouTube Community /post/ source-only → 2010 → 2003 → 2008; load the declared workflow in 4000_WORKFLOWS.md. Explicit task + Community post keeps the requested task primary; 2010 captures, 2003/2008 only if needed. Never send a Community URL to Lecture Notes.
- New YouTube video source-only → native Lecture Notes take_lecture_notes(video_url) → COMMON POST; saved notes ID → get_notes(notes_id) → COMMON POST. A YouTube URL by itself triggers transcript retrieval when raw transcript is explicitly requested or the notes route cannot meet the task; use 2010 first for raw transcript/caption capture, captured content analysis → 2003 (2010 → 2003). Explicit task + video retains task ownership and uses notes or transcript evidence as needed. vidIQ is optional for separately requested analytics operations only.
- Architect cross-source overlay → retain the task-specific primary Skill (2000, 2003 or 2005 as applicable), then add Profile 3004 only when its analysis/presentation contribution is useful. Profile 3004 is an overlay, not a retrieval engine.
- Cooking procedure → Skill 2011 locks one RecipePlan; Profile 3000 consumes it under kitchen-recipe-presentation v1.0.0 for default full recipe output. An explicit format overrides only presentation. Explicit TickTick actions hand off concrete shopping_items to Skill 2012, which returns the created/verified task state. Existing lists do not require a second recipe calculation.
- Capability Expansion 2013 is explicit-only and does not auto-activate on a capability gap.

## Routing boundary

The Core Runtime selects the route. This index supplies semantic intent-to-module mapping only. Registry metadata does not make routing decisions. Tool selection and module selection remain independent.