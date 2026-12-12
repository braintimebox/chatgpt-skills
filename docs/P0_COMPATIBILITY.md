# P0 compatibility — staged candidate

Base is the current existing release candidate PR #32 at 288d34f91be554ef36a485d2879e6e47a43efbf3, which is based on main d2415b1411447a72193173b6f9f385c1dba0dcc9. This isolated branch is not another release PR. It may be ported to the existing release candidate after review.

- COMMON compatibility: adapted only the v1.1 reference from PR #36, whose complete CORE v3.3 and Kitchen changes are not adopted here. The exact legacy COMMON v2.0 was not available.
- Canonical runtime/route map/registry authority unchanged.
- 1500 and 5000 builds share the existing compact instructions plus an explicit expanded appendix; validate both and reject drift.
- No live paid operations, no settings changes, no merge. Structural CI and live-chat acceptance are separate.
- Rollback: discard this isolated branch or revert its candidate commit. The existing main, PR #32 and PR #36 remain untouched.

Other open PRs require reconciliation before release. In particular #33/#34 conflict on runtime authority, #35 contains presentation/capture work, #36 contains routing and kitchen candidate work, #37 contains test improvements. This patch is not a claim that those changes are integrated.
