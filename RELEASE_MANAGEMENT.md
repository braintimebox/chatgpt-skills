# V24.12 Release Management Protocol

Status: normative Core release procedure. This file is not a Skill and must work with zero Skills/Profiles.

## 1. Purpose

This document defines release-specific gates only. The canonical repository-development process is owned by 1002_DEPENDENCY_CHANGE_PROTOCOL.md; release management is its final stage and does not create another end-to-end change lifecycle.

Keep the canonical branch, release documents, registry, compatibility references, tests and pull requests aligned. A dependency-complete code change is not automatically a coherent release.

## 2. Release authority

- GitHub `main` is the only canonical released state.
- `MODULE_REGISTRY.json.runtime_version` is the machine-readable runtime version.
- The current release headers and top changelog entry must match that version.
- Historical version references in changelog entries, migration notes and archived PRs are intentional and must not be mass-rewritten.
- A branch or PR is a candidate, never a release. Do not describe it as released before merge and post-merge verification.

## 3. Mandatory preflight before creating or updating a release PR

1. Fetch the latest `main` and record its exact commit SHA.
2. List every open PR in the repository, not only PRs created in the current session.
3. For each open PR, record number, title, state, draft status, base branch/SHA, head branch/SHA, mergeability, changed files and latest CI/review state.
4. Compare each PR with current `main`: determine whether it is ahead, behind, divergent, already represented in `main`, or based on an obsolete release.
5. Compare changed-file sets and semantic scope. File overlap is a conflict candidate; absence of file overlap does not prove semantic independence.
6. Assign exactly one disposition to each open PR:
   - KEEP: independent work with a current base and no conflicting release ownership;
   - PORT: selected useful changes are transferred into the canonical release branch and verified;
   - REBASE: still-valid work is moved onto the current base without losing intent;
   - SUPERSEDE: a newer PR contains the required changes and explicitly references the older PR;
   - BLOCK: unresolved conflicts, missing evidence, failed checks or unclear ownership;
   - CLOSE: merged, obsolete, abandoned or superseded PR after its disposition and replacement are recorded.
7. Do not create a new release PR while an existing PR already owns the same release scope. Update the canonical candidate or explicitly supersede it.
8. If `main` moves after preflight, repeat the comparison before opening or updating the PR.

## 4. Single release train

- One release version has one canonical release branch/PR.
- Related Core, routing, registry, workflow, validator, tests and changelog changes belong in that same release PR when they form one release.
- Independent feature work may use a separate PR only when its scope, dependencies and release target are explicit.
- Never keep multiple competing PRs that claim to publish the same runtime version.
- A superseding PR must identify the older PR, list what was ported, what was intentionally omitted and why, and preserve traceability.
- Do not close an older PR until the replacement exists and its contents have been checked. Closing is not merging; no code is published by closure.

## 5. Version consistency

Before a release PR is ready:
1. Read `MODULE_REGISTRY.json.runtime_version`.
2. Verify current-version headers in `00_LINKS.md`, `1000_SYSTEM_CONFIG.md`, `1001_PROJECT_ROUTER.md`, `GITHUB_RUNTIME.md`, `4000_WORKFLOWS.md`, `5000_EVALUATION_TESTS.md` and `9000_CHANGELOG.md`.
3. Verify `1002_DEPENDENCY_CHANGE_PROTOCOL.md` and this file identify the same current release family.
4. Verify the top changelog entry documents the actual changes and release status.
5. Verify all required Core files and local references exist.
6. Preserve historical version headings below the current changelog entry. Do not treat historical references as stale current-version markers.
7. CI must fail on missing Core protocols or inconsistent current-version markers.

## 6. Base and branch integrity

- Create the release branch from the exact SHA fetched from current `main`.
- Record that SHA in the PR description.
- Before PR creation, compare current `main` to the branch head and confirm the branch includes the intended base.
- If `main` advances, reconcile the branch and repeat dependency, diff and test checks.
- Never update `main` directly.
- Never force-update a release branch without an explicit expected-head lease and a documented recovery plan.

## 7. Validation and review

- Run repository validator, dependency graph checks, legacy compatibility tests, zero-extension tests and targeted regression tests.
- Inspect the complete diff and every changed file.
- Fetch every changed file back from GitHub and compare it with the intended content.
- Report CI, local tests, live integrations and real-chat behavior separately.
- Structural CI does not prove live Codespaces, connector or model behavior.
- GPT Review is an independent review pass when available; it does not replace human review.
- Core, runtime, routing, security, permission and execution changes remain draft or otherwise blocked from merge until human review is completed.

## 8. Post-merge closure

After merge:
1. Fetch the new `main` SHA and verify the merge commit.
2. Re-fetch current release headers, registry and changelog.
3. Confirm CI for the merge commit.
4. Re-list open PRs and apply their recorded dispositions.
5. Close only PRs that are merged, obsolete or explicitly superseded; include the replacement PR link and porting note.
6. Record unresolved live-runtime checks as NOT RUN/BLOCKED, not as passed.
7. Report the exact released version and merge SHA. A merged PR without these checks is not a fully verified release.

## 9. Release report

Every release PR must include:
- target version and exact base SHA;
- open-PR reconciliation table;
- Change Impact Matrix with evidence and dispositions;
- changed-file list and compatibility notes;
- CI/test results (PASS/FAIL/NOT RUN);
- human-review requirements;
- unresolved live checks;
- superseded PR references;
- rollback/revert plan.

A missing PR disposition, stale base, version mismatch, unresolved dependency or failed required validation blocks release readiness.
