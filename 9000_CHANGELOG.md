# CHANGELOG — v21.4

## v21.4.1 — Execution and completion gates
- Adds a task-local Execution Ledger with ROUTED/FETCHED/READ/APPLIED/VERIFIED/COMPLETE states, exact module path/blob SHA and evidence requirements.
- Adds an Intent Gate that uses preceding conversation context to determine the requested deliverable before routing.
- Adds a Completion Gate: COMPLETE requires every mandatory requirement to pass; otherwise report PARTIAL/BLOCKED.
- Makes conditional YouTube pairing explicit: 2010 captures source and creates a Capture Card; 2003 analyzes claims, evidence and reasoning.
- Requires disclosure of material tool failures even when fallback extraction succeeds.
- Adds YouTube evidence separation and regression cases for tool fallback, Capture Cards, popularity metrics and causal hypotheses.
- Extends structural CI to preserve critical execution-contract markers. This does not replace live model behavior testing.

## v21.4 — Reliable module execution
- Defines a verifiable module execution contract: semantic route, full fetch, complete read, procedure application, output-contract check and honest failure disclosure.
- Clarifies that Profiles are automatically eligible and may define domain constraints or response contracts.
- Separates YouTube source extraction (Skill 2010) from vidIQ's distinctive analytics role.
- Adds module execution acceptance cases and repairs literal escaped newline sequences in critical Markdown.
- Does not claim that Custom Instructions can enforce model behavior; live-chat validation remains a release gate.

## v21
- Adds 2010 Source Capture as a semantic route for links, media, documents and images.
- Defines ChatGPT-side extraction with available tools and Hermes Capture Bundle as optional fallback/parallel input.

## v20
- Adds Core-level intent recognition before tool and Skill/Profile routing.
- Adds a Skill-independent Core Import Protocol and zero-extension operation invariant.
- Adds repository contract, module schema, import validation, registry and clean-room acceptance scenarios.

## Historical acceptance note
Structural CI does not prove live ChatGPT behavior. Production readiness requires zero-extension acceptance and real-chat tests for routing, full retrieval, module application and output compliance.