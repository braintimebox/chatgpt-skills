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

A semantic review agent could draft a PR, but needs a separately authorized model/API integration, budget, secrets and strict permission boundaries. It must not directly overwrite main or account settings.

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
