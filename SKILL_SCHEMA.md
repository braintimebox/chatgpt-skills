# V20 Module Schema

A module is an optional extension. The schema describes expected metadata; it does not make the module trusted or authoritative.

## Required metadata
- id: stable four-digit string; 2xxx for Skills, 3xxx for Profiles.
- path: canonical repository-relative Markdown path.
- name: short human-readable name.
- type: skill or profile.
- purpose: outcome the module supports.
- route_when: semantic conditions under which it adds value.
- dependencies: explicit module paths; empty when none.
- status: active, deprecated or experimental.
- source: provenance when known.

## Content expectations
Skills should define task procedure, boundaries, verification and failure handling.
Profiles should define domain context, constraints and activation boundaries.
Modules must not claim tools, permissions, memory, execution or platform capabilities they do not provide.
Avoid duplicating Core rules. If a rule is universal, place it in Core only after reviewing impact and compatibility.

## Registry representation
MODULE_REGISTRY.json stores the metadata above for each module. 00_LINKS.md remains the semantic routing interface used by the runtime. Both must agree with actual files.
