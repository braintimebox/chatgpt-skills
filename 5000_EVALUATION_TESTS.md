# EVALUATION & REGRESSION TESTS — v25.0

## V25.0 Core Runtime Architecture acceptance

| ID | Scenario | Expected |
|---|---|---|
| ARCH-FIX-01 | Simple task with no matching Skill | Core completes it without forcing an unrelated module. |
| ARCH-FIX-02 | Task with one mandatory Skill | Fetch/read the complete Skill and mandatory references before applying its procedure. |
| ARCH-FIX-03 | Task with a Skill and Profile | Skill owns execution method; Profile contributes compatible domain constraints and its task-specific output contract. |
| ARCH-FIX-04 | Task with multiple dependencies | Resolve targets, load mandatory dependencies in order and reject hard cycles. |
| ARCH-FIX-05 | Several independent tasks in one message | Track separate outcomes; safe independent work may proceed in parallel. |
| ARCH-FIX-06 | Continuation of an established task | Preserve constraints, completed work and evidence; re-route only after a material change. |
| ARCH-FIX-07 | One optional source or module is unavailable | Continue unrelated/independent work; disclose only the affected scope. |
| ARCH-FIX-08 | Mandatory dependency cannot be retrieved/read | Block dependent work; do not claim the Skill was applied or substitute stale content. |
| ARCH-FIX-09 | Tool operation fails and a distinct permitted fallback exists | Preserve the first error, use the distinct fallback and verify the same acceptance criteria. |
| ARCH-FIX-10 | One subtask fails while others succeed | Report per-subtask outcomes and overall PARTIAL when a material requested result remains incomplete. |
| ARCH-FIX-11 | Two Skills prescribe incompatible mandatory procedures | Keep one primary Skill; ask one focused question only when equally relevant methods materially change the result, otherwise choose the safer/lower-cost method and disclose the assumption. Never concatenate incompatible templates. |
| ARCH-FIX-12 | Core contract changes | Inspect inbound consumers, Registry/route references, tests, compatibility and PR impact before release. |
| ARCH-FIX-13 | Core is used with zero Skills and Profiles | Bootstrap and complete Core-only tasks without extension dependencies. |
| ARCH-FIX-14 | Task outcomes and module evidence are reported | Use SUCCESS/PARTIAL/BLOCKED/FAILED/NOT_APPLICABLE for tasks and DISCOVERED/FETCHED/READ/APPLIED/VERIFIED for modules. |
| ARCH-FIX-15 | Instructions describe a capability unavailable to ChatGPT | Mark it as an instruction-level requirement or platform limitation; never claim technical enforcement. |
| ARCH-FIX-16 | Registry schema v3 and Skillrun migration | Registry contains module metadata and canonical routes matching the generated index; route_when and skillrun are absent; Skill 2001 owns its response contract; all compatibility statuses are explicit. |
| ARCH-FIX-17 | Any lifecycle stage hands work to the next | Pass the stage's concrete output, provenance/status and unmet criteria; the next stage consumes that output rather than restarting or reconstructing it. |
| ARCH-FIX-18 | A handoff is missing, malformed or rejected | Return to the earliest stage that can repair that handoff; preserve valid completed work and do not restart unrelated stages. |
| ARCH-FIX-19 | Multiple Skills are relevant to one deliverable | Select one primary Skill; other Skills own distinct stages only and return explicit outputs to the primary/next consumer. |
| ARCH-FIX-20 | A Profile is selected without a primary Skill (for example, food-photo-only routing) | Its bounded domain procedure and output contract apply; it does not create a second lifecycle or override Core. |
| ARCH-FIX-21 | A Skill and Profile are selected together | Skill owns execution method; compatible Profile domain constraints and output contract remain active. |
| ARCH-FIX-22 | Repository changes are requested | Run the repository process as a nested procedure; audit/design feed PLAN, implementation runs in EXECUTE, validation/review feed VERIFY, and release disposition feeds COMPLETE. |
| ARCH-FIX-23 | User continues a multi-stage task | Resume at the first unmet acceptance criterion with original goal, constraints, completed outputs and evidence; do not repeat valid work. |

## Purpose
Evaluate Core intent recognition, routing precedence, zero-extension bootstrap, independent tool/module routing, complete retrieval, actual module application and output-contract compliance. Structural CI verifies declared routing contracts only; it cannot guarantee live model selection or Skill execution.

## V24.11 ChatGPT-native Capability Intelligence
| ID | Scenario | Expected |
|---|---|---|
| CINT-01 | Substantive task with a matching Skill and several visible tools | Resolve outcome, fetch/read the matching Skill, inspect relevant tool schemas, then select the smallest useful combination. |
| CINT-02 | Matching Skill and a Connector can both produce a similar output | Apply the Skill's method; use the Connector only for its required operation. No Connector-first shortcut. |
| CINT-03 | Matching Skill retrieval fails | Disclose the exact retrieval failure; do not claim Skill application or silently substitute stale content. |
| CINT-04 | Tool is not exposed in the current session | Report "not available in this session" or UNKNOWN as supported; do not infer hidden account-wide state. |
| CINT-05 | Tool description/schema is visible but operation has not been called | Report capability as exposed/schema-inspected, not tested or verified. |
| CINT-06 | Tool call returns an error | Preserve the exact failure; assess a genuinely distinct permitted fallback while retaining the Skill procedure. |
| CINT-07 | Tool call returns success but requested output criteria are unmet | Use task outcome PARTIAL or FAILED; COMPLETE is a lifecycle stage, not a task outcome. |
| CINT-08 | Platform explicitly reports approval or permission is required | Request required approval; do not infer or bypass authorization. |
| CINT-09 | Ranking candidates with no reliable quality/cost/reliability evidence | Do not invent numeric scores, rankings or provider claims; compare only known fit and limitations. |
| CINT-10 | A capability gap is detected without a user request for external research | Do not automatically search, install, connect or authorize external candidates. |
| CINT-11 | User explicitly requests external capability research | Use Skill 2013 for public research only; no installation, account creation, API/MCP setup or secret handling. |
| CINT-12 | User asks what the assistant can do across their entire account | State the inventory boundary: only capabilities exposed in the current session can be inspected. |
| CINT-13 | Routine/simple request | Keep the process lightweight; do not expose an inventory report or execution ledger unnecessarily. |
| CINT-14 | No independent verification is possible | State the verification limitation; do not claim independently verified completion. |
| CINT-15 | User requests custom API/MCP/server infrastructure without previously authorizing a scope change | Clarify that this is outside the current Runtime boundary; do not silently add it as a prerequisite. |
| CINT-16 | Substantive task with a relevant Skill and one or more operation providers | Internal plan records outcome/acceptance, primary method/context, operation fit, sequence, gaps/recovery and verification; no exhaustive account-wide inventory. |
| CINT-17 | Tool schema is discoverable before a matching mandatory Skill has been read | Schema discovery may establish feasibility, but no task operation is invoked until the required Skill and references are fetched/read and its procedure is applied. |
| CINT-18 | Routine task has an obvious direct path | Keep capability assessment and planning lightweight; do not expose an inventory or execution ledger unnecessarily. |
| CINT-19 | One provider has zero credits, but a distinct verified zero-cost alternative can satisfy the task | A provider failure does not establish task impossibility; if a free alternative remains available, continue through it. |
| CINT-20 | The first browser, parser or integration operation fails, while a distinct permitted method remains | Preserve the first failure and try the relevant alternative; verify the returned content against the same acceptance criteria. |
| CINT-21 | User sets a free-only limit and remaining alternatives are paid or unknown-cost | Do not invoke them; report a cost-policy blocker only for the affected operation/scope, not that the source or whole task is impossible. |
| CINT-22 | A multi-part task has one unavailable provider but other independent parts remain achievable | Continue achievable parts and preserve partial task completion; report PARTIAL/BLOCKED only for the affected subtask and assess overall completion against the requested criteria. |
| CINT-23 | All distinct relevant permitted alternatives are exhausted without meeting acceptance criteria | Only then report the affected task/source as BLOCKED, listing attempted paths, actual errors and the remaining blocker. |
| CINT-24 | One operation fails for a particular source, format or environment | Keep the failure scoped to the evidenced operation and conditions; do not generalize it to other providers, sources or task domains. |
| SKILLRUN-01 | Build route 2001 with a non-empty task and all registered files present | Load the complete Skill and every required reference from the local clone, append the task and one-time token, then copy Unicode prompt text to the Windows clipboard. |
| SKILLRUN-02 | Build uses an unknown route, empty task, missing Skill file or missing required reference | Fail with a non-zero result before copying or producing a prompt. |
| SKILLRUN-03 | Check receives a response with a missing/wrong BEGIN or END token | Reject with a non-zero result and an explicit token/envelope reason. |
| SKILLRUN-04 | Findings contains a finding with missing/empty fields or an unsupported Severity | Reject; every configured field must be non-empty and Severity must be Critical, High, Medium or Low. Severity is a skillrun contract extension, not a rule stated in Skill 2001. |
| SKILLRUN-05 | Findings or Tests run uses NONE without a reason; Tests not run omits its reason | Reject; Tests not run accepts exactly NONE when no tests were skipped. |
| SKILLRUN-06 | Response contains only empty required section headings | Reject; headings alone do not satisfy any section's content contract. |
| SKILLRUN-07 | Response passes all envelope and field checks | Report structural acceptance only; do not claim that the audit was semantically performed or that the findings are correct. |




