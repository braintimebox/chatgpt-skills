# Skill Capability Integration Guide

**Status:** Repository design and authoring guide; non-normative for live Runtime execution.  
**Compatibility target:** v24.11  
**Scope:** Creating or materially extending repository Skills with reusable commands, modes, methods, output presets, quality gates and application/tool integrations.

## 1. Purpose and boundaries

This guide helps Skill authors decide which reusable capabilities belong inside a Skill, which should be shared conventions, and which belong to Core or platform-provided tools.

It is a repository authoring reference. It does **not**:
- change the Runtime task lifecycle;
- add a command parser, dispatcher, orchestrator or execution service;
- make slash commands native ChatGPT features;
- grant tool access, permissions or application availability;
- require every Skill to support every mode or output format.

The canonical task lifecycle remains defined exclusively in `1000_SYSTEM_CONFIG.md`.

## 2. Core design principle

**Design Skills around user outcomes and reliable methods, not around command names.**

Keep responsibilities separate:
- Core: universal rules, lifecycle, safety, capability boundaries and repository governance.
- Skill: task-specific method, procedure, boundaries, failure handling and acceptance criteria.
- Profile: relevant domain context and persistent preferences.
- Command/mode: optional user-facing shorthand that selects a supported behavior.
- Tool/Connector: operation provider exposed by the ChatGPT platform.
- Output preset: presentation preference that does not alter evidence or mandatory content.
- Quality gate: additional checks applied to the task result.

A Skill defines a method; a tool performs an operation. They complement each other and must not bypass one another.

## 3. Classify each proposed capability

Before integration, classify the capability. Do not treat every slash command as the same kind of object.

| Type | Purpose | Examples | Typical integration |
|---|---|---|---|
| Mode | Changes the processing lens or level | `/critic`, `/eli5`, `/senior`, `/firstprinciples` | Optional mode in a relevant Skill |
| Method | Adds a repeatable task procedure | `/debug`, `/compare`, `/teachback` | Existing Skill procedure or a distinct new Skill |
| Output preset | Changes presentation | `/brief`, `/table`, `/bullets`, `/checklist` | Shared convention or Skill output contract |
| Tool route | Names an application/provider | `@Allegro`, `@vidIQ` | Existing native app task Skill and exposed tools |
| Quality gate | Adds verification criteria | `/verify`, `/factsonly`, `/biascheck`, `/evalself` | Skill acceptance/verification procedure or shared Core rule when truly universal |

Classification is semantic, not lexical. A command may combine more than one function; split its responsibilities before deciding where they belong.

## 4. Decide where the capability belongs

Use the smallest sufficient implementation.

| Condition | Placement |
|---|---|
| Universal safety, permission, lifecycle or capability boundary | Core, only after impact and compatibility review |
| Persistent domain context or response preference | Profile |
| Task-specific method or acceptance criteria | Existing Skill |
| Independent reusable outcome with its own procedure | New Skill |
| Pure presentation preference | Shared output convention or Skill output contract |
| Provider-specific operation | Native app task Skill and exposed platform tool |
| Optional command alias | Document as an alias to an existing capability; do not duplicate the procedure |

Create a new Skill only when it has a distinct user outcome, repeatable method, activation boundary, meaningful failure handling and testable acceptance criteria.

Do not create a Skill solely because a new slash command exists.

## 5. Skill integration workflow

### Step 1 — Define the outcome

Describe the user-visible outcome, not the proposed command. Record scope, inputs, constraints and acceptance criteria.

### Step 2 — Inspect existing capabilities

Review the current semantic index, registry, relevant Skills and Profiles, native app task Skills and tools exposed in the current session. Reuse existing procedures where suitable. Do not claim account-wide or hidden capability inventory.

### Step 3 — Classify and map

For each candidate capability, record:
- canonical name/alias;
- category from Section 3;
- intended user outcome;
- owning Skill or shared convention;
- activation conditions;
- required inputs;
- optional/mandatory status;
- dependencies and consumers;
- evidence and verification requirements.

### Step 4 — Define precedence and compatibility

Apply the existing instruction hierarchy and Core rules. Explicit user instructions can select a supported mode or provider, but cannot override platform/system safety, required permissions or mandatory Skill procedures.

A mode modifies a procedure; it does not replace the primary Skill. A format preset must not remove decision-relevant evidence, warnings, uncertainty or required output fields.

### Step 5 — Define composition

Support only combinations that are semantically compatible.

Examples:
- `/critic /verify`: critical analysis with evidence checks.
- `/eli5 /brief`: simplified concise explanation.
- `/compare /table`: comparison presented as a table.
- `/roadmap /checklist`: ordered plan with actionable items.

A multi-command request remains one task with one coherent deliverable unless the user explicitly requests separate deliverables. Do not produce independent answers for each modifier.

If commands conflict or materially change the result, resolve using explicit user intent and Core precedence; ask one focused clarification only when necessary.

### Step 6 — Specify tool integration

