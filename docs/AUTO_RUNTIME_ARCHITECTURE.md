# Automatic Skills and Tool Runtime — architecture

Status: **prototype core**. Live OpenAI/MCP adapters, external discovery connectors and deployment are not configured by this change.

## Objective
Automatically discover Skills and tools, infer task intent, select the right procedure and capabilities, load only the necessary context, execute under permission gates, verify the result, and recommend useful external capabilities when a real gap exists. Users should not hand-author routing descriptions for every Skill or tool.

## Design
1. **Separate catalogs:** Skills are procedures; tools are operations. Neither grants the other permissions.
2. **Discovery over hand-maintained descriptions:** scan `SKILL.md`; read MCP `tools/list` or native provider schemas. Missing Skill summaries can be inferred from content and marked `auto-inferred`. Tool names, descriptions and JSON schemas come from the connected provider.
3. **Semantic selection + deterministic enforcement:** a model proposes intent, primary/supporting Skills, Profiles and tools. Python validates paths, active status, tool allowlist and declared capabilities before execution. Full Skill text loads only after selection.
4. **Capability awareness:** distinguish discovered, connected, authorized, available and verified. A model assertion does not create a capability.
5. **Advisory external discovery:** search public Skill repositories and MCP registries when a genuine gap or repeated need is found. Recommend with provenance, license, revision, compatibility, maintenance and security caveats. Never silently install or execute.
6. **Evidence-backed completion:** trace catalog versions, Skill hashes, tool calls, approvals, failures and acceptance checks. `COMPLETE` requires verification evidence.

## Request lifecycle
`REQUEST → INTENT → TOOL DISCOVERY → SKILL DISCOVERY → PLAN → POLICY GATE → CONTEXT LOAD → EXECUTE → VERIFY → RESPOND`.

- Intent resolves deliverable, inputs, constraints, risks, side effects and acceptance criteria.
- Tool discovery obtains live schemas from authorized MCP servers/providers. Cache by server identity + schema hash; refresh on change notification or TTL. Namespace by server to avoid name collisions.
- Skill discovery scans configured folders/repositories. Generated descriptions are search hints, not authority. Embeddings may narrow large corpora; semantic reranking selects candidates. The full Skill and required references are fetched before application.
- Plan selects one primary Skill where appropriate, only necessary supporting Skills/Profiles, and the minimum relevant tool set.
- Policy gate rejects unknown/inactive Skills and undiscovered tools; enforces permissions, approvals and capability requirements.
- Execute uses only the approved tool subset. Writes, messages, payments, deletion, code execution and sensitive data access require explicit policy/approval.
- Verify checks the actual artifact and external state. A successful tool response alone is not completion.

## Automatic metadata
The internal catalog does not require user-authored `purpose`, `route_when`, keywords or duplicate tool descriptions. It stores source/revision/hash, detected name/type, generated summary + source marker, embedding version, inferred inputs/outputs/constraints/handoffs with evidence/confidence, and validation/security/compatibility state.

For interoperability, the open Agent Skills format requires `name` and `description` in `SKILL.md`. The importer can generate a missing description and offer a patch, but must label it generated and never silently rewrite upstream source. Existing `MODULE_REGISTRY.json` remains canonical until migration is reviewed.

## Limitations and recommendations
Return a structured gap report: requested operation; missing capability and evidence (not connected, unauthorized, unsupported, unavailable or unverified); safe equivalent and quality loss; concrete next step. Recommendations must arise from a real gap or repeated task pattern, name the exact public Skill/tool, explain incremental value, cite source, license, revision, maintenance and security findings. They remain suggestions until approved.

## External Skill intake and security
- Pin a commit/release; retain source URL, publisher, license and hashes.
- Inspect all instructions and files for prompt injection, credential access, exfiltration, shell/network use, obfuscation, destructive operations and hidden dependencies.
- Never execute imported scripts during intake. Static scans are triage, not certification.
- Review provenance, license compatibility, maintenance and dependencies.
- Test in an isolated sandbox with synthetic data, no secrets, least privilege and restricted network.
- Require human review for Core, permissions, execution, secrets, network access, destructive actions and licensing uncertainty.
- Pin accepted versions and re-scan updates; do not follow moving branches automatically.

Use OWASP Agentic Skills Top 10 as a review checklist, not as proof a Skill is safe.

## Failure behavior
- Discovery unavailable: use a known cached catalog only if still valid; mark it stale, otherwise block dependent work.
- No Skill match: use Core; never force an unrelated Skill.
- No tool match: report the gap and a verified alternative if one exists.
- Ambiguous intent: ask one focused question only if materially different outcomes or side effects depend on it.
- Tool failure: preserve exact error, use bounded distinct fallbacks and never blindly repeat side effects.
- No verification: status is `PARTIAL`, never `COMPLETE`.

## Deployment boundary
Repository scripts cannot intercept every message in an ordinary ChatGPT conversation or force Python execution on every turn. A guaranteed chain requires a controlled entry point (app/API gateway or an integration that invokes this runtime), credentials, configured MCP endpoints, persistence/cache, audit logs and deployment. An MCP tool exposed to ChatGPT is callable but model-selected; it does not guarantee every request passes through it.

OpenAI Responses API supports function calling, remote MCP, tool search and programmatic tool calling. Agents SDK provides orchestration, tools, guardrails and tracing. Start with one manager/orchestrator and bounded procedures; do not create an agent per Skill without a demonstrated need.

## Implementation phases
1. Core primitives: Skill discovery, inferred summaries, plan validation, non-executing external intake and adapter-based orchestration tests.
2. Provider adapters: OpenAI Responses/Agents SDK + MCP clients; structured plans, tool search, authorization and approval.
3. Repository integration: generated registry/index metadata, impact analysis, route tests and reviewed PRs.
4. External discovery: gap-triggered GitHub/MCP search, ranking, provenance, license/security intake and recommendations.
5. Deployment: authenticated entrypoint, sandbox, secrets management, telemetry, cache invalidation, budgets and live behavioral evaluation.

## Production acceptance
- New valid `SKILL.md` is discovered without user-authored route descriptions.
- Missing description is generated, labeled and reviewable.
- New MCP tool appears after discovery/schema refresh without a duplicate hand-maintained catalog.
- Unknown or unauthorized tools and inactive Skills cannot be selected for execution.
- Positive/negative routing, handoffs, missing capabilities and Core fallback have regression tests.
- External candidates are recommended with evidence, never installed/executed automatically.
- Imported scripts do not execute during intake; risky candidates require review.
- Traces distinguish discovery, routing, loading, execution and verification.
- CI and live provider/real-chat tests are reported separately.
