# V20 Repository Contract

## Authority and layers
- Core bootstrap files define how the repository is understood and changed.
- Tool routing and module routing are independent.
- Skills and Profiles are optional extensions.
- The registry is machine-readable metadata; 00_LINKS.md is the human-readable semantic route map.
- GitHub main is canonical. Branches and pull requests stage changes.

## Required invariants
1. Core import and maintenance work with zero Skills/Profiles.
2. Every module has one stable unique numeric ID and one canonical path.
3. Every active module is indexed and registered; every index/registry entry resolves to a file.
4. Dependencies are explicit, resolvable and acyclic.
5. No imported script or binary is executed as part of ingestion.
6. Changes are scoped, reviewable and verifiable.
7. Runtime text remains within the user's applicable Custom Instructions limit.
8. No undocumented connector access, permission, background execution or platform capability is assumed.

## Change policy
- Add/update module + registry + semantic index + tests + changelog together.
- Core, bootstrap, security, permission and routing changes require human review.
- Routine isolated extension changes may be proposed in PR; merging remains governed by repository protection and user authorization.
- Deletion requires checking inbound references and migration impact.
- Preserve provenance: source archive/file names, source version or URL when supplied, and import date when known. Do not invent provenance.

## Layout
- CORE_IMPORT_PROTOCOL.md, REPOSITORY_CONTRACT.md, SKILL_SCHEMA.md, IMPORT_VALIDATION.md, IMPORT_TESTS.md: Core import subsystem.
- MODULE_REGISTRY.json: canonical structured module inventory.
- 1xxx: Core/reference; 2xxx: Skills; 3xxx: Profiles; 4xxx: Workflows; 5xxx: Evaluation; 6xxx: compatibility/reference; 9xxx: changelog.
