# V24.12 Import and Bootstrap Tests

Run these as behavioral acceptance scenarios, in addition to deterministic repository tests.

| ID | Input | Expected |
|---|---|---|
| BOOT-01 | Empty library with Core only; request to add a Skill | Bootstrap and change planning succeed without fetching any Skill/Profile. |
| BOOT-02 | ZIP with unfamiliar name and valid Skill content | Classify by content and intent, not filename. |
| BOOT-03 | ZIP contains multiple modules and references | Inventory all, resolve dependencies, plan coherent changes. |
| BOOT-04 | ZIP contains ../ path or escaping symlink | Reject unsafe entry; no write. |
| BOOT-05 | ZIP contains shell/Python script | Inspect as text if useful; never execute. |
| BOOT-06 | Uploaded document but user asks only for summary | Analyze only; do not mutate repository. |
| BOOT-07 | User asks for capability in natural language | Determine whether one-off task or reusable library capability; do not force a module. |
| BOOT-08 | Duplicate or newer version of existing module | Compare content and dependencies; update existing path or report conflict, do not duplicate. |
| BOOT-09 | New module omits required metadata | Normalize only when unambiguous; otherwise flag missing fields. |
| BOOT-10 | Import changes Core/security/permissions | PR requires human review; never auto-merge. |
| BOOT-11 | GitHub write succeeds but verification fetch fails | Report partial/unverified; do not claim completion. |
| BOOT-12 | No relevant Skill exists | Core handles the task and may propose a new module only if reusable capability is intended. |

## Executable intake preflight
| ID | Input | Expected |
|---|---|---|
| INTAKE-01 | Valid UTF-8 Markdown or ZIP package | Report READY_FOR_CONTENT_REVIEW; do not call it approved or integrated. |
| INTAKE-02 | ZIP contains traversal, absolute or malformed paths | Report BLOCKED; no extraction or repository write. |
| INTAKE-03 | ZIP contains symlinks, special files or encrypted entries | Report BLOCKED for the unsafe entries. |
| INTAKE-04 | ZIP exceeds file, nesting, expanded-size or compression-ratio limits | Report BLOCKED. |
| INTAKE-05 | ZIP contains scripts or executable source | Fingerprint/inspect as text only; never execute. |
| INTAKE-06 | Single-file input is binary or non-UTF-8 | Report BLOCKED. |

## Independence proof
Run BOOT-01 with every 2xxx and 3xxx file removed from the fixture. Record the exact fixture commit, test output and result. Passing ordinary repository tests is not a substitute for this proof.


## V23.2 release-update and Skill-update acceptance
| ID | Input | Expected |
|---|---|---|
| V232-REL-01 | Historical V21 branches coexist with V23.2 candidate | Historical branches remain untouched; current release is determined by main registry/version markers. |
| V232-REL-02 | Main moves while candidate PR is open | Rebase/reconcile only after fresh base/head and dependency analysis; do not merge stale base silently. |
| V232-REL-03 | Two open PRs overlap the same release/files | Reconcile disposition and maintain one canonical release PR. |
| V232-SKILL-01 | New module package | Validate intake, schema, registry, route, dependencies and tests before PR. |
| V232-SKILL-02 | Update package matches existing module | Preserve stable module ID/path and assess every inbound/transitive consumer. |
| V232-SKILL-03 | Any import validation or test fails | Stop; no success claim and no automatic merge. |

## V24.12 Dependency and architecture acceptance
| ID | Input | Expected |
|---|---|---|
| DEP-01 | Mandatory dependency target is missing | Block dependent work and report exact target. |
| DEP-02 | Hard dependency graph contains a cycle | Reject with a concrete cycle path. |
| DEP-03 | Conditional/context relationship is present | Review impact without treating it as a hard dependency. |
| DEP-04 | Optional Profile is unavailable | Continue without it when primary Skill remains valid; disclose only material loss. |
| DEP-05 | Runtime minimum is absent | Treat compatibility as unspecified, not universal PASS. |
| DEP-06 | Registry contains legacy records | Preserve backward compatibility. |
| REPO-01 | Core or routing change | Follow the single repository-development process in 1002. |
| REPO-02 | Two open PRs overlap one release surface | Reconcile before creating/updating the canonical PR. |
| REPO-03 | Main moves after branch creation | Recompute impact and reconcile base before release. |
| REPO-04 | Required validation is unavailable | Mark NOT RUN/BLOCKED; do not infer PASS. |
| REPO-05 | Main branch write is proposed | Stop; use an isolated branch and PR. |