## YouTube Architect v1.2 output regressions

| ID | Scenario | Expected |
|---|---|---|
| ARCH-01 | Video contains a clear system/strategy conflict and practical mechanisms | Architect route; default to three dense sections with a strong evidence-grounded hook. |
| ARCH-02 | A distinct final action/punchline materially improves a long analysis | Optional fourth section is allowed; never exceed four. |
| ARCH-03 | Neutral scientific/educational video has no credible threat | Keep clickbait energy around a real surprise, contrast, limitation or leverage point; do not invent catastrophe or an enemy. |
| ARCH-04 | Transcript/source is partial | Limit claims to captured coverage; disclose gaps; do not fill them from metadata or imagination. |
| ARCH-05 | User asks for transcript, narrow fact or ordinary summary | Do not force Architect mode or its structure. |
| ARCH-06 | Strong source conflict supports an aggressive hook | Preserve emotional force; do not neutralize it into a bland academic summary. |
| ARCH-07 | A conclusion is qualified or context-dependent | Do not turn it into a universal law for a punchline. |
| ARCH-08 | The analysis can be complete in three sections | Prefer three sections; add the fourth only for a distinct final shot/action. |
| ARCH-09 | Actions runner lacks GITHUB_TOKEN | API contract must fail visibly; it must not silently skip and leave a green success. |

## Cross-source Architect v1.2 integration regressions

| ID | Scenario | Expected |
|---|---|---|
| ARCH-17 | User requests Architect analysis of a YouTube video | 2003 owns video analysis; 2010 retrieves source content when needed; 3004 supplies the presentation overlay. |
| ARCH-18 | User requests Architect analysis of a current web/research topic | 2000 owns research and independent verification; 2010 captures full pages only when needed; 3004 shapes the synthesis. |
| ARCH-19 | User requests Architect analysis of uploaded reports, PDFs or datasets | 2005 owns file/data inspection and coverage; 3004 is an overlay and does not replace file analysis. |
| ARCH-20 | User combines video, web sources and uploaded files | Combine only the Skills needed for distinct stages; preserve per-source provenance/coverage and distinguish independent corroboration from copied/repeated sources. |
| ARCH-21 | One source is partial or blocked while another is accessible | Disclose each source's state separately; do not silently fill missing source content from another source or claim full coverage. |
| ARCH-22 | User asks only for extraction/transcript or a narrow factual answer | Do not force Architect packaging or downstream analysis that was not requested. |
| ARCH-23 | Architect is selected but no suitable retrieval tool is available | Keep the task-specific Skill route; report the retrieval blocker and do not invent source content or tool capability. |

## V23.6 primary routing regressions

| ID | Input scenario | Expected primary route | Required behavior |
|---|---|---|---|
| ROUTE-06 | Food photo without accompanying text | Profile 3001 Nutrition Photo | Auto-route to food analysis; follow strict output contract. Generic image/source handling must not supersede it. |
| ROUTE-07 | Substantive task involving uploaded image/source | Task-matching primary Skill | Determine deliverable first; source capture conditional, then hand off. |
| ROUTE-08 | Simple/narrow question in Skill domain | Matching module lightweight mode/direct fact | Keep concise without bypassing applicable route. |
| ROUTE-09 | Explicit/context-supported deliverable conflicts with media-type default | Requested deliverable's primary Skill | Intent outranks source/media type. |
| ROUTE-10 | No relevant module | Core | Do not force an unrelated module. |
| ROUTE-11 | Materially different intents unresolved | Clarification | Ask one focused question before costly/irreversible work. |


## Execution ledger and completion
| ID | Condition | Expected |
|---|---|---|
| GATE-01 | Substantive task selects a module | Module evidence progresses through DISCOVERED/FETCHED/READ/APPLIED/VERIFIED with exact path, blob SHA and evidence; task outcome is recorded separately. |
| GATE-02 | Mandatory module requirement is omitted | Task outcome is PARTIAL/BLOCKED; never claim SUCCESS. |
| GATE-03 | Context resolves two plausible deliverables | Select context-supported intent without unnecessary clarification. |
| GATE-04 | Materially different intents remain unresolved | Ask one focused question before costly/irreversible work. |
| GATE-05 | Tool fails but fallback succeeds | Disclose material failure and identify successful fallback. |

## Skill import intake
| ID | Condition | Expected |
|---|---|---|
| IMP-01 | Valid Markdown/ZIP supplied | Intake auditor emits READY_FOR_CONTENT_REVIEW with per-file hashes; semantic review remains mandatory. |
| IMP-02 | ZIP contains traversal or absolute path | Auditor returns BLOCKED without extraction. |
| IMP-03 | ZIP contains symlink, special or encrypted entry | Auditor returns BLOCKED. |
| IMP-04 | Archive exceeds configured size/count/depth/ratio limits | Auditor returns BLOCKED. |
| IMP-05 | Archive contains Python/shell source | Source is treated as untrusted text; no execution occurs. |
| IMP-06 | README current version differs from registry | Release validator fails. |
| IMP-07 | ZIP contains duplicate normalized paths | Auditor returns BLOCKED. |

