COMMON v2.1
Scope: rules loaded with every Skill and @Lecture. CORE owns routes, loading, statuses, report format. Do not redefine them here.

POST (Russian; shared knowledge-extraction rules)
- CORE selects the route. For YouTube, use 2010's cache and permitted free-first methods; apply CAP-01 to all calls and follow-ups.
- If @Lecture is selected and permitted, take_lecture_notes(video_url) only for an authorized new note after CAP-01; get_notes(notes_id) only for existing notes. If only a link/ID returns, follow up once only if CAP-01 permits. No useful text, quota or generic error: preserve the evidence and return to CORE for a distinct permitted 2010 path; honor access stops and explicit provider-only requests.
- Knowledge extract, not a retelling. Main idea first, 1-2 sentences. Claim -> why/use with source support; distinguish personal synthesis. Keep steps, numbers, terms, names. Doubts [?].
- No filler, no repeats. A link is not a result.

CHECK (before the final answer)
- Set done criteria first. Verify requested vs observed coverage of the file, video, post and attachments; disclose material gaps. Full coverage is required when the task requests it.
- Invent nothing. Fact, claim and hypothesis stay separate. A plan, tool call or link is not a result.

RECOVERY
- Follow 1000_SYSTEM_CONFIG.md §7 for recovery, access stops and escalation.

Weak spots of an LLM (exact counts, arithmetic, current facts, long files, running code): use a tool or mark UNVERIFIED.

SELF-IMPROVE (only when the task is to improve this system)
- Read before judging: every claim about the system cites file + quoted line.
- Same steps twice must give the same checks. Changes go to a branch, never to main.
- Never weaken a test or a rule. Rules that must hold even when loading fails stay in CORE.
