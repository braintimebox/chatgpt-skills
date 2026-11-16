# CHANGELOG — v21.4

## v21.4 — Reliable module execution
- Restores explicit operational detail from the V18 Core while retaining the V20 Core bootstrap and V21 Source Capture.
- Defines a verifiable module execution contract: semantic route, full fetch, complete read, procedure application, output-contract check and honest failure disclosure.
- Clarifies that Profiles are automatically eligible and may define domain constraints or response contracts.
- Separates YouTube source extraction (Skill 2010) from vidIQ's distinctive analytics role; vidIQ is not a mandatory transcript gateway.
- Adds real-chat acceptance cases for Nutrition Photo, YouTube capture, output-contract violations and failed retrieval.
- Repairs literal escaped newline sequences in routing, runtime, evaluation and changelog Markdown.
- Does not claim that Custom Instructions can enforce model behavior; live-chat validation remains a release gate.

## v21
- Adds 2010 Source Capture as a semantic route for links, media, documents and images.
- Defines ChatGPT-side extraction with available tools and Hermes Capture Bundle as optional fallback/parallel input.
- Separates extraction status/coverage from content quality and adds capture regression scenarios.

## v20
- Adds Core-level intent recognition before tool and Skill/Profile routing.
- Adds a Skill-independent Core Import Protocol and zero-extension operation invariant.
- Adds repository contract, module schema, import validation, registry and clean-room acceptance scenarios.
- Requires safe archive inspection, no execution of imported code, isolated branches, PR review and post-write refetch verification.

## Historical acceptance note
Structural CI does not prove live ChatGPT behavior. Production readiness requires zero-extension acceptance and real-chat tests for routing, full retrieval, module application and output compliance.