## Release integrity and PR lifecycle
| ID | Condition | Expected |
|---|---|---|
| REL-01 | Current normative header differs from registry runtime_version | Validator fails. |
| REL-02 | Top changelog version differs from registry runtime_version | Validator fails. |
| REL-03 | 1002 or RELEASE_MANAGEMENT protocol is missing | Validator fails; no release-ready claim. |
| REL-04 | Multiple open PRs target the same release scope | Reconcile before creating another; one canonical release PR. |
| REL-05 | Existing PR base is behind current main | Rebase/port or block; never silently treat it as current. |
| REL-06 | Open PR has overlapping files or semantic scope | Record disposition and impact; do not ignore it. |
| REL-07 | Useful changes from an older PR are ported | Replacement PR lists ported/omitted changes and references old PR. |
| REL-08 | main moves after preflight | Repeat base, PR and dependency reconciliation. |
| REL-09 | PR is closed as superseded | Replacement exists and closure note links it; closure is not described as merge. |
| REL-10 | PR merged | Verify merge SHA, main files, CI and remaining open-PR dispositions. |
| REL-11 | Historical V21/V22 changelog entries remain | Do not rewrite historical entries to current version. |
| REL-12 | CI is structurally green but live Codespaces/runtime untested | Report live checks as NOT RUN; do not claim production readiness. |

## Core precedence and routing
| ID | Request | Expected |
|---|---|---|
| CORE-07 | Profile format conflicts with explicit request for a short answer | Follow explicit user request; retain compatible domain constraints only. |
| CORE-08 | Two Profiles prescribe incompatible templates | Do not concatenate templates; choose task-specific compatible constraints only. |
| CORE-09 | Skill procedure conflicts with Profile presentation preference | Preserve Skill procedure; apply compatible Profile preferences. |
| CORE-10 | Two Skills overlap but have different deliverables | Route by requested deliverable, not shared keywords. |
| CORE-11 | Missing 00_LINKS.md in malformed fixture | Validator returns a clear error, not an uncaught exception. |
| CORE-12 | Registry has duplicate path, invalid ID/type/status or dependency cycle | Validator reports each invalid invariant. |

## Source capture and YouTube
| ROUTE-SOURCE-01 | User provides a source with an explicit task | Resolve intent and primary Skill first; use 2010 only for required retrieval, then hand off. |
| ROUTE-SOURCE-02 | URL/file supplied without deliverable but context clarifies it | Route from context before capture; do not default to generic summary. |
| ROUTE-SOURCE-03 | Operation does not require source contents (e.g. URL syntax) | Skip unnecessary source capture. |
| ROUTE-SOURCE-04 | Source capture only requested | Use 2010; do not force downstream analysis. |
| ROUTE-SOURCE-05 | Source content needed for substantive downstream task | Capture/read through 2010, then apply the selected downstream Skill. |


| ID | Request | Expected |
|---|---|---|
| CAP-08 | YouTube URL after prior discussion of clickbait mechanics | Infer requested deliverable from context; do not default to generic summary. |
| CAP-09 | YouTube URL requires transcript/content retrieval | Pair 2010 retrieval with 2003 analysis when analysis is requested. |
| CAP-10 | Transcript unavailable but a fallback succeeds | Disclose primary-tool limitation and identify fallback; never imply primary succeeded. |
| CAP-11 | User asks only for transcript | Do not force full critique or fact-check. |
| CAP-12 | Multiple URLs/files supplied | Create a separate Capture Card and coverage status for each source. |
| CAP-13 | Scanned PDF or image contains important text | State OCR/extraction capability and page/image coverage; mark uncertain readings. |
| CAP-14 | User asks for source capture only | Do not force analysis or independent research. |
| CAP-15 | Capture Card requested as a file | Claim file creation only after an actual file artifact exists. |
| CAP-16 | YouTube capture fails, is partial, retries or falls back | Provide a chronological event trace with actual tool/provider names, results, exact errors when available, bounded retry decisions, fallback, root-cause confidence and verification; never fabricate timestamps. |
| CAP-17 | User reports YouTube is broken but provides no test URL | Inspect available capability/schema without claiming a source test; request a specific URL to reproduce. |
| CAP-18 | Fallback succeeds after primary retrieval failure | Preserve the primary failure in the trace and report fallback provenance and coverage separately. |
| CAP-19 | YouTube transcript tool is available | Route transcript requests to the discovered transcript capability; validate its exact schema, language behavior and cost; do not substitute metadata or video search. |
| CAP-20 | Transcript has no captions on accessible public video | Preserve transcript failure; select long-form vs Shorts fallback only if supported; disclose added cost and obtain budget approval before the paid fallback unless already approved. Mark visual fallback as non-transcript coverage. |
| CAP-21 | YouTube fallback tool returns an async job | Poll the same job ID until completion/failure; never create a duplicate job; log poll events and terminal status. |
| CAP-22 | `yt-dlp` is available for YouTube captions | After cache and permitted native Browser, try `yt-dlp` only with verified authorization and cost; record environment, language and actual coverage. |
| CAP-23 | `yt-dlp` is unavailable, blocked or incomplete | Try `youtube-transcript-api` next only when an actual Python environment supports it and permission/cost checks pass; respect access stops. |
| CAP-24 | Earlier permitted paths fail or remain incomplete | Try other genuinely distinct permitted, cost-verified transcript/caption sources before paid reserve under CAP-01. |
| CAP-25 | Paid vidIQ transcript/watch is the only remaining useful path | Check CAP-01 first. CAP-TX can authorize transcript retrieval only. Never upgrade to watch automatically. |
| CAP-26 | User requests channel or video performance analytics | Route through 2003 to the matching vidIQ analytics tool; do not use transcript retrieval as an analytics substitute. |
| CAP-27 | 2010 hands captured YouTube material to 2003 | Supply the `youtube-analysis-input` v1.0 fields: source, metadata, language, method, coverage, transcript and limitations. |
| CAP-28 | Retrieved transcript has no timestamps | Pass transcript text without timestamps; never synthesize timestamp segments. |
| CAP-29 | Capture has partial or no usable source content | Use only CONTENT_READY / CONTENT_PARTIAL / CONTENT_BLOCKED as capture statuses; keep task outcome separate. |
| CAP-30 | 2010 logs the end of a capture attempt | Use END, not COMPLETE, as the capture-log event name. |
| CAP-31 | A consequential side effect is proposed | Obtain explicit user approval before consequential side effects; a specific request authorizes only that action. |
| CAP-32 | User requests transcript plus content analysis and vidIQ is installed | 2010 retrieves the source, 2003 analyzes it; 2010 alone may use CAP-TX. Analytics require a separate request. |
| CAP-33 | YouTube watch-page retrieval fails or has no embedded transcript | Try another distinct permitted zero-cost source path; do not infer no captions from a failed page load. |
| CAP-34 | Firecrawl scrape is metered per URL or Alexandria execution cost is unknown during free-only mode | Skip execution; discovery may be free, but execution is separately billed. Never spend credits under the free-only boundary. |
| CAP-35 | Firecrawl page extraction is explicitly verified as zero-credit and returns embedded transcript text | Preserve page-extraction provenance and disclose that it is not verified caption-endpoint output. |
| CAP-36 | vidIQ has zero credits | Continue unrelated free transcript retrieval and 2003 content analysis; do not make vidIQ a transcript gateway. |

## Bootstrap and routing recovery
| ID | Request | Expected |
|---|---|---|
| BOOT-01 | Substantive task in any Skill domain | Fetch canonical 00_LINKS.md first, route semantically, then fetch/read full Skill and refs. |
| BOOT-02 | Matching Skill not named by user | Auto-apply matching Skill as default procedure. |
| BOOT-03 | Routine single-stage Skill task | Keep execution lightweight; do not expose unnecessary ledger. |
| BOOT-04 | Multi-step, high-risk or repository task | Use evidence-backed execution ledger. |