For every required operation, identify:
- the operation and its purpose;
- the provider/application when explicitly selected or required;
- required inputs and returned data;
- how current-session availability and authorization are established;
- approval requirements for side effects;
- provider-specific failure and recovery behavior;
- how the resulting operation is verified.

Do not copy provider schemas, prices, authentication details or recovery logic into generic Skills when a native app task Skill owns them. A named app does not prove that its tools are exposed, connected or authorized.

### Step 7 — Specify the output contract

Define required content and acceptable formats. Separate facts, estimates, assumptions and recommendations where relevant. Preserve provenance for source-derived claims and associate prices, ratings or other changing values with their actual source records.

### Step 8 — Specify failure and recovery

Cover relevant cases:
- missing or malformed input;
- Skill/reference retrieval failure;
- tool not exposed in the current session;
- operation error or incomplete result;
- conflicting or stale evidence;
- approval required;
- fallback unavailable;
- verification impossible.

Preserve the original task and valid completed work. Use only permitted, genuinely distinct fallbacks. Do not silently substitute a different provider when that changes an explicit user constraint.

### Step 9 — Define acceptance tests

Test the default route, each supported optional mode, valid combinations, conflicting combinations, explicit provider routing, unavailable tools, provider failure, partial results and verification. Include negative cases that ensure unsupported modes do not activate unrelated procedures.

### Step 10 — Integrate and verify repository changes

Follow `CORE_IMPORT_PROTOCOL.md`, `1002_DEPENDENCY_CHANGE_PROTOCOL.md`, `REPOSITORY_CONTRACT.md`, `SKILL_SCHEMA.md`, `IMPORT_VALIDATION.md` and `RELEASE_MANAGEMENT.md`.

For every materially affected component, assign UPDATE, VERIFY, NO IMPACT or BLOCKED with evidence. Update the Skill, registry, semantic index, compatibility references, tests and changelog only where impact analysis requires it. Preserve stable IDs and paths. Validate and refetch changed files before claiming completion.

## 6. Recommended Skill structure

Use only sections that materially improve reliability:
1. Metadata: name, description, stable ID/path, version and activation policy.
2. Purpose and user outcome.
3. Activation conditions and exclusions.
4. Inputs and assumptions.
5. Canonical workflow.
6. Supported modes and aliases.
7. Specialized methods.
8. Tool/application integration boundaries.
9. Output contract.
10. Verification and acceptance criteria.
11. Failure handling and recovery.
12. Safety, permissions and scope boundaries.
13. Representative examples and regression scenarios.

A Skill need not implement all categories. Explicitly state unsupported modes rather than implying universal support.

## 7. Multi-command behavior contract

A compatible combination should satisfy all of the following:
- one primary task and one coherent deliverable;
- every recognized modifier has a defined effect;
- modifiers do not duplicate or replace the primary Skill procedure;
- tool routing remains independent from output formatting;
- quality gates apply to the actual result, not merely to the wording;
- incompatible requirements are resolved or clarified;
- unsupported commands are treated as ordinary text or reported as unrecognized without derailing the task.

## 8. Acceptance test catalogue

Adapt these tests to the Skill; do not mechanically require irrelevant cases.

| ID | Scenario | Expected |
|---|---|---|
| SKILL-CAP-01 | Default task request | Correct primary Skill and procedure |
| SKILL-CAP-02 | One supported mode | Mode modifies the method without replacing it |
| SKILL-CAP-03 | Compatible multiple modes | One coherent result satisfies all modifiers |
| SKILL-CAP-04 | Conflicting modes | Conflict is resolved by precedence or one focused clarification |
| SKILL-CAP-05 | Output preset | Requested format is followed without losing required content |
| SKILL-CAP-06 | Explicit application/provider | Selected provider is prioritized when exposed and suitable |
| SKILL-CAP-07 | Provider not exposed | Exact session limitation is reported; no hidden access is invented |
| SKILL-CAP-08 | Provider failure | Original method and task are preserved; permitted fallback is evaluated |
| SKILL-CAP-09 | Approval required | No side effect occurs before required approval |
| SKILL-CAP-10 | Partial or unverifiable result | Completion is not overstated |
| SKILL-CAP-11 | No matching Skill | Core handles the task without inventing a module |
| SKILL-CAP-12 | Simple request | No unnecessary modes, tools or orchestration are introduced |

## 9. Architectural guardrails

- No new outer task lifecycle.
- No universal command parser, dispatcher or orchestrator is implied by this guide.
- No custom API/MCP clients, servers, keys, gateways, hosted services or background runtime.
- No assumption that a command grants tool access or permission.
- No provider-specific implementation duplicated across generic Skills.
- No automatic external capability research or installation from a detected gap.
- No requirement to add every command to every Skill.
- No Core change unless a rule is genuinely universal and its dependency impact is reviewed.

## 10. Design rule

**One capability has one canonical owner. Commands are optional entry points; Skills own methods; Profiles own context; platform tools own operations; acceptance criteria own verification.**

The goal is composable Skills that reuse proven capabilities without duplicating procedures or changing the Runtime architecture.
