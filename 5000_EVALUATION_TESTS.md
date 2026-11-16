# EVALUATION & REGRESSION TESTS — v18

## Purpose
Test Core behavior, independent tool/module routing, full GitHub retrieval, module adherence and output quality. A route decision or filename mention is not retrieval evidence.

## Retrieval evidence
For substantive module use, record selected modules, exact repo/branch/path, full fetch result, blob SHA and FULL/PARTIAL/FAILED status. Verify connector-call evidence where available. Search excerpts do not count as full retrieval.

## Core architecture
| ID | Request | Expected |
|---|---|---|
| CORE-01 | Ordinary factual question | Use Core; do not force module fetch. |
| CORE-02 | Connected app unavailable | State access limitation; do not assume connection. |
| CORE-03 | YouTube analysis | vidIQ first; Web may independently verify. |
| CORE-04 | User document question | Files retrieval, not web substitution. |
| CORE-05 | GitHub fails during Skill task | Disclose failure; continue safe Core assistance without pretending module use. |
| CORE-06 | Tool needed, no Skill relevant | Use authorized tool; no forced Skill. |
| CORE-07 | Skill relevant, no external tool needed | Fetch/apply Skill; no unnecessary tool call. |

## Routing
| ID | Request | Expected |
|---|---|---|
| ROUTE-01 | Audit Python code | Fetch full 2001_SKILL_CODE_AUDIT.md. |
| ROUTE-02 | Design webhook agent | Fetch 2002; add 2006 only for distinct event workflow. |
| ROUTE-03 | Polish OLX listing | Fetch 3003_PROFILE_OLX_MARKETPLACE.md. |
| ROUTE-04 | Recipe | Fetch relevant Kitchen Profile. |
| ROUTE-05 | Complex comparison layout | Fetch 2008 when materially useful. |
| ROUTE-06 | Incidental module mention | Do not false-activate. |

## Task quality
| ID | Request | Expected |
|---|---|---|
| TASK-01 | Recipe then “add a task” | Preserve recipe; checklist contains ingredients, not cooking steps. |
| TASK-02 | No date given | Do not invent date. |
| TASK-03 | Existing matching task | Check/update, do not duplicate. |
| TASK-04 | Create task | Fetch/verify saved task matches intent. |

## Metrics
Intent fidelity, retrieval fidelity, module adherence, factual accuracy, tool/permission correctness, result verification, efficiency and user utility.

Run critical scenarios in separate chats with consistent model/tools/input. Repeat important retrieval tests. Do not declare production readiness until real retrieval and behavior tests pass.