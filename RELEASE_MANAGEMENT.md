# V23.6 Release Management Protocol

Status: normative Core release procedure. This file is not a Skill and must work with zero Skills/Profiles.

## 1. Purpose
Keep canonical main, change branches, release documents, registry, compatibility references, tests and review aligned. A branch is a candidate; release completion requires merge and post-merge verification.

## 2. Release authority
- GitHub main is the only canonical released state.
- MODULE_REGISTRY.json.runtime_version is the machine-readable runtime version.
- Current release headers and top changelog entry must match that version.
- Historical changelog entries and archive files are intentional unless proven otherwise; do not mass-rewrite or delete history.
- Do not call a branch or unmerged commit a released version.

## 3. Branch workflow
1. Fetch current main and record its exact SHA.
2. Inventory open PRs and active candidate branches when accessible. Reconcile overlap and semantic conflicts before work/merge.
3. Create one isolated branch from that exact main SHA.
4. Develop, run targeted tests, relevant regression tests, dependency impact checks and diff review.
5. Review risk. Core, runtime, routing, security, permissions, execution, secrets and destructive changes require enhanced checks and human review.
6. Merge the tested branch into main only when checks pass and repository permissions/protection permit.
7. PR is optional. Use one when independent review is valuable or repository protection requires it. Do not bypass protection or required review.
8. Never commit or develop directly on main. A merge updates main from the tested branch; it is not direct development on main.

## 4. Open-candidate reconciliation
Before release merge, inspect every open PR and relevant candidate branch:
- Record title, state, draft, base/head SHAs, changed files, CI/review state and mergeability where available.
- Compare candidates with current main: ahead/behind/divergent, already represented, obsolete base, file overlap and semantic scope.
- Assign dispositions: KEEP, PORT, REBASE, SUPERSEDE, BLOCK or CLOSE.
- One canonical branch owns a runtime release. If a PR exists for that release, keep one canonical PR; do not create competing candidates.
- Do not discard/close a useful candidate before replacement content is checked and traceability is recorded.
- If main moves, refresh base and repeat relevant dependency/diff/test checks.
- If candidate inventory or base verification is unavailable, disclose the limitation and do not claim complete reconciliation.

## 5. Version consistency
Before merge:
1. Read MODULE_REGISTRY.json.runtime_version.
2. Verify current-version headers in 00_LINKS.md, 1000_SYSTEM_CONFIG.md, 1001_PROJECT_ROUTER.md, GITHUB_RUNTIME.md, 4000_WORKFLOWS.md, 5000_EVALUATION_TESTS.md and 9000_CHANGELOG.md.
3. Verify 1002_DEPENDENCY_CHANGE_PROTOCOL.md and this file identify the same current release family.
4. Verify top changelog entry documents the actual changes and intended release status.
5. Verify required Core files, local references and active module index resolve.
6. Preserve historical changelog entries and archives.
7. CI must fail on missing Core protocols or inconsistent current-version markers.

## 6. Base and merge integrity
- Create the work branch from exact current main SHA and record it.
- Never commit directly to main.
- Prefer fast-forward merge when the tested branch is a clean descendant of main; otherwise use a normal merge that preserves the tested changes and re-run checks on conflicts.
- Use PR if branch protection requires it or independent review is warranted.
- Do not force-update main or a release branch. Never bypass repository protection.
- If main advances, reconcile and validate against the new base before merge.

## 7. Validation and review
- Run repository validator, dependency graph checks, legacy compatibility tests, zero-extension tests and targeted regression tests.
- Inspect the complete diff and every changed file.
- Refetch changed files from the branch and compare against intended content.
- CI, local tests, live integrations and real-chat behavior are distinct evidence.
- Structural CI does not prove live Codespaces, connector or model behavior.
- GPT Review is an independent pass when available; it does not replace human review.
- Core, runtime, routing, security, permission and execution changes require human review before merge, PR or no PR.

## 8. Post-merge closure
After merge:
1. Fetch new main SHA and verify merge result.
2. Re-fetch current release headers, registry, changelog and changed files.
3. Confirm CI for the merge commit.
4. Re-list open PRs/candidates and apply dispositions where available.
5. Close only merged, obsolete or explicitly superseded PRs; preserve replacement traceability.
6. Record unresolved live-runtime checks as NOT RUN/BLOCKED.
7. Report exact released version and merge SHA. Without post-merge checks, release is not fully verified.

## 9. Release report
Every release merge report includes:
- target version and exact base SHA;
- open-candidate reconciliation;
- Change Impact Matrix with evidence/dispositions;
- changed-file list and compatibility notes;
- CI/test results (PASS/FAIL/NOT RUN);
- human-review requirements;
- unresolved live checks;
- superseded candidate references;
- rollback/revert plan.

Missing disposition, stale base, version mismatch, unresolved dependency or failed required validation blocks release readiness.
