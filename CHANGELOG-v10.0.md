# Changelog — v10.0

## Routing redesign
- Replaced passive “when useful” routing with automatic intent-based routing for every substantive request.
- Added explicit task-to-Skill mapping for all nine Skills.
- Added independent Profile selection rules and false-trigger guardrails.
- Added tie-breakers for common overlapping intents.
- Made complete retrieval, execution and validation mandatory; no simulated compliance.

## Preserved
- The specialized v9.3 Skill and Profile module contents remain the baseline. This release changes routing and Project Instructions rather than rewriting every specialist procedure.

## Deployment
- `CHATGPT_PROJECT_INSTRUCTIONS.md` is 2,915 characters and fits the stated 3,000-character Project Instructions limit.
- `00_LINKS.md` and `1001_PROJECT_ROUTER.md` now contain the v10.0 routing logic.
- Project settings cannot be edited through the GitHub connector. The new instructions must be pasted manually into ChatGPT Project → Instructions.
