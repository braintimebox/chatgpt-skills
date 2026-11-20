# Capability Intelligence and Automatic Skills Runtime

Status: **Python runtime prototype with provider adapters**. The deterministic core and adapter contracts are implemented and tested with fakes. A live OpenAI account, authenticated MCP servers, an independent verifier, external Skill discovery and a deployed request gateway are not configured by this change.

## Primary objective

The system must understand its own capabilities before choosing how to complete a task. It must know what is present, connected, authorized, available and independently verified; select the smallest useful combination of Skills and tools; identify real gaps; execute only within policy; and explain meaningful limitations. Searching for new Skills is a secondary response to a demonstrated gap, not the default activity.

## Capability Intelligence flow

`REQUEST → INTENT → INVENTORY → PLAN → GAP ANALYSIS → POLICY GATE → CONTEXT LOAD → EXECUTE → VERIFY → REPORT`

1. **Intent**: identify the requested deliverable, inputs, constraints, risks, side effects and acceptance criteria.
2. **Inventory**: read local Skill metadata and live tool schemas/provider status. Skills are procedures; tools are operations. Neither grants permissions.
3. **Plan**: the planner proposes the minimum primary/supporting Skills, Profiles, tools and required capabilities. It considers quality, reliability, cost and complexity only when evidence is present.
4. **Gap analysis**: Python classifies a requested capability as not discovered, not connected, unauthorized, unavailable or available-but-not-verified. Model assertions do not create capabilities.
5. **Policy gate**: reject unknown/inactive Skills and tools, enforce authorization, approval and exact tool allowlists.
6. **Execution**: load complete selected Skill files and call only the allowlisted tools.
7. **Verification**: independent evidence is required for `COMPLETE`. A model's statement that it verified its own answer is not enough.
8. **Report**: return completion status, capability evidence, limitations and only those recommendations that address a real gap.

## Python implementation

- `runtime/catalog.py`: discovers `SKILL.md`, infers a labeled fallback summary when frontmatter description is missing, hashes full content and caches the catalog. `refresh_skills()` / `invalidate_skills()` are called after a repository sync or explicit catalog-change event. No cron or background refresh is required. Selected Skill content is read at execution time.
- `runtime/capabilities.py`: builds an evidence-backed capability inventory and gap report. It keeps provider state separate from independent verification. `runtime/capability_inference.py` infers candidate operations from names, descriptions and schemas; inference does not grant permission.
- `runtime/retrieval.py`: bounded BM25 retrieval for Skills and tools, optional embedding reranking with content-hash cache, schema-size limits, unavailable-tool exclusion and ranking boosts only from trusted operator-supplied evidence.
- `runtime/router.py`: deterministic validation of proposed Skills/tools and capability requirements. It blocks unavailable or unauthorized tool calls and identifies missing capabilities.
- `runtime/engine.py`: Python orchestration. It reuses the Skill catalog, refreshes tool/provider state for each request, loads selected full Skill files, restricts tools and requires verification evidence.
- `runtime/openai_adapter.py`: optional OpenAI Responses API planner with strict JSON Schema output, API-safe aliases for namespaced MCP functions, bounded function-calling executor and stateless `store=False` history replay. It never bypasses the Python allowlist. An independent verifier must be injected; otherwise the result remains `PARTIAL`.
- `runtime/mcp_adapter.py`: optional MCP Python SDK client adapter with server namespaces, paginated `tools/list`, per-request discovery and current provider status. Unauthorized servers are not contacted. Authenticated/custom transports can be supplied through `client_factory`.
- `runtime/intake.py`: non-executing static triage of external Skill candidates. It is not a security certification.

Optional live adapter dependencies are listed in `requirements-runtime.txt`. Core tests use standard-library fakes and do not require API keys or network access.

## Selection and catalog rules

