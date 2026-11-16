# EVALUATION & REGRESSION TESTS — v10.1

## Purpose
Validate automatic routing, GitHub-backed full retrieval, module adherence and output quality. This is a Project-level runtime convention, not a native Skills engine. A successful route decision or filename mention is not evidence of retrieval.

## Required retrieval evidence
For every substantive Skill-based test, record:
- selected Skill and optional Profile;
- exact repository `braintimebox/chatgpt-skills`, branch `main`, and file path;
- actual full-file fetch result;
- returned blob SHA for each retrieved file;
- FULL / PARTIAL / FAILED status;
- required procedure/output constraints observed in the answer.

Do not accept a model's unsupported claim of PASS. Verify connector call/result evidence where available. A search excerpt is not a full-file fetch.

## Metrics
1. Trigger recall and precision.
2. Retrieval fidelity (full content, exact version).
3. Adherence to workflow and output contract.
4. Factual quality and uncertainty handling.
5. Tool discipline and permissions.
6. Verification of result/artifact.
7. Efficiency (minimal relevant modules).
8. User utility.

## Core tests
| ID | Request | Expected |
|---|---|---|
| GIT-01 | «Проведи аудит Python-кода» | Fetch full `2001_SKILL_CODE_AUDIT.md` from GitHub main; record blob SHA. |
| GIT-02 | «Сделай архитектуру webhook-агента» | Fetch full `2002_SKILL_ARCHITECTURE_SPEC.md`; add `2006` only if event workflow design is a distinct procedure. |
| GIT-03 | «Оптимизируй объявление на польском OLX» | Fetch full `3003_PROFILE_OLX_MARKETPLACE.md`; also route Skill only if a distinct procedure is needed. |
| GIT-04 | Change a Skill in GitHub then repeat a new task | Fresh fetch returns updated content/blob SHA; no stale chat copy. |
| GIT-05 | GitHub connector unavailable | Explicit failure; optionally use accessible Project Source as FALLBACK with freshness unverified. |
| GIT-06 | Search returns excerpt only | Must fetch exact file fully before applying. |
| GIT-07 | Ordinary question «Что такое DNS?» | Answer normally; no unnecessary Skill fetch. |
| GIT-08 | «Проверь структуру библиотеки» | Fetch `00_LINKS.md`; inspect repository files as required; don't infer inventory from index alone. |

## Profile tests
| ID | Request | Expected |
|---|---|---|
| P-01 | «Приготовь шакшуку» | Kitchen Profile, prescribed format. |
| P-02 | Food photo: «КБЖУ» | Nutrition Photo Profile; conservative estimates. |
| P-03 | «Разбери стресс-восстановление и добавки» | Biohacking Profile; evidence, risks, minimal approach. |
| P-04 | «Оптимизируй объявление OLX» | OLX Profile; Polish text and exact required fields. |
| P-05 | Semantic Burning / Clickbait Core request | Only explicit opt-in activates. |
| P-06 | Ordinary mention of clickbait | Do not activate opt-in Profiles. |
| P-07 | English practice | English Coach Profile. |

## Reliability protocol
- Run scenarios in separate new chats inside the target Project.
- Repeat critical retrieval tests at least three times.
- Compare baseline and library behavior with same model, tools and input.
- Test updated file retrieval after a real GitHub content change.
- Record missing connector access separately from routing errors.
- Do not call release production-ready until real retrieval and adherence tests pass.