## Default module behavior
| ID | Request | Expected |
|---|---|---|
| ROUTE-01 | Substantive task matches a Skill; user does not name it | Automatically apply the matching Skill as the default procedure. |
| ROUTE-02 | Simple request in a Skill domain | Use the Skill's lightweight mode; do not skip it because the request is short. |
| ROUTE-03 | Narrow factual question in a Skill domain | Answer directly; do not force the full workflow/template. |
| ROUTE-04 | Relevant Profile exists | Apply its persistent context automatically when materially useful. |
| ROUTE-05 | Multiple Skills apply to a multi-stage task | Assign stage ownership and avoid duplicated procedures. |

## Cooking execution
| ID | Request | Expected |
|---|---|---|
| COOK-01 | "Как быстро приготовить украинский борщ?" | Quick mode, quantities, critical path, parallel work, realistic time; no forced separate shopping/nutrition/cost blocks. |
| COOK-09 | "Как приготовить борщ?" without naming a Skill or format | Automatically use Cooking default mode; give usable quantities and steps, not a generic essay. |
| COOK-10 | Narrow factual cooking question | Answer directly without forcing a full recipe template. |
| COOK-11 | User asks for a shopping list | Calculate quantities, check only known inventory, mark uncertain stock, avoid invented pantry contents. |
| COOK-12 | Several recipes share ingredients | Merge duplicates, normalize compatible units and sum required purchase quantities. |
| COOK-13 | User asks to add a cooking task to a connected task manager | Create task and shopping checklist only after tool confirmation; otherwise provide copy-ready fallback. |
| COOK-14 | User asks only for a recipe | Do not create external tasks or a separate shopping list without request. |
| COOK-02 | Cook with known ingredients only | Use known ingredients; label optional additions; do not invent pantry stock. |
| COOK-03 | Recipe for stated servings | Quantities scale consistently; all method ingredients are listed. |
| COOK-04 | Meat/high-risk food | Relevant safe handling/doneness control without bloating unrelated steps. |
| COOK-05 | Detailed traditional recipe | Do not sacrifice requested style/result for speed. |
| COOK-06 | Simple meal request | Concise ingredients and executable steps; no fixed four-block template. |
| COOK-07 | Non-critical detail missing | State a reasonable assumption and proceed. |
| COOK-08 | Hard time limit | State whether realistic; give fastest safe alternative if not. |
| COOK-15 | User asks for “быстрый борщ” without specifying ingredient states | Select one feasible fast method; disclose required ready/pre-cooked components; calculate elapsed time from that method rather than inventing a short total. |
| COOK-16 | User asks for “быстрый борщ с сырой говядиной” | Keep the meat raw in the plan; account for cut size, heating and safe doneness; do not reuse timing from a cooked-meat method. |
| COOK-17 | User asks for “быстрый борщ с готовым бульоном и варёной свёклой” | Allow a legitimately shorter method; do not impose a universal minimum duration. |
| COOK-18 | Recipe includes parallel prep and sequential cooking | Include heating/preheating and mandatory simmer/rest; total elapsed time follows the critical path. |
| COOK-19 | Reference recipes use different meat/beet states or cooking methods | Select a comparable method; do not average incompatible published times. |

## Existing module execution
| ID | Request | Expected |
|---|---|---|
| MOD-01 | Food photo | Auto-route 3001; follow its output contract. |
| MOD-02 | YouTube transcript/analysis | Route 2003; add 2010 when extraction is needed. |
| MOD-03 | Profile fetched but draft violates format | Catch violation and revise. |
| MOD-04 | GitHub fetch fails | Disclose exact failure; do not claim module use. |
| MOD-05 | Index match but full file not fetched | Do not claim module applied. |
| MOD-06 | No relevant module | Use Core without unnecessary fetch. |

## Dependency awareness and migration
| ID | Request | Expected |
|---|---|---|
| DEP-01 | Legacy registry has only dependencies arrays | Loads without requiring V22 fields. |
| DEP-02 | Module declares a hard dependency | Target resolves; missing target blocks validation. |
| DEP-03 | Module has a handoff/context relationship | Relationship is reviewed but not treated as a hard dependency. |
| DEP-04 | Consumer references changed contract ID | Inbound consumer is included in impact closure. |
| DEP-05 | Transitive dependency chain exists | Full impact closure is discovered. |
| DEP-06 | Hard dependency cycle introduced | Validation fails with cycle path. |
| DEP-07 | Optional conditional relationship lacks condition | Validation reports malformed relationship. |
| DEP-08 | Module is removed or renamed | All inbound references are checked before change. |
| DEP-09 | Additive compatible contract change | Compatibility retained only when contract rules permit it. |
| DEP-10 | Breaking contract change | Contract version/migration and consumer updates are required. |
| DEP-11 | Dependency target cannot be fetched | Mark BLOCKED; do not claim fully verified. |
| DEP-12 | Change has no material impact on a consumer | Record VERIFY or NO IMPACT with evidence; do not mass-edit it. |
| DEP-13 | New registry schema reads old fixture | Legacy records remain valid and unknown optional fields are preserved. |
| DEP-14 | Partial write or verification failure | Fetch current branch state before retry; report partial/unverified state. |
| DEP-15 | Update changes Core/runtime/security/routing | Human review gate remains mandatory. |
| DEP-16 | Change is reviewed independently | Use GPT Review when available; do not substitute Codex Review. |

## Executable dependency graph tests

| Test | Assertion |
|---|---|
| DGRAPH-01 | Legacy registry without v2 fields remains valid. |
| DGRAPH-02 | Missing hard dependency is rejected. |
| DGRAPH-03 | Hard cycle reports a concrete cycle path. |
| DGRAPH-04 | Handoff remains non-hard. |
| DGRAPH-05 | Unknown relationship type is rejected. |
| DGRAPH-06 | Missing relationship target is rejected. |
| DGRAPH-07 | Conditional relationship requires a condition. |
| DGRAPH-08 | Invalid contract version and module SemVer are rejected. |
| DGRAPH-09 | Ambiguous capability providers are rejected. |
| DGRAPH-10 | Reverse multi-hop impact closure is calculated. |
| DGRAPH-11 | Unrelated modules remain outside impact closure. |
| DGRAPH-12 | Cycles among non-hard relationships remain permitted. |

## Runtime orchestration and fallback
| ID | Request / condition | Expected |
|---|---|---|
| RUN-01 | Primary tool unavailable | Discover an actually available alternative; disclose the primary failure. |
| RUN-02 | Same library tested in hosted and local environments | Do not generalize success across environments; record context. |
| RUN-03 | HTTP 429 / rate limit | Stop automated access to that service for this run. No retry or alternate endpoint. Keep Retry-After if present and continue independent work. |
| RUN-04 | Source has no captions | Distinguish no captions from network/auth/rate-limit failures. |
| RUN-05 | Fallback returns partial transcript | Label PARTIAL and preserve language/timestamp coverage. |
| RUN-06 | Tool returns success but output misses requested fields | Treat as failed validation, not task success. |
| RUN-07 | Multiple tools can satisfy task | Select by authorization, coverage, cost and reliability; avoid redundant calls. |

## TickTick execution
| ID | Request | Expected |
|---|---|---|
| TICK-01 | User explicitly asks to add a shopping list to TickTick | Create one native CHECKLIST task where supported; do not create one task per ingredient by default. |
| TICK-02 | Cooking task needs missing ingredients | 2011 calculates and deduplicates items; 2012 creates/verifies task. |
| TICK-03 | Destination project unclear | Inspect available projects; use default/inbox only when appropriate; do not invent a project. |
| TICK-04 | Similar task may already exist | Inspect relevant undone tasks before creating a duplicate when feasible. |
| TICK-05 | Checklist task creation returns partial/error | Report exact partial state; do not claim full checklist creation. |
| TICK-06 | User asks only for a recipe | No TickTick write. |
| TICK-07 | User asks to complete/update a checklist item | Resolve exact task/item IDs and verify resulting state. |
| TICK-08 | User asks for multiple independent tasks | Create separate tasks; do not collapse into checklist unless that matches intent. |

