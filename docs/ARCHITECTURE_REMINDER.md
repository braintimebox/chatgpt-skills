# Architecture Reminder — Design Rationale

Status: **maintenance context, not Runtime policy**. Read this document before changing Skills, Profiles, Global Instructions, Runtime, routing or tool/Connector integration. It exists to preserve the reasons behind the architecture, not to control ordinary user-request execution.

## Why this separation exists

The system has distinct responsibilities:

- **Global Instructions** define the assistant's foundational priorities, boundaries and high-level behavior.
- **Runtime** implements operational orchestration: routing, capability checks, precedence, execution, recovery and verification.
- **Skills** define task-specific methods: what steps, constraints and quality criteria make the work correct.
- **Tools and Connectors** provide operations or access to external capabilities used by those methods.
- **GitHub** is the canonical source for Skills and their required references.
- **This reminder** preserves architectural rationale for maintainers. It is not another runtime layer, lifecycle or task procedure.

## Core architectural invariant

**A Skill is a method; a tool or Connector is a capability provider. They are complementary, not competing routes.**

Skill routing and tool routing are distinct decisions. Runtime may plan them together, but must preserve their separate responsibilities:

1. Resolve the user's intended outcome.
2. If a substantive task matches a Skill, retrieve and read that Skill and its required references from the canonical GitHub source before applying it.
3. Follow the Skill's method and use suitable authorized tools/Connectors to perform its operations.
4. Do not bypass a matching mandatory Skill merely because a Connector is available, faster to call or appears able to produce a similar output.
5. If a tool fails, determine whether the task is blocked or only that provider/method. Preserve the Skill's valid method and use a permitted alternative when possible.
6. Never let a Skill grant tool access, authorization or permissions. Tool availability does not grant permission either.

A Connector may be used directly when no matching Skill is required, or for an operation that is consistent with the selected Skill and higher-level rules. The point is not to prohibit Connectors; it is to prevent them from silently replacing the task method.

## Failure pattern this architecture must prevent

An observed failure pattern is **Connector-first shortcutting**: when both a matching Skill and a capable Connector are visible, the model may choose the direct Connector call and skip retrieving/applying the Skill.

The precise cause in any individual incident must be established from execution evidence. A likely design weakness is insufficiently explicit separation and precedence between task methodology and operation providers. Do not treat this hypothesis as proven for every incident.

## Change guardrails

Before changing any component, ask:

- Does this change alter a component's responsibility or only its implementation?
- Could it make a Skill and a Connector look like interchangeable alternatives?
- Could a convenient direct tool call bypass a required Skill or its output contract?
- Does a failure preserve the user's goal and the Skill's method where permitted?
- Are authorization, canonical retrieval and verification boundaries intact?
- Which routing entries, consumers, handoffs, tests and compatibility contracts are affected?

Preserve the smallest coherent architecture. Do not duplicate this rationale across every Skill or move it into the ordinary task lifecycle. If a change intentionally alters an architectural boundary, update this document with the reason and propagate the change to affected contracts, routing and tests.

## Regression scenarios to retain

1. Matching Skill + available Connector: Skill is fetched/read/applied; Connector performs only the relevant operation.
2. Matching mandatory Skill + tempting direct Connector: no silent Skill bypass.
3. Selected provider fails (for example, quota/access failure): preserve completed work and continue through a permitted alternative when possible.
4. No matching Skill: use Core and suitable authorized capabilities without inventing a Skill.
5. Mandatory Skill retrieval fails: disclose the failure; do not claim Skill compliance or silently substitute stale content.

These scenarios test the architecture's intent. Repository tests cannot, by themselves, prove live ChatGPT routing behavior; real-chat acceptance remains separate.
