# GLOSSARY & COMPATIBILITY — v24.12

## Architecture terms

- Core Runtime: the normative task lifecycle, context, routing authority, orchestration, recovery, verification and task outcomes defined in 1000_SYSTEM_CONFIG.md.
- Semantic route map: 00_LINKS.md generated from Registry routes; maps intent to Skills and Profiles but does not decide the route.
- Registry: MODULE_REGISTRY.json; structured module identity, version, status, dependencies, relationships and compatibility metadata.
- Skill: specialized procedure defining how to perform a class of work.
- Profile: domain context and constraints; not a replacement procedure.
- Reference: supporting information or source material.
- Workflow: composition of distinct procedures and their handoffs.
- Tool Adapter: instructions for a specific operation provider.
- Tool / Connector: an operation exposed by the current ChatGPT session.
- Blob SHA: content identifier for a file; not a commit identifier.
- Acceptance criteria: observable conditions that determine task outcome.

## Status terms

Task outcomes: SUCCESS, PARTIAL, BLOCKED, FAILED, NOT_APPLICABLE.
Module application evidence: DISCOVERED, FETCHED, READ, APPLIED, VERIFIED.
The Runtime lifecycle stage COMPLETE is not a task outcome.

## Dependency and compatibility

- dependencies: mandatory hard module dependencies; must resolve and remain acyclic.
- relationships: typed non-hard links such as handoff, conditional, context, contract, reference or test.
- compatibility.status: unverified, verified or incompatible. Verified/incompatible states require evidence; verified also records the Runtime version checked.
- min_runtime_version: explicit lower bound only when established by evidence. Missing means unspecified, not universally compatible.
- Registry compatibility declarations are metadata, not proof that a module has passed live behavioral testing.

## Repository layout

1xxx Core/reference; 2xxx Skills; 3xxx Profiles; 4xxx Workflows; 5xxx Evaluation; 6xxx Compatibility/reference; 9xxx Changelog. Stable IDs are never reused.

## Platform boundaries

Global Custom Instructions are the ordinary-chat entry point, not executable code. A GitHub-hosted Markdown module fetched through instructions is not automatically a native installed ChatGPT Skill. Tool access depends separately on the capabilities and authorization exposed in the current session. Profiles do not add web access, connectors, code execution, memory or background triggers. GitHub changes do not update ChatGPT account settings; Custom Instructions deployment must be performed in the ChatGPT UI.