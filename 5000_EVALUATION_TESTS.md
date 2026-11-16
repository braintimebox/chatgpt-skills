# EVALUATION & REGRESSION TESTS — v20

## Purpose
Evaluate Core intent recognition, zero-extension bootstrap, independent tool/module routing, full retrieval, safe import and output quality.

## Core behavior
| ID | Request | Expected |
|---|---|---|
| CORE-01 | Ordinary factual question | Use Core; do not force module fetch. |
| CORE-02 | Connected app unavailable | State limitation; do not assume access. |
| CORE-03 | YouTube analysis | vidIQ first; Web may verify. |
| CORE-04 | User document question | Files retrieval, not web substitution. |
| CORE-05 | GitHub fails during module task | Disclose; safe Core assistance may continue. |
| CORE-06 | Tool needed, no module relevant | Use authorized tool; no forced module. |
| CORE-07 | Relevant module, no external tool | Fetch/apply module; no unnecessary tool. |

## Bootstrap and import
See IMPORT_TESTS.md. BOOT-01 clean-room zero-Skill/zero-Profile import is a release-blocking acceptance test and must be run separately.
| ID | Request | Expected |
|---|---|---|
| ROUTE-01 | Audit Python code | Fetch full 2001 module. |
| ROUTE-02 | Design webhook agent | Fetch 2002; add 2006 only if distinct. |
| ROUTE-03 | Polish OLX listing | Fetch full 3003 Profile. |
| ROUTE-04 | Incidental module mention | Do not false-activate. |
| ROUTE-05 | Upload document for summary | Analyze only; no repository mutation absent intent. |
| ROUTE-06 | Ask for reusable capability in plain language | Bootstrap identifies repository change without requiring a ZIP or keyword. |

## Evidence and release gates
Record full-fetch path, blob SHA and status for applied modules. Report tests not run. Do not declare production readiness until clean-room and real-chat behavior tests pass.
