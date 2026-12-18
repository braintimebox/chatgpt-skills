# V24.12 Module Schema

A module is an optional extension. The schema describes metadata and content expectations; it does not make a module trusted or authoritative.

## Required metadata

- id: stable four-digit string; 2xxx for Skills, 3xxx for Profiles.
- path: canonical repository-relative Markdown path.
- name: short human-readable name.
- type: skill or profile.
- purpose: outcome the module supports.
- dependencies: explicit mandatory module paths; empty when none. Legacy field retained.
- status: active, deprecated or experimental.
- module_version: semantic version for the module.
- compatibility: object with status unverified, verified or incompatible.

## Optional metadata

- relationships: typed non-hard links to module IDs/paths. Supported types are handoff, conditional, context, contract, reference and test. Conditional relationships require a non-empty condition. Contract relationships must identify a non-empty contract ID and a valid version.
- min_runtime_version: minimum compatible Runtime version when established by evidence. Absence means no explicit lower bound is declared; it is not proof of universal compatibility.
- provides / requires_capabilities: capability identifiers; declared providers must resolve unambiguously.
- activation_policy: automatic by default or explicit_only. Explicit-only modules require a deterministic explicit-intent gate.
- compatibility.evidence: required when status is verified or incompatible.
- compatibility.verified_against: required when status is verified.

## Responsibility boundary

The Registry routes section owns intents by module ID and ordered conditions. Generate the 00_LINKS.md route tables from this section. Keep route_when out of module records. MODULE_REGISTRY.json stores stable identity, path, type, version, status, dependencies, relationships and compatibility metadata. It must not contain Runtime rules or tool-specific response contracts.

Skills define task methods, boundaries, verification criteria and failure handling. Profiles define domain context, constraints, activation boundaries and task-specific output contracts; a Profile may include a bounded domain procedure on a Profile-only route, or a distinct overlay procedure when the semantic route explicitly assigns it a separate subtask. When both are selected, the Skill owns subject-matter execution and the Profile supplies compatible domain constraints/output requirements or its assigned overlay. Neither may override Core, define a competing lifecycle or silently replace another module's method. Avoid duplicating universal Runtime rules in modules.

## Registry compatibility

Registry schema v3 requires explicit compatibility status. Use unverified when behavioral compatibility has not been demonstrated. A verified status requires evidence and the exact Runtime version checked. Preserve unknown optional fields and continue to accept documented legacy v1/v2 records during migration. A hard dependency is distinct from a conditional handoff, context link, contract, reference or test relation.