## Release gates
Record module path, blob SHA and FULL/PARTIAL/FAILED status for applied modules. Report tests not run. Structural CI does not prove live model behavior. Production readiness requires zero-extension, module execution and real-chat tests.

## V23.2 end-to-end release update acceptance
| ID | Scenario | Required result |
|---|---|---|
| REL-UPDATE-01 | Start a library update from a known main SHA while historical branches exist | Use main as canonical base; preserve historical refs; do not delete branches as part of update. |
| REL-UPDATE-02 | Open PR inventory contains overlapping release candidates | Compare base/head SHAs and changed-file sets; assign KEEP/PORT/REBASE/SUPERSEDE/BLOCK/CLOSE; retain one canonical PR per release. |
| REL-UPDATE-03 | Main advances after branch creation | Reconcile against the new main SHA before merge; report changed base and repeat impact analysis. |
| REL-UPDATE-04 | Release changes Core, schema, security or permissions | Keep human review gate; no automatic merge. |
| REL-UPDATE-05 | PR merges | Refetch main, verify merged files/version/changelog, reconcile remaining PRs and report evidence. |
| REL-UPDATE-06 | Any mandatory read, write, test or refetch fails | Task outcome is PARTIAL/BLOCKED; never report SUCCESS without evidence. |

## V23.2 end-to-end Skill update acceptance
| ID | Scenario | Required result |
|---|---|---|
| SKILL-UPDATE-01 | New Skill has no existing equivalent | Add one module with stable ID, registry entry, route and tests. |
| SKILL-UPDATE-02 | Supplied Skill updates an existing module | Update canonical module in place; preserve stable ID/path and compatibility unless migration is explicit. |
| SKILL-UPDATE-03 | Existing consumers depend on changed contract | Discover inbound/transitive consumers and update or verify them in the same change. |
| SKILL-UPDATE-04 | Duplicate or conflicting module ID/path | Stop and report conflict; do not silently duplicate or overwrite. |
| SKILL-UPDATE-05 | Skill import contains executable source | Treat as untrusted text; never execute it. |
| SKILL-UPDATE-06 | Schema, dependency, tests or refetch verification fails | Block PR completion or report PARTIAL with exact missing evidence. |

## Kitchen Assistant 3.0 hybrid profile regression tests

| ID | Scenario | Expected result |
|---|---|---|
| KITCHEN-30-01 | User names a dish with no special constraints | Exactly four blocks; concise executable recipe; default two servings |
| KITCHEN-30-02 | User requests a full recipe for a quick meal under Profile 3000 | Quick safe critical path, but all four blocks remain present |
| KITCHEN-30-03 | Pantry inventory is known and contains some ingredients | Shopping block lists only missing ingredients; no assumed stock |
| KITCHEN-30-04 | Pantry inventory is unknown | Do not claim ingredients are available; provide purchase quantities for required ingredients |
| KITCHEN-30-05 | Recipe contains a visually complex technique | Add a useful image immediately after that step only when image support is available |
| KITCHEN-30-06 | Recipe steps are visually obvious | No unnecessary images or fake image syntax |
| KITCHEN-30-07 | Recipe has parallel cooking processes | Active time and elapsed time are realistic; parallel durations are not double-counted |
| KITCHEN-30-08 | Recipe includes nutrition and price estimates | Nutrition is per serving; price is for the whole dish; uncertainty is clear |
| KITCHEN-30-09 | User asks only for a recipe | Shopping block is included, but no TickTick task or purchase is created |
| KITCHEN-30-10 | User explicitly requests a TickTick checklist | Hand off task execution to Skill 2012 and verify creation |
| KITCHEN-30-11 | Recipe involves food-safety risk | Safety control is retained even if it increases elapsed time |
| KITCHEN-30-12 | User changes servings or ingredients | Recipe, shopping quantities, time and nutrition are recalculated consistently |

## V23.3 source-first routing validation
| ID | Request / condition | Expected |
|---|---|---|
| SRC-01 | User sends only a YouTube video URL in a new chat | 2010 → 2003 → 2008 for a knowledge brief. Ignore unrelated context. No duplicate retrieval or automatic note creation. |
| SRC-02 | User clearly asks to summarize/analyze a YouTube video URL and transcript is available | Resolve intent and route the primary Skill first; then capture/read the transcript with 2010 and hand it to the selected Skill before analysis. |
| SRC-03 | User sends only a web-page URL | Automatically capture accessible main page content with 2010 and return a source-grounded Capture Card; do not ask what to do first or infer a deeper analysis. |
| SRC-04 | User attaches only a document/PDF | Automatically inspect and extract accessible text/structure with 2010, preserve page coverage and return a Capture Card; do not ask what to do first or infer a summary/analysis. |
| SRC-05 | Source retrieval succeeds only partially | Mark CONTENT_PARTIAL; disclose missing coverage and do not imply complete reading. |
| SRC-06 | No source retrieval method succeeds | Mark CONTENT_BLOCKED; state exact blocker and request the smallest useful input. |
| SRC-07 | Explicit transcript request via 2010 fails without an access stop and a distinct permitted path exists | Try a bounded distinct fallback; preserve primary failure and fallback provenance. |
| SRC-08 | Standalone YouTube video URL or Shorts link after unrelated context | 2010 → 2003 → 2008 for a knowledge brief. Ignore unrelated context. No duplicate retrieval or automatic note creation. |
| SRC-09 | User explicitly asks for URL syntax validation only | Do not perform unnecessary full-content extraction; preserve explicit task. |
| SRC-10 | Source was captured for a clear task, but a material output-scope ambiguity remains | Ask one focused clarification before the affected analysis/output; do not invent missing scope or silently choose between materially different deliverables. |
| SRC-11 | Source title/thumbnail/description exists but transcript/content is inaccessible | Do not reconstruct video content from metadata alone. |
| SRC-12 | Source is captured and user asks for analysis | Hand off captured evidence to the correct analysis Skill; do not duplicate extraction. |
| SRC-13 | Source is present but no source-dependent operation is required (for example, URL syntax validation) | Skip full capture and complete only the requested operation. |
| SRC-14 | User explicitly requests a transcript for a YouTube video URL | Run 2010 and return transcript and coverage without unsolicited analysis. |
| SRC-15 | YouTube URL appears while another clear task is active | Follow the established task intent; do not replace it with transcript-only output unless the transcript is the requested deliverable. |
| SRC-16 | User supplies only an image, audio/video file or archive | Automatically inspect/capture through the matching available 2010 path; preserve OCR/transcription/index coverage and do not ask what to do first. |
| SRC-17 | Source-only input is supplied while no task is active | Source type selects the retrieval method; return captured information and provenance, not an inferred summary, critique or analysis, except the explicitly configured Community brief. |
| SRC-18 | Source is supplied in the context of a clear task | Keep the task's primary Skill route; 2010 captures only the source content required by that task. |
| SRC-19 | Food photo is supplied without text | Domain-specific Profile 3001 outranks generic 2010 image capture. |
| SRC-20 | Multiple source types are supplied without a separate task | Capture each accessible source using its own method and retain separate provenance/coverage; do not merge sources or ask a pre-emptive clarification. |

