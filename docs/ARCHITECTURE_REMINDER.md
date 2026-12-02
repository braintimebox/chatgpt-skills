# Architecture Reminder — Design Rationale

Status: **maintenance context, not Runtime policy**. Read before changing Skills, Profiles, Global Instructions, Runtime, routing or tool/Connector integration. It preserves design rationale; it is not an additional lifecycle or task procedure.

## System boundaries

- **Global Instructions** define foundational priorities, constraints and high-level behavior.
- **Runtime** is the ChatGPT-native instruction and orchestration model defined by Core. It is not a separately deployed service.
- **Skills** define task-specific methods, steps, constraints and acceptance criteria.
- **Profiles** provide relevant persistent domain context and response constraints.
- **Tools and Connectors** provide operations already exposed by the ChatGPT platform in the current session.
- **GitHub** is the canonical source for Skills, Profiles, Core references, routing, registry and tests.

## Core architectural invariant

**A Skill is a method; a tool or Connector is an operation provider. They are complementary, not competing routes.**

1. Resolve the user's intended outcome before selecting tools or modules.
2. For substantive tasks, route semantically through `00_LINKS.md`, then fetch and read the complete matching Skill and its required references.
3. Follow the Skill's method and use suitable tools/Connectors exposed by the platform for its operations.
4. Do not bypass a matching mandatory Skill because a Connector seems faster or can produce a similar output.
5. A provider failure is operation-scoped evidence, not proof of task-level impossibility. Preserve the Skill's valid method and continue through relevant, permitted, genuinely distinct alternatives until acceptance criteria pass or alternatives are exhausted; keep blockers scoped to the affected operation/subtask.
6. Neither a Skill nor a visible tool grants permission. Respect platform authorization and explicit user approval.

## Capability Intelligence

Capability Intelligence is the central Runtime behavior: understand the requested outcome, inspect relevant Skills/Profiles and tools actually visible in the current session, assess fit and constraints, identify evidence-based gaps, select the smallest useful combination, execute and verify. It must not claim a complete inventory of the user's account or hidden platform capabilities. Availability, connection, authorization, approval and independent verification are distinct facts; infer none without evidence.

Quality, reliability, compatibility, cost and complexity may influence selection only when trustworthy evidence exists. Do not invent scores or rankings. External capability research is secondary and Skill 2013 is explicit-only.

## Deployment boundary

The project does not include or require a deployed/custom Python orchestrator, OpenAI API client, MCP client/server, API calls, API keys, access tokens, external account credentials, gateway, hosted server, external database, cron job, background polling or custom sandbox. The sole approved exception is the local, dependency-free `scripts/skillrun.py` helper on Windows. It reads files from the local clone, assembles a prompt and copies Unicode text to the clipboard; it makes no network/API calls, uses no credentials, and creates no server or background process. It is a local maintenance tool, not a deployed Runtime or orchestration service. Runtime otherwise uses only tools and Connectors already exposed by ChatGPT in the current session. Do not reintroduce excluded infrastructure as a hidden prerequisite or "production" dependency.

Any broader move beyond this narrow exception requires a separate explicit user decision, revised architecture and security/deployment review.

## Failure pattern to prevent

**Connector-first shortcutting:** when both a matching Skill and a capable Connector are visible, the assistant may call the Connector directly and skip the required Skill. Keep method routing and operation routing independent, and test that the Skill is fetched/read/applied before its operation is performed.

The precise cause of an individual incident must be established from execution evidence; do not treat this hypothesis as universally proven.

## Change guardrails

- Does the change preserve the separation between method, context and operation provider?
- Could it let a convenient direct tool call bypass a required Skill or its output contract?
- Does a provider failure preserve completed work and the user's goal?
- Does it assume an unavailable tool, account, permission, API or background process?
- Are canonical retrieval, user approval and verification boundaries intact?
- Which routing entries, registry records, tests and compatibility references are affected?

Preserve the smallest coherent architecture. Do not duplicate this rationale across every Skill or move it into the ordinary task lifecycle.

## Regression scenarios

1. Matching Skill + available Connector: fetch/read/apply the Skill; use the Connector only for the required operation.
2. Matching mandatory Skill + tempting direct Connector: no silent Skill bypass.
3. Provider failure: preserve the original operation error, continue through distinct permitted alternatives, and do not infer task impossibility until relevant alternatives are exhausted.
4. No matching Skill: use Core and currently exposed capabilities without inventing a module.
5. Skill retrieval failure: disclose it; do not claim compliance or silently use stale content.
6. A requested capability is not exposed in this session: report the precise gap; do not invent hidden access or propose unrequested infrastructure.
