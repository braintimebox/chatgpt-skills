# CHATGPT SKILLS LIBRARY v25.0 — Semantic Route Map

This file maps user intent to relevant modules and provides canonical links. Core Runtime in 1000_SYSTEM_CONFIG.md owns all routing decisions, lifecycle, context, permissions, recovery and verification. This file does not define those rules. Skills are default procedures for substantive tasks, not opt-in reference material.

## 00 System

[Roadmap](README.md#roadmap) · [Changelog][changes] · [History][history]

[changes]: 9000_CHANGELOG.md
[history]: docs/SYSTEM_HISTORY.md

| File | Responsibility |
|---|---|
| [CHATGPT_CUSTOM_INSTRUCTIONS.md](CHATGPT_CUSTOM_INSTRUCTIONS.md) | Installation template |
| [COMMON.md](COMMON.md) | Shared module checks |
| [GITHUB_RUNTIME.md](GITHUB_RUNTIME.md) | GitHub-specific operation adapter/reference |
| [6000_GLOSSARY_COMPATIBILITY.md](6000_GLOSSARY_COMPATIBILITY.md) | Terminology and compatibility |
| [IMPORT_TESTS.md](IMPORT_TESTS.md) | Import checks |
| [1000_SYSTEM_CONFIG.md](1000_SYSTEM_CONFIG.md) | Sole normative Runtime Contract |
| [CORE_IMPORT_PROTOCOL.md](CORE_IMPORT_PROTOCOL.md) | Repository bootstrap, intent classification and safe intake |
| [REPOSITORY_CONTRACT.md](REPOSITORY_CONTRACT.md) | Repository structure and invariants |
| [SKILL_SCHEMA.md](SKILL_SCHEMA.md) | Module metadata and content schema |
| [IMPORT_VALIDATION.md](IMPORT_VALIDATION.md) | Import and change validation criteria |
| [1002_DEPENDENCY_CHANGE_PROTOCOL.md](1002_DEPENDENCY_CHANGE_PROTOCOL.md) | Canonical repository change process and dependency impact |
| [RELEASE_MANAGEMENT.md](RELEASE_MANAGEMENT.md) | Release and pull-request gates |
| [MODULE_REGISTRY.json](MODULE_REGISTRY.json) | Structured module inventory and dependency metadata |
| [4000_WORKFLOWS.md](4000_WORKFLOWS.md) | Reusable cross-module workflow compositions |
| [5000_EVALUATION_TESTS.md](5000_EVALUATION_TESTS.md) | Behavioral acceptance and regression scenarios |

<!-- Generated from MODULE_REGISTRY.json -->
## 20 Skills

| Module | Route when the user wants... |
|---|---|
| [2000 · Deep Research][module-2000] | Fresh research, current facts, external sources or independent claim verification |
| [2001 · Code Audit][module-2001] | Code debugging, audit, errors, logs, root cause or regression tests |
| [2002 · Architecture Spec][module-2002] | System architecture, technical specifications, component boundaries or reliability design |
| [2003 · YouTube Intelligence][module-2003] | YouTube video/Community content interpretation, creator/channel strategy or analytics analysis |
| [2004 · Linux and PowerShell][module-2004] | Linux, terminal, shell, PowerShell or OS diagnostics |
| [2005 · File and Data Auditor][module-2005] | User files, archives, documents, spreadsheets or datasets |
| [2006 · Automation Architect][module-2006] | Bots, triggers, integrations or scheduled workflows |
| [2007 · Decision Intelligence][module-2007] | Choosing, prioritizing, comparing options or trade-offs |
| [2008 · Response Design][module-2008] | Response structure materially affects comprehension or reuse |
| [2009 · ChatGPT Personalization][module-2009] | ChatGPT personalization and account settings |
| [2010 · Source Capture][module-2010] | Retrieval of URLs, files, attachments and media when source content is needed; source-only input defaults to capture by type |
| [2011 · Cooking Execution][module-2011] | Safe, executable and time-efficient cooking plans |
| [2012 · TickTick Execution][module-2012] | Create, inspect, update or organize TickTick tasks |
| [2013 · Capability Expansion][module-2013] | Explicitly requested public research and comparison of external Skills, apps, plugins and tools; explicit-only |

## 30 Profiles

| Module | Route when... |
|---|---|
| [3000 · Kitchen Assistant][module-3000] | Cooking, recipes, meal planning, kitchen tools and food preparation context |
| [3001 · Nutrition Photo][module-3001] | Food photos, including image-only messages, weights, macros and calories |
| [3002 · Biohacking][module-3002] | Physiology, supplements, recovery and sleep context |
| [3003 · OLX Marketplace][module-3003] | Polish OLX listing writing or evaluation |
| [3004 · Semantic Burning Architect][module-3004] | Cross-source systemic analysis/presentation overlay when materially useful |
| [3005 · Clickbait Core][module-3005] | Concise structured problem analysis |
| [3006 · Clickbait Communication][module-3006] | Engaging persuasive communication when useful |
| [3007 · English Coach][module-3007] | English practice and correction |
| [3008 · Engineering Analyst][module-3008] | Concise technical explanations |

[module-2000]: 2000_SKILL_DEEP_RESEARCH.md
[module-2001]: 2001_SKILL_CODE_AUDIT.md
[module-2002]: 2002_SKILL_ARCHITECTURE_SPEC.md
[module-2003]: 2003_SKILL_YOUTUBE_INTELLIGENCE.md
[module-2004]: 2004_SKILL_LINUX_POWERSHELL.md
[module-2005]: 2005_SKILL_FILE_DATA_AUDITOR.md
[module-2006]: 2006_SKILL_AUTOMATION_ARCHITECT.md
[module-2007]: 2007_SKILL_DECISION_INTELLIGENCE.md
[module-2008]: 2008_SKILL_RESPONSE_DESIGN.md
[module-2009]: 2009_SKILL_CHATGPT_PERSONALIZATION.md
[module-2010]: 2010_SKILL_SOURCE_CAPTURE.md
[module-2011]: 2011_SKILL_COOKING_EXECUTION.md
[module-2012]: 2012_SKILL_TICKTICK_EXECUTION.md
[module-2013]: 2013_SKILL_CAPABILITY_EXPANSION.md
[module-3000]: 3000_PROFILE_KITCHEN_ASSISTANT.md
[module-3001]: 3001_PROFILE_NUTRITION_PHOTO.md
[module-3002]: 3002_PROFILE_BIOHACKING.md
[module-3003]: 3003_PROFILE_OLX_MARKETPLACE.md
[module-3004]: 3004_PROFILE_SEMANTIC_BURNING_ARCHITECT.md
[module-3005]: 3005_PROFILE_CLICKBAIT_CORE.md
[module-3006]: 3006_PROFILE_CLICKBAIT_COMMUNICATION.md
[module-3007]: 3007_PROFILE_ENGLISH_COACH.md
[module-3008]: 3008_PROFILE_ENGINEERING_ANALYST.md

## Conditional routing relationships

- Food photo, including a photo-only message → Profile 3001; it takes precedence over generic image/source capture. This is a Profile-only domain route, so its bounded estimation method and output contract apply.
- YouTube Community /post/ or channel Community links with lb= post ID → 2010 → 2003 → 2008 for the default brief. For extraction only, stop after 2010. Never use video notes on posts.
- Standalone YouTube video URLs (watch, youtu.be and /shorts/) → 2010 → 2003 → 2008 for a knowledge brief. Explicit @Lecture requests use COMMON POST under CAP-01. Explicit transcript/caption requests use 2010 first; for requested analysis use 2010 → 2003 when capture is needed. Reuse existing evidence. Only 2010 handles the CAP-TX vidIQ transcript reserve. Keep requested analytics separate.
- Source-only input triggers default capture by type for remaining URLs, files or attachments → Skill 2010. A contextual task retains its primary Skill and uses 2010 only for required source content.
- Architect cross-source overlay → retain the task-specific primary Skill (2000, 2003 or 2005 as applicable), then add Profile 3004 only when its analysis/presentation contribution is useful. Profile 3004 is an overlay, not a retrieval engine.
- Cooking procedure → Skill 2011 is primary; Profile 3000 supplies compatible kitchen context and recipe presentation/output requirements. Explicit TickTick actions hand off a concrete shopping/task payload to Skill 2012, which returns the created/verified task state.
- Capability Expansion 2013 is explicit-only and does not auto-activate on a capability gap.

## Routing boundary

The Core Runtime selects the route. This index supplies semantic intent-to-module mapping only. Registry metadata does not make routing decisions. Tool selection and module selection remain independent.