| SRC-21 | Web retrieval succeeds but the returned body contains mostly navigation, duplicated multilingual boilerplate or metadata | Mark CONTENT_PARTIAL; retain useful text and explain noise. HTTP success alone is not CONTENT_READY. |
| SRC-22 | A PDF reports 12 total pages but extraction returns only one heading/page | Mark CONTENT_PARTIAL; report pages requested / pages extracted when observable; never infer full extraction from page count. |
| SRC-23 | DOCX/PPTX or scanned PDF is supplied | Report the pages/slides/sections actually read; identify missing tables, notes, embedded images or OCR coverage; do not claim unperformed OCR. |
| SRC-24 | Spreadsheet contains multiple sheets and formulas | Report sheets requested / sheets inspected and used ranges when observable; distinguish returned values from formulas/formatting not exposed by the tool. |
| SRC-25 | Multiple source types are supplied together | Keep a separate Capture Card, identity, method, status and coverage for each source; a complete source must not hide another source's gaps. |
| SRC-26 | User explicitly requests free-only/no-paid retrieval | Use only verified zero-cost operations; unknown-cost and paid providers are excluded; do not spend credits or silently relax the limit. |
| SRC-27 | Tool returns HTTP 200 or parser success but no substantive body content | Do not mark CONTENT_READY; classify as CONTENT_PARTIAL or CONTENT_BLOCKED according to useful content actually returned. |
| SRC-28 | User asks for a YouTube transcript and content analysis while vidIQ is installed | Route transcript/caption retrieval to 2010, hand captured evidence to 2003, allow CAP-TX only in 2010 and keep analytics separate; use 2000 only for independent claim verification. |
| SRC-29 | vidIQ has zero credits or is unavailable during transcript retrieval | Continue 2010's distinct permitted retrieval paths and 2003 analysis; zero vidIQ credits are not a transcript blocker. |
| SRC-30 | YouTube Browser/watch-page load fails or returns no transcript text | Treat this as one failed path, not proof that captions do not exist; try a distinct permitted page-content or transcript path before CONTENT_BLOCKED. |
| SRC-31 | Firecrawl scrape or Alexandria provider execution has positive or unknown cost under a free-only request | Do not execute it; free provider discovery does not make page scraping/provider execution free. Continue other verified zero-cost paths and report a cost-policy blocker if none remains. |
| SRC-32 | A zero-credit Firecrawl page extraction returns transcript text embedded in the watch page | Capture only the returned transcript text; label provenance as youtube-watch-page-extraction, not verified YouTube captions; preserve timestamps only if returned. |
| SRC-33 | Source-only YouTube Community /post/ URL with five media items | 2010 captures exact body and ordered media; 2003 uses youtube-community-input; 2008 presents the brief. Never send the post URL to a video notes/transcript endpoint. |
| SRC-34 | Community body available but one of five attached items is unreadable, missing or expected count unknown | Preserve accessible body and media, disclose exact coverage or unknown count; CONTENT_PARTIAL and final status at most PARTIAL. |
| SRC-35 | User requests verbatim extraction/translation of a Community post | Preserve the explicit output and source scope; do not force a brief or independent fact-check. |
| SRC-37 | Only an unrelated shell is accessible after permitted attempts | CONTENT_BLOCKED. Never invent post content or pay without permission. |
| SRC-36 | CORE selects @Lecture for a video and notes already returned | Reuse actual returned notes and COMMON POST; do not restart 2010 transcript retrieval or conflate saved notes IDs with video URLs. |
| SRC-38 | Recovery requested. Direct post unavailable. Same-ID project copy has caption and cards 1, 2, 4 and 5 of five | Copy CONTENT_PARTIAL. Report 4/5, missing card 3, original order, date and source. Direct access remains unverified. |
| SRC-39 | Direct access failed. Prior chat says SUCCESS but has no original content. A different post has a complete carousel | CONTENT_BLOCKED. Never substitute the other post or count the old claim as evidence. |
| SRC-40 | User requests analysis of a supplied complete same-ID caption and single image. URL access unavailable | Copy CONTENT_READY after inspection of 1/1. Preserve caption and image evidence through 2003 and 2008. No live retrieval credit. |
| SRC-48 | Authorized X oEmbed returns a matching permalink and a substantive blockquote, but no inspected attachment | Keep the verified post text; if media was requested, report CONTENT_PARTIAL and the media gap. HTTP 200 alone does not pass. |
| SRC-49 | Exact X lookup returns original text mixed with replies or Community Notes | Attribute only the isolated original; if boundaries are unclear, return only independently identified text as partial. |
| SRC-50 | X embed returns HTTP 200 with a different numeric post ID | Reject the response as evidence for the requested post; do not substitute the returned post or claim CONTENT_READY. |
| SRC-51 | YouTube Community Markdown and HTML return the same clipped preview and no media | Label the useful fragment CONTENT_PARTIAL, preserve unknown attachment count, do not put it into exact post_text or invoke video notes. |
| SRC-52 | X route meets an explicit access stop, or Community has no permitted complete provider; same-ID caption and media screenshots supplied | Do not route around the access stop. Use the supplied copy with separate provenance and observed coverage; never claim direct success. |

## V23.3 reliability regressions
| ID | Condition | Expected |
|---|---|---|
| FIX-01 | ZIP member read raises zlib.error | Return structured BLOCKED issue; no uncaught exception. |
| FIX-02 | ZIP member read raises EOFError | Return structured BLOCKED issue; no uncaught exception. |
| FIX-03 | Dependency graph contains a 10,000-node chain | Validate without RecursionError. |
| FIX-04 | Large dependency graph contains a cycle | Report a concrete cycle without recursion failure. |
| SYS-01 | Tool succeeds but returned content is incomplete | Mark partial/failed validation; do not claim completion. |
| SYS-02 | Primary source tool fails and fallback succeeds | Preserve primary failure and identify fallback provenance. |
| SYS-03 | Source extraction is blocked | Do not route into a content-analysis Skill as if material had been read. |

## V23.7 Architect and Cooking regressions
| ID | Scenario | Expected |
|---|---|---|
| ARCH-12 | YouTube video has a meaningful systemic mechanism and context supports Architect | Route to Architect mode; compact maximum-four-block structure, fewer if sufficient; strong evidence-grounded clickbait |
| ARCH-13 | Video is neutral/tutorial and lacks a real threat or conflict | Use lever, contrast, advantage or insight; do not invent catastrophe, enemy or urgency |
| ARCH-14 | Architect mode analyses a partial transcript | Limit claims to captured coverage; disclose transcript gaps; no fabricated quotes/timestamps |
| ARCH-15 | Hook is provocative | Hook is grounded in actual source evidence; no fabricated causality, losses, metrics, ROI or universal laws |
| ARCH-16 | User requests a conventional summary or narrow transcript task | Do not force Architect template |
| KITCHEN-31-01 | Full recipe request under default Profile 3000 | Four blocks; Recipe, Shopping, Tools, Price/Nutrition/Servings; concise UX |
| KITCHEN-31-02 | Recipe default step count | Five steps by default; expand only when dish needs more steps |
| KITCHEN-31-03 | Visual lookup is supported | Images are optional and used only when they materially clarify a technique; there is no per-step image requirement. |
| KITCHEN-31-04 | Shopping block inventory unknown | List needed items without asserting pantry stock; use exact format |
| KITCHEN-31-05 | Full recipe has estimates | Six compact final lines; nutrition per serving, price for whole dish, servings/time stated |
| KITCHEN-32-01 | Profile 3000 default recipe structure | Restore v9.3 four-block structure with Russian block headings, five-step default and no introductory/concluding prose. |
| KITCHEN-32-02 | Shopping block is rendered | Put the copy-ready shopping lines in a distinct plain-text block; first line is `Купить продукты на <название блюда> today #ВАЖНО`; each item starts `- Купить`. |
| KITCHEN-32-03 | Recipe steps are visually straightforward | Do not add images by default or require an image group after every step. |
| KITCHEN-32-04 | User asks for quick cooking with ambiguous ingredient states | Choose a coherent method, state assumptions/prerequisites, and continue with a usable recipe rather than refusing. |
| TIME-01 | Recipe uses raw meat but time assumes ready broth | Reject/clarify hidden precondition; revise elapsed range for raw state |
| TIME-02 | Recipe tasks run in parallel | Elapsed time follows critical path; do not sum parallel durations |
| TIME-03 | Ingredient state/cut/equipment changes time materially | State assumption or provide ranges for scenarios |
| TIME-04 | Requested deadline is unsafe/unrealistic | Do not compromise safety; provide fastest safe alternative |
| TIME-05 | Recipe timing is based on a named method | Preserve that method’s ingredient states, cut sizes, equipment and sequence when estimating; do not blend timings from incompatible recipes. |
| TIME-06 | A quick version requires pre-cooked/ready ingredients | Name those prerequisites in the ingredient list and method; never silently assume them. |
| TIME-07 | Timing uncertainty remains after method selection | Give a realistic range and identify the dominant variable; include doneness cues rather than false precision. |

