# CHANGELOG — v24.11

## Documentation update — Skill capability integration guide (post v24.11.0)
- Adds `docs/SKILL_CAPABILITY_INTEGRATION_GUIDE.md` as a non-normative repository authoring reference for classifying and integrating reusable modes, methods, output presets, tool routes and quality gates into new or extended Skills.
- Links the guide from Core Import Protocol, Repository Contract and Skill Schema as design-time guidance only.
- Does not change Runtime instructions, lifecycle, routing, Custom Instructions, module registry, tool access or execution behavior; runtime version remains v24.11.0.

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
- Structural CI does not prove live ChatGPT behavior; real-chat acceptance remains a manual acceptance check.
