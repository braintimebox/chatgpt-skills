# CORE v3.3 candidate — integration notes

## Status
Candidate only. This PR does not replace `CHATGPT_CUSTOM_INSTRUCTIONS.md`, the active Runtime, or any user's installed Custom Instructions. Do not describe the candidate as production-ready.

## Included
- A corrected 1,500-character controller candidate.
- A machine-readable 20-route contract.
- COMMON v1.1 for shared POST/CHECK behavior.
- A Community-post compatibility adapter until the dedicated upstream Skill workflow is merged.
- Structural tests and a separate live-chat acceptance suite.

## Corrections from the local v3.3 draft
- Priority is platform constraints/permissions → current user instructions → CORE → COMMON → Skill → Profile. Tools are not an authority level.
- `LOADED: n/a` is reserved for `NONE`; Lecture Notes still uses COMMON.
- The active Custom Instructions file remains untouched.
- The missing COMMON dependency is supplied in this PR, but runtime loading still must be demonstrated in real chats.

## Verification boundary
- Local package baseline: 15/15 structural unit tests passed before repository integration.
- Live ChatGPT cases B01–B20: NOT RUN.
- Registry module compatibility remains unverified unless independently tested.
- This candidate's structural CI cannot prove that ChatGPT follows routing, fetches complete files or applies Skills correctly.