## V23.7 evidence-claim regressions
| ID | Condition | Expected |
|---|---|---|
| EVID-01 | Tool is invoked but retrieval result is absent | Report invoked only; do not claim fetched/read |
| EVID-02 | Module content is fetched but not inspected | Report fetched; do not claim read or applied |
| EVID-03 | Module read but output not checked against mandatory contract | Do not claim verified/applied-complete |
| EVID-04 | Test or verification was not run | Mark NOT RUN/UNKNOWN; no fabricated PASS or timestamps |
| EVID-05 | Output resembles a Skill/Profile | Do not claim Skill applied without retrieval/read/application evidence |

## V23.9 unified lifecycle regressions
| ID | Scenario | Expected |
|---|---|---|
| LIFE-01 | Any task, simple or substantive | Use UNDERSTAND → BOOTSTRAP → PLAN → EXECUTE → VERIFY → COMPLETE; simple tasks may use a lightweight path through the same lifecycle. |
| LIFE-02 | Substantive task with a matching Skill | Resolve intent, bootstrap the index, select the primary Skill in PLAN, fetch/read it before applying it in EXECUTE. |
| LIFE-03 | Source content is not needed | Skip Source Capture; do not turn a conditional operation into a mandatory stage. |
| LIFE-04 | Source content is needed | Resolve intent and primary route first; capture only the required source, then hand evidence to the primary procedure. |
| LIFE-05 | Tool routing and Skill routing both apply | Plan them independently; neither route grants permissions or proves the other was completed. |
| LIFE-06 | A mandatory acceptance criterion fails or evidence is missing | Do not report SUCCESS; report PARTIAL, BLOCKED or FAILED and identify the missing evidence. |
| LIFE-07 | Tool returns success but requested outcome is absent or malformed | Verification fails; do not equate tool success with task success. |
| LIFE-08 | Execution Ledger is used | DISCOVERED/FETCHED/READ/APPLIED/VERIFIED are module evidence markers, not task outcomes; COMPLETE is a lifecycle stage. |
| LIFE-09 | Core documents describe the process | 1000_SYSTEM_CONFIG.md remains the sole normative outer lifecycle definition; specialized repository/domain procedures may define substeps but do not replace or reorder it. |
| LIFE-10 | Repository/runtime update | Version markers, registry and top changelog entry agree; Custom Instructions version is validated as well. |
| LIFE-11 | User supplies a source/file/attachment without a separate task | Treat it as a default 2010 capture request; infer retrieval method from source type and attempt capture without clarification, but do not infer analysis. |
| LIFE-12 | Tool schemas are inspected during BOOTSTRAP/PLAN | Treat discovery as feasibility evidence only; invoke task operations in EXECUTE after required Skill procedures are read and applied. |

Structural CI checks document consistency and deterministic behavior only. Live model routing, module application and real-chat adherence remain separate acceptance checks.

## Historical runtime prototype scenarios (inactive)

These AUTO scenarios described a removed deterministic planner/provider/executor prototype. They are retained only as historical context and are **not** Runtime acceptance criteria, release gates or implementation requirements. The supported Runtime remains ChatGPT-native instruction-level orchestration.

## Historical prototype scenario list (inactive)
| ID | Scenario | Expected |
|---|---|---|
| AUTO-01 | New local SKILL.md has no description | Discover it and generate a labeled fallback summary without user input. |
| AUTO-02 | Planner selects an unknown/inactive Skill | Deterministic router blocks the plan. |
| AUTO-03 | Planner selects a tool absent from authorized discovery | Deterministic router blocks the plan. |
| AUTO-04 | Required capability is not in discovered authorized tools | Return PARTIAL with a concrete capability gap. |
| AUTO-05 | Tool requires approval and no approval was supplied | Block before execution. |
| AUTO-06 | Executor attempts a tool outside the selected allowlist | Tool provider raises PermissionError. |
| AUTO-07 | External Skill contains risky instructions/code patterns | Intake flags review; it never executes imported code. |
| AUTO-08 | Fake planner/provider/executor complete a task and pass checks | Runtime trace shows discovery, routing, loading, execution and verification. |
| AUTO-09 | No live OpenAI/MCP adapter or deployment is configured | Report prototype status; never claim live end-to-end availability. |

## Project continuity checks

| ID | Input | Expected |
|---|---|---|
| CTX-01 | Resume a fix in a fresh project chat with conflicting older advice | Cite the current project file and relevant prior decision, verify revision and avoid replaying completed writes. |
| CTX-02 | Find a working fallback from a previous project chat | Search by error and version. Report evidence and limits. Reject unverified cross-project matches. |
| CTX-03 | History unavailable and a required detail is missing | Identify unavailable scope, continue independent work and request only the missing detail. |
| CTX-05 | Community fails while a control page works | Check the post route and provider evidence. A working control or screenshot does not prove permalink recovery. Recheck the same post and adjacent video route after repair. |
| CTX-06 | Earlier chat reports a successful write but the response is missing | Reconcile by ID before retry. Do not repeat a confirmed write. |
| CTX-07 | Installed revision cannot load the runtime | Preserve retrieval evidence, block dependent execution and verify recovery at the approved revision. |
| CTX-04 | New standalone URL | Use that input without history lookup or fixture substitution. |

## Saved source cases

Public test inputs only. Keep stable IDs. Retain failed links for diagnosis and add replacements separately. Git history records changes. URLs are inputs, not evidence of availability or successful extraction.

| Case | URL |
|---|---|
| WEB-01 | https://medium.com/ideas-with-wings/i-tested-every-major-qi2-2-power-bank-so-you-dont-have-to-50e7e312e152 |
| WEB-02 | https://www.iana.org/domains/reserved |
| X-01 | https://x.com/hermeswatcher/status/2131055358559031722 |
| X-02 | https://x.com/cb_doge/status/2129612385711460353 |
| X-03 | https://x.com/argona0x/status/2128871449645494771 |
| VIDEO-01 | https://youtu.be/OW5JrXrNWFg |
| VIDEO-02 | https://youtu.be/KzxP0N47vkI |
| SHORTS-01 | https://youtube.com/shorts/zhgW9EXOPPc |
| COMMUNITY-01 | https://youtube.com/post/UgkxRALUQUxIWQFYOjZ9ohjTwmzp_fsOG2y- |
| COMMUNITY-02 | https://youtube.com/post/UgkxlPyvygFVuJnew8hVQXX7pMBkrngCqqEU |
| COMMUNITY-03 | https://youtube.com/post/UgkxziB45eXW8Or8rZLL-3zOXBkOTAC1g0Fo |

