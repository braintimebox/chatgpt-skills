# CHANGELOG — v25.0

[00 System](00_LINKS.md#00-system) · [History][history] · [Roadmap](README.md#roadmap)

[history]: docs/SYSTEM_HISTORY.md

## v25.0.0 — Recovery, routing and evidence
- [PR #40](https://github.com/braintimebox/chatgpt-skills/pull/40) merged at [d3582fa](https://github.com/braintimebox/chatgpt-skills/commit/d3582fa6eeb93f08c571103200e2a6c8fb7aaa38). [Repository CI passed](https://github.com/braintimebox/chatgpt-skills/actions/runs/52151017610). Installed behavior remains subject to live checks.
- Supersedes the v24.12 candidate label in PR #40. Keep the 24.12 runtime pinned until release verification. STAB-01 through STAB-04 are separate from release checks.
- protect historical events and NEWS requirements in regression tests. Add an offline transactional review journal, scoped stale checks and receipt tracking. No runtime service installed.
- NEWS assessment workflow and offline STAB-02 replay tests. No scheduled collection or delivery.
- add on-demand engineering history for goals, evidence, uncertainty and next checks under CORE §4.
- CAP-TX permits a bounded, explicitly approved vidIQ caption fallback in 2010 only. Preserve zero default spend and separate analytics.
- CORE §7 owns recovery and bottleneck verification. Preserve independent work on load failure and keep missing evidence visible.
- cache-first video/Shorts route 2010 → 2003 → 2008, permitted native transcript-panel recovery and zero-cost CAP-01; scoped @Lecture fallback, personal synthesis and Golden Reference Design 3.4. No claimed monthly capacity; live acceptance pending.
- Adds bounded linked evidence capture for technique and original Skill requests. Separates file evidence from video, preserves access stops and cumulative cost limits.
- Distinguishes quick method requests (COOK-01) from full quick recipes (KITCHEN-30-02). Both require the kitchen profile. Keeps four blocks for the latter. Adds pinned recovery guidance.
- Records failed load evidence. Standalone video and Shorts now use the source capture chain for knowledge briefs. Keeps explicit transcript and notes scopes distinct. Requires matching thumbnails and honest partial coverage.
- Defines initial release scope: X and YouTube Community URL-only capture is not supported. Existing routes and truthful blocked/partial outcomes are unchanged.
- Clarifies exact-ID X embed capture, authorship boundaries and Community preview-only handling in Source Capture 1.4.3.
- Prioritizes reuse and targeted documentation research during recovery. Requires authorization for external consultation.
- Applies CAP-01 to X and YouTube across providers, attachments and follow-up calls.
- Detects changed SKILL.md aliases by frontmatter name during import review and blocks conflicting module identities.
- Preserves Community caption and per-card evidence through presentation. Separates recovered copies from live retrieval.
- Adds same-revision range recovery for clipped files and explicit load audit evidence.
- Gives access stops precedence over retries, including bootstrap and TickTick. Rejects duplicate registry keys and reports unresolved dependencies once.
- Consolidates maintenance guidance in README, corrects pinned deployment behavior and checks that maintenance documents are linked from Core.
- Adds exact-post and media checks for X and clarifies Community recovery when Web cannot open the permalink.

## v24.12.0 — Unified Runtime and repository architecture
- Establishes 1000_SYSTEM_CONFIG.md as the sole normative Runtime Contract, with one user-task lifecycle and explicit stage gates.
- Separates task outcomes from module application evidence and adds context continuity, multi-task decomposition, dependency-aware execution and failure recovery rules.
- Assigns one responsibility to Core, semantic routing, Registry, Skills, Profiles, References, Workflows, Tool Adapters and tools.
- Generates 00_LINKS.md from MODULE_REGISTRY.json and removes the redundant router pointer.
- Enforces a 1,500-character budget for Custom Instructions.
- Limits meal estimates to supplied inputs and keeps CORE reporting outside the nutrition format.
- Establishes one repository-development process in 1002_DEPENDENCY_CHANGE_PROTOCOL.md, separate from the user-task lifecycle; import and release documents now act as scoped sub-protocols.
- Adds architecture acceptance scenarios for multi-task execution, continuation, dependency failures, fallbacks, conflicts, partial outcomes and zero-extension operation.
- Migrates Registry to schema v3: removes route_when and Skillrun response configuration, adds explicit unverified compatibility metadata, and keeps semantic routes in 00_LINKS.md.
- Moves Skillrun response contract into Skill 2001, its owning specialized procedure; the helper no longer reads tool-specific configuration from Registry.
- Aligns the typed relationship vocabulary across Skill Schema, dependency protocol and validator; contract relationships require a non-empty ID and valid version.
- Structural checks do not prove live ChatGPT adherence, durable state, technical transition enforcement or independent execution; those remain platform-level limitations.
- Closes the task-chain handoff contract: each Runtime stage consumes the previous output and passes a concrete result, provenance and unmet criteria forward; local failures return to the earliest repairable stage without restarting completed work.
- Clarifies module ownership: one primary Skill owns a shared deliverable; additional Skills own distinct stages; Profiles may provide compatible domain constraints/output contracts and bounded procedures only on Profile-only routes.
- Nests repository development inside the outer Runtime chain with explicit PLAN/EXECUTE/VERIFY/COMPLETE handoffs; it is not a competing orchestrator.
- Adds ARCH-FIX-17–ARCH-FIX-23 acceptance cases and deterministic regressions for handoff continuity, Profile/Skill contracts and nested repository changes; marks removed runtime-prototype scenarios as historical/inactive.
- Hardens Skillrun response parsing: unknown section headings now fail explicitly instead of being absorbed into a prior field; unmarked continuation lines are rejected, with a regression test.

## v24.11.2 — Provider-independent task feasibility and recovery
- Makes the Core Runtime distinguish operation-level provider failures from task-level impossibility; one tool's zero credits, timeout, access denial or unsupported format no longer blocks the task by assumption.
- Requires request-time reassessment against acceptance criteria and continuation through distinct, relevant, permitted alternatives until the result is satisfied or those alternatives are exhausted.
- Assesses cost and approval per operation; free-only constraints exclude paid/unknown-cost operations without suppressing verified zero-cost alternatives.
- Requires multi-part tasks to continue achievable independent work and scope PARTIAL/BLOCKED to the affected source, operation or subtask.
- Adds CINT-19–CINT-24 evaluation scenarios and regression tests for provider-independent recovery across source retrieval, browsing, file parsing and integrations.
- Keeps provider-specific retrieval order and provenance in Skill 2010; the new Core rule generalizes recovery without duplicating YouTube-specific procedures.
- Adds the local-only, dependency-free `scripts/skillrun.py` helper for Windows: it reads the selected Skill and registered references from the local clone, appends the task and one-time response marker, and copies Unicode prompt text to the clipboard without network/API calls, credentials, servers or background processes.
- Registers the stage-one Skill 2001 route and its machine-readable response contract in `MODULE_REGISTRY.json`; `check` validates the BEGIN/END token, required sections/fields, non-empty values and Severity enum (Critical/High/Medium/Low). The Severity enum is an explicit skillrun contract extension, not a requirement stated in Skill 2001.
- Adds build/check rejection tests and keeps the claim boundary explicit: structural acceptance does not prove semantic audit execution or correctness; Windows clipboard and real-chat behavior require separate verification.

## v24.11.1 — Runtime rule consistency and execution planning
- Adds a required capture-completeness gate: verify source identity, requested-versus-covered scope, substantive content, retained structure and content quality before marking CONTENT_READY.
- Adds practical coverage rules for webpages, PDFs, office documents, spreadsheets, images, audio/video, archives and mixed-source inputs; distinguish page/sheet counts from content actually extracted.
- Enforces a user-stated free-only boundary ahead of the paid-provider reserve: use verified zero-cost operations only; unknown-cost and paid providers are excluded without explicit relaxation.
- Expands SRC-21–SRC-27 evaluation scenarios for extraction noise, partial PDF coverage, office-document structure, spreadsheet coverage, mixed sources, free-only retrieval and empty successful responses.

- Separates YouTube transcript/caption retrieval (2010), video-content interpretation (2003), independent claim verification (2000) and optional vidIQ analytics; vidIQ is never a transcript prerequisite and zero credits do not stop retrieval.
- Adds native Browser/Web watch-page extraction as a distinct transcript path when embedded transcript text is actually returned; labels page-extracted text separately from verified caption-endpoint output.
- Treats Firecrawl page scraping as metered per URL and Alexandria provider execution as billed per capability; free-only requests skip positive or unknown-cost execution even though provider discovery is free.
- Adds SRC-28–SRC-32 and CAP-32–CAP-36 scenarios for transcript/analytics separation, zero vidIQ credits, watch-page fallback, Firecrawl cost gates and page-extraction provenance.
- Updates YouTube routing metadata and module versions for Skills 2010 and 2003 to 1.4.1; preserves the youtube-analysis-input v1.0 handoff.
- Aligns repository tests with semantic routing behavior and current Skill 2010 version; adds regression checks for capture completeness and cost boundaries.
- Makes Skill 2010 the universal retrieval method for URLs, files, attachments and media; source-only input triggers default capture by source type without clarification.
- Preserves intent-aware routing: contextual tasks select their primary Skill first, while 2010 retrieves only the source content needed; source type selects retrieval method, not analysis.
- Keeps domain precedence such as food-photo routing to Profile 3001 and preserves provenance, per-source coverage, Capture Cards, safe archive intake and paid-operation approval.
- Resolves the source-routing contradiction: intent and primary procedure are established before conditional source capture; ambiguous non-YouTube URLs/files do not trigger automatic extraction, while a standalone YouTube URL explicitly triggers transcript retrieval without clarification.
- Aligns YouTube, webpage and document capture evaluation scenarios with the intent-first contract; preserves source capture when the requested deliverable requires it.
- Defines a concise internal execution-plan contract for substantive tasks: outcome/acceptance, method/context, operation fit, sequence, gaps/recovery and verification.
- Clarifies the boundary between tool/schema discovery during BOOTSTRAP/PLAN and task-operation invocation during EXECUTE after required Skill retrieval/read.
- Removes the duplicate YouTube fallback sequence from Skill 2010 while preserving its single ordered strategy, Capture Bundle handling, paid-provider approval and the youtube-analysis-input v1.0 handoff.
- Keeps simple tasks lightweight and avoids user-visible capability inventories unless useful.
- Structural checks do not prove live model adherence; real-chat acceptance remains NOT RUN until manually tested.


## v24.11.0 — ChatGPT-native Capability Intelligence Runtime
- Makes Capability Intelligence the central Runtime behavior: outcome understanding, relevant capability inventory, fit assessment, evidence-based gap analysis, minimum-sufficient planning, Skill-preserving fallback, verification and selective recommendations.
- Defines the actual capability boundary: inspect only Skills/Profiles in the canonical repository and tools/Connectors exposed by ChatGPT in the current session; never claim hidden or account-wide inventory.
- Separates method (Skill), context (Profile) and operation provider (tool/Connector), preserving mandatory Skill procedures when a Connector is available or a provider fails.
- Removes the non-deployed Python orchestrator prototype, OpenAI API adapter, MCP SDK adapter and adapter-only dependencies/tests. Repository Python remains limited to validation and maintenance tooling.
- Explicitly excludes custom API/MCP clients, API keys, tokens, external account credentials, gateways, hosted servers, external databases, cron/background processes and custom sandbox infrastructure.
- Keeps external capability research secondary and explicit-only; Capability Expansion researches public Skills, plugins, apps and tools but does not install, connect, authorize or execute candidates.
- Corrects Execution Ledger semantics: ROUTED/FETCHED/READ/APPLIED/VERIFIED are evidence markers; COMPLETE is a separate task outcome.
- Adds ChatGPT-native capability-intelligence acceptance scenarios and keeps structural CI separate from real-chat behavioral validation.
- Production scope is ChatGPT-native instruction/Skills behavior; actual model adherence still requires manual acceptance in the deployed ChatGPT configuration and human review.
- Standardizes YouTube capture order and capture-status vocabulary; defines the `youtube-analysis-input` v1.0 handoff from Skill 2010 to 2003.
- Establishes native app/plugin task-Skill routing: use the installed application's own task Skills and exposed tools; keep provider schemas, prices, authorization and recovery procedures in those Skills rather than duplicating them in generic Runtime or repository domain Skills.
- Aligns side-effect approval wording across Core, Custom Instructions, workflows and action-capable Skills, with validator enforcement.
- Option B selected: user-supplied/authorized Capture Bundles are enabled as a fallback before paid vidIQ, with manifest, provenance, coverage and untrusted-input checks.

## v23.10.0 — Capability Intelligence and Python provider adapters
- Adds a separate architecture reminder that preserves the rationale and boundaries between Global Instructions, Runtime, Skills, GitHub and tool/Connector providers; change protocols require consulting it before relevant modifications. It is maintenance context, not Runtime policy.
- Adds bounded BM25 retrieval for Skills/tools, optional embedding reranking with content-hash cache and lexical fallback, and evidence-backed ranking adjustments only from trusted operator metadata.
- Makes OpenAI Responses execution stateless with `store=false` and complete output-item replay; maps namespaced MCP tools to API-safe function identifiers.
- Expands regression coverage to 97 tests for capability inference, explicit-only activation, multilingual retrieval, ranking evidence, stateless tool execution and MCP alias mapping.
- Adds schema/name/description-based capability candidate inference while keeping inferred evidence distinct from declared metadata.
- Removes trust in provider self-reported `verified` flags; independent verification requires trusted operator-supplied evidence.
- Discovers flat repository Markdown Skills/Profiles as well as folder-based `SKILL.md` modules.
- Adds deterministic `explicit_only` activation and registers Capability Expansion (2013) as an on-demand external ecosystem research Skill; capability gaps do not trigger external searches or installations.
- Requires non-empty verification evidence and passing acceptance checks before reporting COMPLETE.
- Adds a reusable Python Skill catalog with explicit refresh/invalidation and per-request live tool/provider discovery.
- Adds capability inventory and evidence-based gap states: not discovered, not connected, unauthorized, unavailable and available-but-not-verified.
- Adds an OpenAI Responses API planner/executor adapter using structured plans, bounded tool calls and a mandatory independent verifier for COMPLETE.
- Adds an MCP Python SDK adapter with server namespacing, pagination, authorization checks and provider status.
- Adds fake-provider tests for capability gaps, cache behavior, OpenAI orchestration, MCP discovery and allowlist enforcement.
- Adds optional runtime dependencies and documents GitHub Actions/Codespaces as the initial no-server development setup.
- Live OpenAI/MCP credentials, production verification, external Skill discovery, embeddings/reranking and a controlled deployment entrypoint remain NOT RUN / NOT IMPLEMENTED.

## v23.9.0 — Unified Runtime lifecycle and execution clarity
- Consolidates the task process into one canonical lifecycle: UNDERSTAND → BOOTSTRAP → PLAN → EXECUTE → VERIFY → COMPLETE.
- Makes 1000_SYSTEM_CONFIG.md the sole normative lifecycle definition; routing, workflow and GitHub references explain their responsibilities without introducing alternate end-to-end sequences.
- Separates task progress from Execution Ledger evidence markers; distinguishes COMPLETE, PARTIAL, BLOCKED and FAILED outcomes.
- Preserves lightweight handling for simple tasks and keeps source capture conditional after intent and primary routing.
- Aligns Custom Instructions, Core headers, registry and evaluation tests with runtime 23.9; adds a release-integrity check for the Custom Instructions version.
- Adds lifecycle regressions for simple/substantive tasks, source capture, independent tool/module routing, evidence and completion gates.
- Structural CI does not prove live ChatGPT behavior; real-chat acceptance remains required.

# CHANGELOG — v23.8

## v23.8.0 — Kitchen Assistant restoration and method-first cooking timing
- Restores Profile 3000's v9.3 four-block Russian UX as the base, preserving its five-step default, recipe/shopping/tools/nutrition structure and concise practical priorities.
- Formats only the Shopping block as a separate copy-ready plain-text block with the required task title and purchase-item lines; does not adopt unrelated layout changes from the reference example.
- Removes any mandatory per-step image requirement; visuals remain optional when genuinely useful and supported.
- Reworks Skill 2011 timing around a single coherent method and explicit ingredient states, cut sizes, equipment, heating-up time, sequential stages, parallel work and the true critical path.
- Clarifies quick-method selection: ready/pre-cooked prerequisites must be explicit; no arbitrary minimum cooking-time floor, no mixing incompatible recipe timings, and no refusal merely because an estimate is uncertain.
- Adds regressions for quick borscht with unspecified states, raw beef, ready broth/cooked beetroot, parallel timing, method consistency and restored Profile 3000 UX.
- Structural CI does not prove live model behavior; real-chat timing accuracy remains a manual acceptance check.

## v23.7.0 — Architect clickbait core and cooking UX/time feasibility
- Integrates Architect v1.2 as a cross-source analysis/presentation overlay rather than a YouTube-only format: primary Skills retain ownership of video analysis, external research and user-file inspection.
- Connects YouTube Intelligence (2003), Source Capture (2010), Deep Research (2000) and File & Data Auditor (2005) with explicit handoffs, provenance/coverage rules and mixed-source evidence handling.
- Adds cross-source routing, registry relationships and regression cases for YouTube, web research, uploaded documents/data and mixed evidence.
- Refines Architect v1.2 after real-video testing: three dense blocks by default, optional fourth only when distinct, maximum four; higher clickbait intensity with evidence-bound hooks and no forced drama.
- Renames the Actions integration check accurately as GitHub API retrieval (not ChatGPT @GitHub connector invocation) and fails visibly if the runner token is missing.
- Integrates YouTube Architect mode with Profile 3004: maximum four compact blocks, fewer when appropriate, strong clickbait packaging retained, and evidence-grounded hooks/mechanisms.
- Adds Clickbait Core and Evidence Core rules: preserve real conflict and emotional force; never invent threat, enemy, urgency, causality, losses, metrics, ROI or universal conclusions.
- Updates YouTube Intelligence routing, output contract and evidence/coverage requirements; Architect is selected by intent/context, not forced on every video.
- Restores Profile 3000's four-block Kitchen Assistant UX: five-step default recipe, step-specific visuals when supported, formatted Shopping block, minimal Tools list and six-line price/nutrition/time/servings block.
- Adds required cooking Time Feasibility Check for ingredient state, critical path, parallel durations, safety/doneness and realistic active/elapsed time.
- Adds regression tests for Architect format/evidence guardrails and cooking format/time feasibility.
- Structural tests do not prove live model behavior; real-chat acceptance remains required.

## v23.6.0 — Root-cause routing contract and regression CI
- Makes requested deliverable and primary semantic route the explicit priority before generic media/source processing.
- Adds domain-route precedence: food photo, including photo-only input, routes to Profile 3001 Nutrition Photo and follows its output contract.
- Keeps source capture conditional and subordinate to the primary Skill; it is retrieval/handoff, not a competing task route.
- Simplifies and aligns Custom Instructions, Core, routing reference and workflow to reduce additive instruction drift.
- Adds CI routing-contract regressions for photo-only food input, domain precedence, intent-first routing and lightweight mode.
- Structural CI validates declarations and tests; live model routing and Skill application remain NOT RUN and require real-chat acceptance.

# CHANGELOG — v23.5

## v23.5.1 — Restore intent-first Skills routing
- Restores explicit canonical repository bootstrap: fetch 00_LINKS.md first, route by meaning, then fetch/read the complete selected Skill and references.
- Reorders intent and primary Skill routing ahead of optional source capture; 2010 remains the retrieval stage when source contents are needed and hands off to downstream Skills.
- Keeps V23.1 release governance, V23.2 safe intake/dependency checks, V23.3 reliability improvements, V23.4 YouTube retrieval paths and V23.5 Core integrity checks.
- Makes the execution ledger proportional: expose it for multi-step, high-risk, repository or audited work; keep routine single-stage use lightweight.
- Adds static routing/bootstrap regressions and CI on patch/release branch pushes. Structural tests do not prove live model behavior.

## v23.5.0 — Fail-closed Core reference integrity
- Defines one canonical manifest of required Core files, shared by structural and release validation.
- Makes release-integrity validation fail closed when any normative Core file is missing.
- Validates local Markdown links and explicit repository-rooted paths in Core documents; rejects parent-directory traversal references.
- Adds focused regression tests for missing Core files, broken repository paths and traversal attempts.
- Preserves existing Skill/Profile IDs, paths, module versions and v23.4 Source Capture behavior.

# CHANGELOG — v23.5

## v23.4.0 — YouTube retrieval diagnostics
- Adds chronological process logs for YouTube transcript/caption retrieval failures, partial captures, retries and fallbacks, preserving exact tool/provider evidence and bounded retry decisions.
- Requires confirmed root cause to be evidence-backed; otherwise labels it as a hypothesis. Uses event IDs instead of fabricated timestamps when timing data is unavailable.
- Strengthens source-capture capability/schema checks and adds CAP-16 through CAP-21 regression scenarios.
- Fixes Core 23.3's underspecified YouTube retrieval routing: restores multi-path extraction (`yt-dlp` then `youtube-transcript-api` when the runtime supports them), other independent transcript paths, and vidIQ as a paid reserve rather than the default; preserves cost approval, async polling and duplicate-job prevention.
- Adds an executable regression test for the Core routing contract and the Custom Instructions character limit.
- Updates YouTube Intelligence and Source Capture module versions to 1.1.0; keeps stable IDs and paths.




## v23.3.0 — Reliability and source-first routing
- Fixes ZIP intake handling for corrupt compressed streams and truncated members by converting zlib.error and EOFError into structured BLOCKED results.
- Replaces recursive hard-dependency cycle traversal with iterative DFS to support deep registries without Python recursion-limit failures.
- Establishes source-first processing: acquire and read supplied source content (including available YouTube transcripts) before resolving intent and routing downstream Skills.
- Adds explicit CONTENT_READY / CONTENT_PARTIAL / CONTENT_BLOCKED states, source coverage expectations and regression acceptance scenarios.
- Preserves the distinction between source classification, user intent and Skill selection; a bare URL does not imply a summary or analysis task.
- Adds regression tests for corrupt ZIP streams, 10,000-node dependency chains, long cycles and source-first routing.

## v23.2.0 — Reliable library updates and Skill lifecycle

### Kitchen Assistant 3.0 hybrid profile update
- Updates Profile 3000 with balanced recipe detail, complex-step-only imagery, speed-first critical-path cooking and a strict four-block response format.
- Clarifies shopping-list behavior: always include the formatted block for recipe requests, but list only ingredients not confirmed available; never infer pantry stock or create external tasks implicitly.
- Updates Skill 2011 to honor Profile 3000's response contract, including during Quick-cook mode, while preserving safe cooking, ingredient accounting and the explicit Skill 2012 TickTick handoff.
- Bumps module versions for Profiles/Skills 3000 and 2011 to 1.1.0; preserves stable IDs and paths.

- Makes the two V23.2 objectives explicit: (1) reliable repository update/release lifecycle and (2) safe creation or update of Skills/Profiles with dependency closure.
- Adds end-to-end acceptance criteria for exact-main-base updates, open-PR reconciliation, main movement, post-merge verification, preservation of historical branches, new Skill creation and existing Skill updates.
- Adds `scripts/skill_import_manager.py`, a non-executing intake auditor for UTF-8 text files and ZIP packages.
- Checks archive paths, duplicate entries, special files, encryption, nesting, compressed/expanded size, compression ratio and text inspection limits before content review.
- Produces a machine-readable JSON report with per-file SHA-256 fingerprints and explicit security boundaries; does not extract archives or execute imported code.
- Clarifies that intake readiness is not semantic approval or repository integration; existing Core import, schema, dependency, release and human-review gates remain mandatory.
- Fixes stale README version and replaces obsolete V21-specific description with the canonical main/registry release model.
- Extends CI validation and regression tests for README/runtime version alignment and safe import intake.
- Retains historical V21/V22/V23.0/V23.1 changelog entries and existing module IDs.

# CHANGELOG — v23.1

## v23.1.0 — Release integrity and update governance
- Adds RELEASE_MANAGEMENT.md as a normative Core protocol for repository-wide release integrity, open-PR reconciliation, single release ownership, exact base-SHA handling, version consistency and post-merge closure.
- Extends 1002_DEPENDENCY_CHANGE_PROTOCOL.md to require release preflight and open-PR disposition before repository release changes.
- Aligns current Core, routing, workflow, evaluation and changelog headers with MODULE_REGISTRY.json.runtime_version.
- Adds an evidence-backed task-local Execution Ledger and Completion Gate, porting compatible intent/execution requirements from the stale V21.4.1 PR #7.
- Adds regression scenarios for stale bases, overlapping PRs, supersession, release version drift and post-merge verification.
- Adds CI validation for required Core release protocols and current-version consistency.
- Preserves historical V21/V22 changelog entries, stable module IDs, legacy registry compatibility and the V23.0 TickTick/Codespaces changes.
- Does not merge any PR automatically; PR #7 is reconciled as superseded by the V23.1 candidate.



## v23.0 — Runtime orchestration and task execution
- Adds Core runtime orchestration for capability discovery, schema inspection, output validation, error classification and bounded fallback across execution environments.
- Adds environment-aware YouTube transcript fallback guidance; separates no-caption, rate-limit, network and runtime failures and preserves provider provenance.
- Adds Skill 2012 TickTick Execution for project/task discovery, native checklist creation, duplicate checks, safe updates and post-write verification.
- Clarifies Skill 2011 → 2012 handoff: cooking owns recipe/inventory math; TickTick owns task API execution. Shopping lists default to one native CHECKLIST task when appropriate.
- Updates semantic routing, compatibility router, workflow and regression tests; preserves existing module IDs and legacy registry fields.



## v21.4.1 — Core conflict resolution, source capture and cooking execution
- Defines precedence between platform/system constraints, current user instructions, Core, Skills, Profiles and defaults.
- Clarifies that Profiles are eligible when relevant, not mandatory, and incompatible templates must not be concatenated.
- Adds Skill 2011 Cooking Execution for executable recipes, quick-cook mode, critical-path timing, ingredient quantities, doneness cues and relevant food safety.
- Refactors Profile 3000 to hold kitchen context and concise response guidance instead of forcing a fixed four-block template.
- Strengthens Skill 2010 Source Capture for intent-first retrieval across YouTube, web, audio/video, documents, PDFs and images, with per-source coverage and Capture Cards.
- Clarifies handoff between 2010 Source Capture, 2003 YouTube Intelligence and 2005 File & Data Auditor.
- Adds source-capture, Core precedence, validator and cooking regression scenarios.

## v21.4 — Reliable module execution
- Restores explicit operational detail from the V18 Core while retaining the V20 Core bootstrap and V21 Source Capture.
- Defines a verifiable module execution contract: semantic route, full fetch, complete read, procedure application, output-contract check and honest failure disclosure.
- Clarifies that Profiles are automatically eligible and may define domain constraints or response contracts.
- Separates YouTube source extraction (Skill 2010) from vidIQ's distinctive analytics role; vidIQ is not a mandatory transcript gateway.
- Adds real-chat acceptance cases for Nutrition Photo, YouTube capture, output-contract violations and failed retrieval.
- Repairs literal escaped newline sequences in routing, runtime, evaluation and changelog Markdown.
- Does not claim that Custom Instructions can enforce model behavior; live-chat validation remains a release gate.

## v21
- Adds 2010 Source Capture as a semantic route for links, media, documents and images.
- Defines ChatGPT-side extraction with available tools and Hermes Capture Bundle as optional fallback/parallel input.
- Separates extraction status/coverage from content quality and adds capture regression scenarios.

## v20
- Adds Core-level intent recognition before tool and Skill/Profile routing.
- Adds a Skill-independent Core Import Protocol and zero-extension operation invariant.
- Adds repository contract, module schema, import validation, registry and clean-room acceptance scenarios.
- Requires safe archive inspection, no execution of imported code, isolated branches, PR review and post-write refetch verification.

## Historical acceptance note
Structural CI does not prove live ChatGPT behavior. Production readiness requires zero-extension acceptance and real-chat tests for routing, full retrieval, module application and output compliance.


## v21.4 patch update — default behavior and cooking task flow
- Clarified that semantically matching Skills are automatically applied as default procedures for substantive tasks; users do not need to activate them by name.
- Kept lightweight handling for simple requests and narrow factual questions.
- Expanded Cooking Execution with recipe-to-shopping-list logic, inventory-aware quantities, merged ingredients across dishes, and connected task-manager checklist handling when explicitly requested and supported.
- Clarified Profile 3000 activation and distinguished recipe ingredients from a separate shopping list.
- Added routing and cooking regression cases for automatic Skill behavior, shopping-list generation, deduplication, task creation and no unsolicited side effects.


## v22.0 — Dependency-aware runtime and safe change propagation
- Adds Core protocol 1002 for bidirectional dependency discovery, transitive impact analysis, typed relationships, contract compatibility, migration, rollback and release gates.
- Preserves legacy dependencies arrays, stable IDs/paths and old registry compatibility.
- Adds explicit UPDATE / VERIFY / NO IMPACT / BLOCKED dispositions for every affected surface.
- Strengthens import, repository contract, schema, validation, workflows and runtime instructions to update materially affected consumers in one PR.
- Adds dependency, compatibility, migration and failure-recovery regression scenarios.
- Does not mass-edit domain Skills or claim historical module versions; existing modules remain compatible by default.


## v22.0.1 — Executable dependency graph
- Implements typed relationship and registry validation in `scripts/dependency_graph.py` and integrates it into the standard repository validator.
- Adds reverse-consumer and transitive impact-closure analysis with evidence; textual matches remain candidate references, not inferred dependencies.
- Adds executable regression coverage for legacy compatibility, missing targets, conditional links, semantic versions, capability ambiguity, hard cycles, non-hard cycles and impact closure.
- CI now runs 23 unit tests; the current V22 head passed repository validation and all tests.

## Changelog — v10.0

### Routing redesign
- Replaced passive “when useful” routing with automatic intent-based routing for every substantive request.
- Added explicit task-to-Skill mapping for all nine Skills.
- Added independent Profile selection rules and false-trigger guardrails.
- Added tie-breakers for common overlapping intents.
- Made complete retrieval, execution and validation mandatory; no simulated compliance.

### Preserved
- The specialized v9.3 Skill and Profile module contents remain the baseline. This release changes routing and Project Instructions rather than rewriting every specialist procedure.

### Deployment
- `CHATGPT_PROJECT_INSTRUCTIONS.md` is 2,915 characters and fits the stated 3,000-character Project Instructions limit.
- `00_LINKS.md` and `1001_PROJECT_ROUTER.md` now contain the v10.0 routing logic.
- Project settings cannot be edited through the GitHub connector. The new instructions must be pasted manually into ChatGPT Project → Instructions.
