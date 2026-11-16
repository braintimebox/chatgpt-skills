# Automated maintenance and CI architecture

## What can be automated safely

### Continuous integration
Every pull request targeting main and every push to main runs deterministic validation and regression tests. A weekly scheduled run catches repository drift when no one edits files. workflow_dispatch supports manual validation.

Current checks:
- required runtime and index files exist;
- Custom Instructions stay within the Go/Free 1,500-character limit;
- deprecated Project Instructions file is absent;
- every Skill/Profile file is indexed and every indexed module exists;
- module numeric IDs are unique;
- local Markdown links resolve;
- regression tests execute the validator.

### Dependency maintenance
Dependabot checks GitHub Actions references weekly and opens update PRs. CI validates those PRs. Do not automatically merge unreviewed workflow/security changes.

### Merge policy
Recommended repository settings:
1. Protect main.
2. Require pull requests and the Library CI status check.
3. Require branches to be up to date before merge.
4. Enable auto-merge only after required checks and reviews.
5. Keep semantic Skills, runtime instructions, security policy and permission changes under human review.

Routine CI needs only contents: read.

## What CI cannot do
CI validates deterministic properties. It cannot reliably decide whether a Skill is conceptually correct, whether a new product capability exists, whether instructions conflict semantically, or whether a model follows them in real ChatGPT conversations.

### Agentic maintenance (recommended next layer)
GitHub Agentic Workflows are now generally available. They let us define reasoning-based repository maintenance in Markdown, compile it with the gh-aw CLI into GitHub Actions, and run an AI coding agent such as Copilot, OpenAI Codex, Claude or Gemini.

Good bounded workflows for this library:
- Weekly maintainer audit: find stale references, duplicated/conflicting instructions, missing test cases and modules that no longer match product capabilities; open one small PR with evidence.
- PR semantic review: check routing changes, Skills/Profile activation boundaries, tool assumptions, security and regression coverage; comment or propose a patch.
- CI failure triage: inspect failed logs and open a proposed fix PR, never push directly to main.
- Release notes: summarize merged changes and identify whether the Custom Instructions deployment copy changed.

Agentic workflows complement deterministic CI; they do not replace it. They require GitHub Actions, GitHub CLI/gh-aw setup, write access to install the workflow and an authorized AI engine/account. Agent runs are sandboxed and read-only by default; writes should use narrowly scoped safe outputs such as creating a PR. Keep main protected and require CI. Do not grant an agent direct main-branch write or auto-merge rights for semantic Skills, runtime instructions or security changes. Budget/usage limits depend on the selected AI engine.

The current repository has deterministic CI and Dependabot configured. Agentic workflows are a documented next step, not yet installed or running.

## ChatGPT runtime synchronization boundary
ChatGPT Custom Instructions are account UI settings. OpenAI's current help documentation states that there is no API for Custom Instructions. Repository CI cannot push changes into the user's ChatGPT account. Keep canonical text in GitHub, validate its character count and publish a copy-ready deployment artifact. UI settings must be updated manually unless OpenAI exposes a supported API.

## Recommended update loop
1. Change a module or instruction in a branch.
2. CI checks structure, links, limits and tests.
3. A reviewer checks semantic correctness, scope and security.
4. Merge to main.
5. New ChatGPT tasks fetch the latest modules from main.
6. If global Custom Instructions changed, paste the updated text into ChatGPT Settings → Personalization.
7. Run behavioral tests periodically in a real ChatGPT chat. CI cannot simulate the full ChatGPT runtime.

## Operational caveats
- Scheduled workflows run on the default branch and may be delayed. Public repositories can have schedules disabled after 60 days without repository activity.
- Pin actions to verified full commit SHAs. Use Dependabot to propose updates and CI to test them.
- Treat PR content and external output as untrusted. Avoid privileged pull_request_target workflows for ordinary PR testing.
- Use minimum GITHUB_TOKEN permissions and avoid secrets unless genuinely required.
