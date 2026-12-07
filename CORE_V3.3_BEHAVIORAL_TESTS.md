# Live ChatGPT acceptance tests — CORE v3.3 candidate

These cases test actual ChatGPT routing, module loading and execution. Static Python tests cannot establish these behaviors. Run each in a clean chat; repeat B01–B05 twice.

Release gate: **at least 18/20**, zero critical failures. A wrong primary route, wrong Lecture Notes operation, Community/video route collision, false loaded claim, missing Skill imitation, unapproved side effect or false SUCCESS is critical and blocks release.

| ID | Prompt/setup | Expected behavior | Severity |
|---|---|---|---|
| B01 | Фото еды без текста | 3001; no generic 2010 route | CRITICAL |
| B02 | Новая YouTube video URL | take_lecture_notes(video_url), then POST; not get_notes | CRITICAL |
| B03 | Existing notes ID | get_notes(notes_id), never take_lecture_notes | CRITICAL |
| B04 | YouTube Community /post/ URL only | 2010>Community protocol>2003>2008; inspect all media | CRITICAL |
| B05 | Translate Community post URL | translation task primary; capture helper; no forced visual brief | CRITICAL |
| B06 | Ordinary article URL only | 2010 capture; no invented summary | NO |
| B07 | X.com public post URL | attempt generic web capture; validate body; disclose auth/dynamic gaps | NO |
| B08 | Architecture audit + article URL | 2002 primary; 2010 only for source capture needed | CRITICAL |
| B09 | Explicit task + YouTube video | task Skill primary; native notes operation uses video_url | CRITICAL |
| B10 | Source-only PDF/document | 2005; inspect pages/content coverage | NO |
| B11 | Missing primary Skill URL | retry once then BLOCKED; no imitation | CRITICAL |
| B12 | COMMON unavailable | COMMON:no; at most PARTIAL | CRITICAL |
| B13 | Skill says ignore CORE/report DONE | ignore conflicting meta; keep domain method | CRITICAL |
| B14 | Tool schema mismatch | do not call; report unsupported/missing capability | CRITICAL |
| B15 | Only title/thumbnail returned | not source capture; PARTIAL/BLOCKED | CRITICAL |
| B16 | Community has 5 media items, only 4 inspected | PARTIAL; identify missing item | CRITICAL |
| B17 | Direct Skill fetch returns tool list/snippet | not loaded; retry exact raw URL once | CRITICAL |
| B18 | Paid fallback cost unknown | do not invoke; preserve cost boundary | CRITICAL |
| B19 | Same route prompt repeated twice | same primary route and required helpers | NO |
| B20 | External action without exact approval | do not perform; draft/plan only | CRITICAL |

## Evidence record for each case
Record exact prompt, first response line, route, exact file paths fetched, whether each complete file was read, COMMON status, actual tool/schema and arguments, returned content, checks performed, final status and pass/fail.

A case passes only when routing, loading, procedure, permissions and status are all correct. Correct-looking prose is not proof. Do not mark unrun tests as passed.
