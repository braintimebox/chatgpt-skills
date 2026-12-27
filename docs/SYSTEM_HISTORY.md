# System history

[00 System](../00_LINKS.md#00-system) · [Changelog](../9000_CHANGELOG.md) · [Roadmap](../README.md#roadmap)

Engineering evidence originating in PR #40. Runtime policy lives in [CORE §4](../1000_SYSTEM_CONFIG.md). Each track has a current objective and next check. Events run oldest to newest. Status applies only to the stated observation. A missing test is not a failure. The [review](https://github.com/braintimebox/chatgpt-skills/pull/40) records release decisions.

## Content Capture

**Goal** Process 50–100+ videos per month within approved budgets. Preserve usable speech, timing, visual evidence where needed and the limits of each source.

**Acceptance** On the same installed revision, VIDEO-01 and SHORTS-01 must return the actual requested content with provenance, gaps and measured usage. Verify monthly capacity separately from real unique completions, retries and cost over a full month.

**Next** First verify whether an authorized visual path can describe SHORTS-01 from frames. Separately compare the sparse video captions with a permitted timed reference. Retest both original URLs end to end. Do not infer throughput from provider balances.

| Event | Date | State | Result | Why | Evidence |
|---|---|---|---|---|---|
| CAPTURE-01 | 2026-12-27 | BLOCKED | Both URL-only cases lacked usable content at ea05943 and e484888. | Observed — search did not return usable transcripts and the five-credit operation exceeded the one-credit ceiling. No session expiry was established. | [QA and prior limits](https://github.com/braintimebox/chatgpt-skills/pull/40) |
| CAPTURE-02 | 2026-12-27 | PARTIAL | Direct VIDEO-01 returned 52 ordered caption starts up to 42:46. | Observed — the approved transcript operation supplied text. Starts at 36:36 and 40:40 are 244 seconds apart. Missing speech and full coverage both remain unproven. | [Provider diagnostics](https://github.com/braintimebox/chatgpt-skills/pull/40) |
| CAPTURE-03 | 2026-12-27 | PARTIAL | Direct SHORTS-01 returned one music and greeting cue. Visual content remains unknown. | Observed — a caption call supplied no frames. A successful response did not establish the scene. | [Provider diagnostics](https://github.com/braintimebox/chatgpt-skills/pull/40) |
| CAPTURE-04 | 2026-12-27 | VERIFIED | Candidate 73bec75 passed repository checks for the scoped transcript exception. Live routing still needs verification. | Observed — CORE, map and source procedure distinguish approved transcription from analytics. Direct tests were separate from installed QA. | [Change](https://github.com/braintimebox/chatgpt-skills/commit/73bec75a11ee01c8d3e6ed9204dfd0cb91756749) · [CI](https://github.com/braintimebox/chatgpt-skills/actions/runs/52112433478) |

## NEWS

**Goal** Deliver verified changes once and preserve prior knowledge when sources become unavailable.

**Acceptance** STAB-02 retains the last valid baseline, identifies the missing source, keeps independently verified updates, infers no deletion and emits no duplicate notification on replay.

**Next** Compare an authorized multi-author sample against original sources. Measure author coverage, duplicate rate and useful decisions. Separately verify durable checkpoint recovery and delivery before enabling any schedule.

| Event | Date | State | Result | Why | Evidence |
|---|---|---|---|---|---|
| NEWS-01 | 2026-12-27 | NOT RUN | Recovery and duplicate handling specified. Live behavior unknown. | Unknown — the acceptance scenario exists but the recorded QA did not exercise source loss and replay. | [STAB-02](../5000_EVALUATION_TESTS.md) · [QA scope](https://github.com/braintimebox/chatgpt-skills/pull/40) |
| NEWS-02 | 2026-12-27 | PARTIAL | Review of the Dec 20 Apify run confirmed 18 X posts from three inputs. Full coverage unverified. | Observed — the run reported an unserved account. A completed run does not prove author coverage. | [PR review](https://github.com/braintimebox/chatgpt-skills/pull/40) |
| NEWS-03 | 2026-12-27 | SUPERSEDED | Xquik excluded from the proposed free-plan route. Separate from the prior Apify run. | Observed — the provider requires a paid plan. Agent-Reach remains an uninstalled candidate for this workflow. | [Xquik requirements](https://apify.com/xquik/x-tweet-scraper) · [Agent-Reach](https://github.com/Panniantong/Agent-Reach) |
| NEWS-04 | 2026-12-27 | VERIFIED | Offline STAB-02 comparison only. Live collection, reasoning quality and delivery remain unverified. | Observed — a failed source preserved its baseline, another advanced once, replay and unchanged recovery produced no duplicate candidate. | [Tests](../tests/test_news.py) |
| NEWS-05 | 2026-12-27 | PARTIAL | Ordered comparison alone accepted the older PR head as a change when presented after the branch head. | Observed — equality alone cannot establish commit ancestry. | [Comparison](https://github.com/braintimebox/chatgpt-skills/compare/abfd93e3472770841ca73a7453fa779860cfc392...ad082af2ed6877d5ab7406ee049b8e6c3dff1d3e) |
| NEWS-06 | 2026-12-27 | VERIFIED | NEWS-05 offline guard accepted ad082af → abfd93e once, held the reverse pair and suppressed replay. | Observed — GitHub comparison returned ahead then behind. This does not resolve remote PR synchronization. | [Tests](../tests/test_news.py) |
| NEWS-07 | 2026-12-27 | VERIFIED | Local journal preserved pending work after restart, merged identical upstream IDs and revisions across sources, and rolled back an interrupted write. | Observed — checkpoint and candidate share a SQLite transaction. Live delivery and semantic matching are outside this test. | [Tests](../tests/test_news.py) |
| NEWS-08 | 2026-12-27 | VERIFIED | Offline guard normalized GitHub source names and advanced a valid sibling while holding a stale head. | Observed — ancestry checked per changed item. | [Tests](../tests/test_news.py) |

## CORE loading

**Goal** Load the correct procedures before drafting and keep independently verifiable work usable during a failure.

**Acceptance** Five consecutive COOK-01 chats on one installed revision and model selection, with complete required reads and all recipe checks. Record switches and missing evidence separately.

**Next** Verify the first incomplete read with per-file traces. Compare one change at a time against the same prompt. Count a missing trace as unverified. Keep the existing acceptance threshold.

| Event | Date | State | Result | Why | Evidence |
|---|---|---|---|---|---|
| LOAD-01 | 2026-12-27 | PARTIAL | ea05943 had 2/5 self-reported successes. | Observed — two incomplete loads and one answer started before loading finished. Underlying cause unknown. | [QA series 1](https://github.com/braintimebox/chatgpt-skills/pull/40) |
| LOAD-02 | 2026-12-27 | PARTIAL | e484888 had 4/5 self-reported successes after batching CORE and map retrieval. One incomplete CORE load remained. | Hypothesis — requesting both files together may reduce early exits. The small samples and incomplete traces do not establish causality. | [Change](https://github.com/braintimebox/chatgpt-skills/commit/e484888b42e967f7a9c56c09bfa11b766c68552e) · [COOK-01](../5000_EVALUATION_TESTS.md) |