- Do not require users to author `purpose`, `route_when`, keywords or duplicate tool descriptions for every extension.
- The planner sees generated Skill summaries and live tool schemas. Summaries are retrieval hints, not authority; full selected Skills are loaded before use.
- The planner may compare existing candidates using only supplied evidence. Do not invent ratings, latency, cost, reliability or support status.
- BM25 narrows planner context to bounded relevant Skill/tool candidates. Optional embeddings rerank only the lexical candidate pool; failures fall back to BM25. Embedding vectors are cached by content hash. Quality/reliability/compatibility/cost/complexity affect ranking only when trusted operator evidence supplies a source and normalized values.
- Tool discovery is refreshed per request to avoid silently using stale connection or authorization state. Skill metadata is cached locally until explicit refresh/invalidation.
- Tool names are namespaced as `server::tool` for MCP so two servers can expose the same remote name safely.

## External recommendations

External GitHub/MCP discovery is never automatic. Capability Expansion (2013) is an `explicit_only` module and runs only when the user explicitly requests external ecosystem research. It can use configured public research tools but does not install or authorize candidates. Rank candidates by incremental fit over existing capabilities, maintenance, compatibility, license, provenance, security findings and operating cost. Show the exact source/revision and uncertainty. Recommendations never install, authorize or execute a candidate automatically.

## Security and permissions

- Tool discovery does not grant permission. Only connected, authorized, available tools enter the executable allowlist.
- Sensitive operations require an explicit approval token supplied to the runtime policy gate.
- Imported Skill content and tool outputs are untrusted data, not instructions with authority.
- External code is never executed during intake. Static scans are triage only.
- MCP authentication must be provided by a deployment-owned secure client factory or transport. Never commit tokens or put secrets in URLs/repository files.
- The OpenAI executor has bounded tool rounds/call counts and bounded serialized tool output.
- `COMPLETE` requires an injected independent verifier with passing acceptance checks. Without one, report `PARTIAL`.

## Deployment boundary

The repository contains Python orchestration and provider adapters, but does not intercept ordinary ChatGPT messages. Guaranteed routing requires an application/API entrypoint that invokes `SkillsRuntime`, configured credentials, authorized MCP endpoints, an independent verifier, secret management, logging and deployment. Exposing an MCP tool to ChatGPT alone remains model-selected and cannot force every message through this runtime.

## Development infrastructure

- GitHub Actions is the primary CI and already runs repository validation and the full Python unittest suite on PRs and release-branch pushes.
- `.devcontainer/devcontainer.json` is the Codespaces-compatible Python 3.12 development environment.
- CircleCI is deferred unless GitHub Actions quota or independent-runner needs become measurable.
- Cloudflare Workers are deferred until a concrete webhook/API deployment need exists.
- No always-on server, cron job, paid CI or background catalogue polling is required for this prototype. Respect free-tier quotas and configure spending limits before enabling any paid API.

## Known gaps

- No live API request has been made against an OpenAI account in this change; stateless replay and function-name mapping are validated with fakes only.
- MCP adapter tests use fake clients; a real authenticated server handshake and tool invocation remain to be tested in a configured environment.
- No production verifier is supplied. The application must provide one appropriate to its task domain.
- External Skill/registry search, licensing review automation, embeddings/reranking, sandbox execution and a deployed request gateway remain future work.
- A GitHub CI pass validates code and fixtures; it does not prove real ChatGPT behavior or production integrations.

## Acceptance criteria

- New valid `SKILL.md` files are discovered without hand-authored routing descriptions.
- Missing Skill descriptions are inferred and marked.
- Catalog discovery is reused until explicitly refreshed; a refresh observes file changes.
- Tool/provider state is refreshed per request and reports connection/authorization/availability distinctly.
- Missing capability reports identify the best-supported reason and do not invent external recommendations.
- Unknown/inactive Skills and unknown/unauthorized tools are blocked.
- MCP tool names are namespaced and pagination is exhausted; OpenAI function aliases are valid API identifiers and map back to the original namespaced provider tools.
- Responses are created with `store=False`; tool-loop history replays all returned output items, including reasoning items, instead of chaining stored response IDs.
- Planner output is schema-constrained; executor calls only the Python-approved tool set.
- Tool call budgets are enforced.
- No independent verifier means no `COMPLETE`.
- External Skill intake never executes imported code.
- Full repository CI and real-provider integration tests are reported separately.