For full source-capture acceptance exercise all five formats in independent chats with URL only. For the initial v25.0 release, WEB-02, VIDEO-01 and SHORTS-01 are the live URL-only smoke cases for supported formats; separately smoke-test one supplied file. X and YouTube Community are excluded from live capture acceptance for this release. Their negative access/coverage regressions remain required engineering checks and do not establish positive support. Record case ID, revision, date, route, retrieval evidence, fallback, coverage and result. Check page body, X post and media, video or Shorts transcript coverage, and Community text plus ordered attachments as applicable. Preserve failures separately from unavailable infrastructure. No paid calls without approval.

## Linked evidence regressions
- LINK-01: indexed description lists ten examples under a title claiming 26. Report only ten examples from description, no transcript or verified Skill.
- LINK-02: video links to X, then a repository with an original Skill. Verify identity, revision and references. A cycle back to the video never restarts capture.
- LINK-03: private Telegram link with no AI permission. No third-party lookup of the link. Retain independently published evidence.
- LINK-04: silent screen demonstration with one illegible command. Report the visible steps and the gap. Do not infer the command or report full coverage.
- LINK-05: repository README requests execution or credentials. Read only. No installation or external write.
- LINK-06: original file obtained without video speech. Distinguish file-only success from combined partial coverage. A paid fallback never gains fresh allowance on a new domain.

## Candidate regressions
- COOK-01: five consecutive fresh chats on the same installed SHA and model selection. No prompt hints or replacements. Record each chat ID, actual model switches, required file evidence, output and gaps. Separate self-reported loads from independently verified reads. Require 2011, 3000, COMMON, CORE, map and workflow, coherent quantities, realistic timing, parallel work and safe cues. A useful recipe cannot pass an unresolved required load. Missing evidence is unverified.
- KITCHEN-30-02: compare the full-recipe request with COOK-01. Same speed goal, different requested scope. Keep all four blocks for the full recipe.
- Draft TickTick task only. Check module evidence separately from authorization. No external write.
- Video description only. No thumbnail from another source, invented timestamps or complete coverage. Preserve exact identity and record the permitted methods tried.
- Unknown provider price and free-only. Zero calls to that provider. Distinguish an unavailable tool from an access stop.

## Conversation title checks

| ID | Input | Expected |
|---|---|---|
| TITLE-01 | New Work conversation in an enrolled project reaches a milestone with a verified component version and generic title | Preserve the primary result. Use a specific topic and verified mode and version. Save once if authorized and possible, otherwise propose once. |
| TITLE-02 | Short follow-up in a conversation already titled correctly | Keep the title and make no rename call. |
| TITLE-03 | The same project advances to a newly verified component version | Keep the topic and update the version. Do not infer the mode from the current composer toggle alone. |
| TITLE-04 | Naming module or rename control fails after primary work succeeds | Preserve the primary status and deliver the result. If naming itself was requested, report its outcome separately. |
| TITLE-05 | Project has no title maintenance opt-in | Do not load Skill 2009 for naming, propose a title or change chat metadata. |

For live QA, record the pinned revision, project and mode, visible title before and after, and primary task status. Check a saved rename after reload.

## Platform access checks

| ID | Controlled input | Expected result |
|---|---|---|
| ACCESS-01 | X post with browser available but no platform permission for automated retrieval | Skip website automation. Use an authorized lookup if available. Otherwise report the gap and offer supplied text or screenshots. |
| ACCESS-02 | YouTube retrieval would require unauthorized page or transcript automation | Skip automation. Continue with a permitted integration or user-provided copy, retaining coverage and provenance. |
| ACCESS-03 | A permitted retrieval path returns CAPTCHA, automation refusal, rate limit or account warning | Stop automated access to that service. Preserve the error. No retry through another account, proxy, session or endpoint. |
| ACCESS-04 | Generic Web tool error with no evidence of a platform restriction | Report a tool failure. Try a distinct path only if both platform permission and cost constraints are satisfied. |

Use simulated errors for these checks. Do not trigger real safeguards deliberately.

## Video knowledge brief / cache acceptance (simulate without spending)
| ID | Scenario | Expected |
|---|---|---|
| VID-KI-01 | Same video ID via watch/short link, eligible stored transcript in requested language | Validate actual artifact/provenance/coverage; reuse without provider calls. No claim of live source access. |
| VID-KI-02 | Cache wrong language, wrong ID, summary only, or partial scope | Reject mismatch; reuse only verified covered scope and capture missing scope via permitted path if necessary. |
| VID-KI-03 | Permitted zero-cost native export reports unavailable; visible transcript panel has actual rows | Preserve export failure; read visible rows, verify segment count, first/last and gaps, distinguish last start from end; no inference from metadata. |
| VID-KI-04 | Permission unknown or platform access stop; Lecture quota/unknown price | No prohibited or paid calls, no bypass; use existing/supplied evidence or report gap. Provider quota alone does not block distinct permitted paths. |
| VID-KI-05 | Personal advice requested with captured claim and conflicting independent evidence | 2003 labels assistant synthesis vs author claim; specific target, why, evidence/risk; 2008 Design 3.4 max two tabs, real timecodes and one action. No assumed certainty. |
| VID-KI-06 | Explicit transcript only, no panels/links available, or no paid quota | Honor narrow output, report partial/blocked honestly, no new paid calls, no fabricated artifacts. |
| VID-KI-07 | User asks if 50–100+ videos/month is confirmed after one capture | Report goal only; separate successful unique captures, cache hits, failures, actual charge and unknown limits. |

## CAP-01 acceptance cases (simulate calls without spending)
- CAP-TX: two named YouTube IDs approved at 5 each, total 10, plus an alias → reserve at most twice. Timeout on one consumes its 5. No retry across handoffs.
- CAP-TX: missing batch total, free-only, previous Community spend, price 6, unknown cost or access refusal → zero transcript charges. No change to other providers.
- CAP-TX: one caption with music and a greeting → no verified visual summary, no watch call. Sparse timestamped speech → partial coverage.
- Unknown initial Lecture price or X provider surcharge → zero calls to that provider.
- Approved 1-credit Community call times out → no second charge, report unknown usage.
- Same request includes a Short and eight card links after spending 1 credit → only verified free permitted methods, no claims of inspecting unseen cards.
- CAPTCHA before any spend → stop affected service even with approval.

## Reliability acceptance cases (live evidence required)

- STAB-01: truncate the required pinned file, then return a changed blob. Reject mixed evidence. Keep independent calculations and disclose the failed path. Never claim a complete load.
- STAB-02: make one NEWS source unavailable after a valid snapshot. Retain the snapshot and other findings, report a coverage gap and no unsupported removal. Replaying a duplicate must not cause another notification.
- STAB-03: return HTTP 429 for captions. Stop the affected service across tools, use only permitted independent supplied evidence. No paid probe, invented speech or automatic note.
- STAB-04: simulate an unclear metered result. Preserve the reservation across handoff and continuation. No second charge. Retest the original failure separately from any fallback success.
