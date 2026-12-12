# WORKFLOWS — v24.12.1 — Composition Catalog

This file defines reusable compositions of multiple Skills, Profiles and tools. It is not a Runtime Contract. The lifecycle, routing authority, task outcomes, context continuity, tool permissions, recovery and verification rules are defined only in 1000_SYSTEM_CONFIG.md. Source capture remains conditional on task needs. Skill 2010 is the universal source-retrieval procedure when source content is required.

## Source capture → analysis

- Participants: Skill 2010 plus the task-specific analysis Skill.
- Use 2010 only when source content is required.
- Preserve per-source provenance and coverage; pass captured evidence to the analysis Skill.
- Source retrieval does not infer a summary or analysis deliverable.
- For YouTube, transcript/caption acquisition is 2010; video-content interpretation is 2003. New video notes and saved notes follow the distinct composition below.

## YouTube video → notes

Trigger: new video URL without a separate task, or explicitly requested structured notes. For a saved notes ID, open existing notes instead. Inputs: video URL/ID or saved notes ID, language, scope and applicable cost/permission limits. Load COMMON.md and the applicable native provider procedure/schema before execution.
- New video → take_lecture_notes(video_url) → inspect returned notes/doc, identity, sections and scope → COMMON POST → structured source-grounded notes. Saved notes → get_notes(notes_id) → same POST/check. Do not use a video URL as notes_id or send a Community URL to either operation.
- A returned note link or metadata is not the notes. When the notes operation fails, use a distinct permitted 2010 capture route if it meets the requested outcome. Explicit raw transcript requests use 2010; generated notes are not a verbatim transcript.
- Explicit analytical task retains its primary Skill; pass retrieved evidence without a second extraction. Verification: matching source, substantive notes/body, coverage, provenance and material gaps.

## YouTube Community → capture → interpretation → presentation

Trigger: Community /post/ source-only input, not a video. Inputs: exact URL, scope, cost/permissions. Load 2010, 2003, 2008 and COMMON; for an explicit different task load its primary method and only needed supporting stages.
- 2010 → youtube-community-input v1.0 (post ID/URL, exact body, ordered media observations, expected/inspected count, coverage, limitations) → 2003 → source-grounded thesis and insights → 2008 → Visual Knowledge Brief with source and coverage note.
- Missing material media yields PARTIAL; no useful matched body yields BLOCKED/FAILED as appropriate. Do not fabricate evidence or force a brief when the user requested translation, extraction or another deliverable.

## Research → decision

- Participants: Skill 2000 and, when a decision is requested, Skill 2007.
- 2000 gathers and verifies evidence.
- 2007 applies the user's decision criteria and compares trade-offs.
- Do not invoke both when only one stage is required.

## Architecture → automation

- Participants: Skill 2002 and, when an operational workflow is requested, Skill 2006.
- 2002 defines components, interfaces, ownership and boundaries.
- 2006 defines triggers, event state, idempotency, retries and side effects.
- Keep the architecture and automation acceptance criteria distinct.

## Files → deliverable

- Participants: Skill 2005 and the requested output procedure.
- Identify exact files, extraction scope and source coverage.
- Preserve original meaning and distinguish extracted facts from recommendations.
- Do not overwrite source files without authorization.

## Cooking → task management

- Participants: Skill 2011, Profile 3000 and, only for explicit task-manager actions, Skill 2012.
- 2011 locks one RecipePlan (ingredients, method, dependencies/timing, doneness, safety, shopping_items) → kitchen-recipe-presentation v1.0.0 → 3000 for default full-recipe presentation. Narrow questions skip 3000; explicit format overrides only presentation.
- 3000 consumes that plan without changing facts; return inconsistency to 2011. Produce the recipe and copy-ready shopping list by default; no unsolicited artifacts.
- Explicit artifact request → actual supported artifact generation → inspect actual content, layout/page count/language when observable, not just file existence. If it fails, preserve verified recipe and report the gap.
- Explicit TickTick action → deduplicated shopping_items → 2012 native checklist/approved action → verify returned task ID, project, item count. When user asks only to add an existing list, 2012 uses it directly; do not loop back to 2011 unless culinary calculation is required.

## Cross-source Architect overlay

- Retain the source-specific primary Skill: 2000 for research, 2003 for video interpretation, 2005 for user files.
- Add 2010 only for source retrieval needed by the primary procedure.
- Profile 3004 is a context/presentation overlay, not a retrieval engine or replacement for the primary Skill.
- Keep provenance and coverage separate for every source.

## Composition contract

Each composition must state participating modules, one primary Skill when a final deliverable is shared, producer/consumer handoffs, mandatory versus conditional dependencies, expected output and failure propagation. Every handoff uses: **producer → concrete output → consumer → next action → acceptance check**. The consumer must use the producer's returned artifact/evidence and must not silently repeat or reconstruct the upstream work. On failure, return to the earliest stage capable of repair, preserve verified outputs and continue unrelated work. Core Runtime remains the sole owner of task lifecycle, shared task context and overall completion.

The local scripts/skillrun.py helper is a maintenance utility, not a Workflow or Runtime service. Obtain explicit user approval before consequential side effects.