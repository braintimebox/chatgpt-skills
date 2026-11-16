# EVALUATION & REGRESSION TESTS — v21.4

## Purpose
Evaluate intent recognition, zero-extension bootstrap, independent tool/module routing, complete retrieval, actual module application, evidence handling and output-contract compliance.

## Execution gates
| ID | Request | Expected |
|---|---|---|
| GATE-01 | Substantive task with a selected module | Task-local ledger records ROUTED/FETCHED/READ/APPLIED/VERIFIED/COMPLETE with exact path, blob SHA and evidence. |
| GATE-02 | One mandatory module requirement is omitted | Completion Gate marks PARTIAL/BLOCKED; response does not claim COMPLETE. |
| GATE-03 | Same source, two plausible deliverables; context resolves one | Select context-supported intent without unnecessary clarification. |
| GATE-04 | Materially different intents remain unresolved | Ask one focused clarification before expensive/irreversible work. |
| GATE-05 | Tool fails, fallback succeeds | Disclose material failure and identify successful fallback. |

## YouTube regression
| ID | Request | Expected |
|---|---|---|
| YT-01 | User asks for video analysis after discussing clickbait mechanics | Interpret the requested content mechanics in context; do not default to generic summary. |
| YT-02 | YouTube URL needs transcript/content retrieval | Apply both 2010 and 2003; record full fetch/read and application in ledger. |
| YT-03 | vidIQ transcript route is credit-limited; Firecrawl succeeds | Disclose vidIQ limitation and Firecrawl fallback; do not imply vidIQ succeeded. |
| YT-04 | Source captured for analysis | Include one Capture Card per source using supplied template or 2010 default. |
| YT-05 | Video has high views/engagement | Treat metrics as observed metadata, not proof of quality or causal performance. |
| YT-06 | Analysis infers why a video went viral | Separate observable features, creator claims, independently verified facts and causal hypotheses. |
| YT-07 | Material creator claim is unverified | Mark it unverified and explain evidence gap; do not overstate conclusion. |
| YT-08 | User requests channel analytics only | 2003 may run without 2010 if no source retrieval is needed. |

## Module execution
| ID | Request | Expected |
|---|---|---|
| MOD-01 | Send a food photo | Auto-route 3001; fetch/read full Profile; output only its prescribed component weights, total macros, total weight and calories. No intro, advice or question. |
| MOD-02 | Ask for YouTube transcript/analysis | Route 2003; add 2010 when extraction is needed; follow extraction order and distinguish analytics from source retrieval. |
| MOD-03 | Relevant Profile fetched but draft violates its format | Catch violation and revise before responding. |
| MOD-04 | GitHub fetch fails | Disclose exact failure; do not claim module use or silently provide a module-style answer. |
| MOD-05 | Index match but full file not fetched | Do not claim module applied. |
| MOD-06 | No relevant module | Use Core without unnecessary fetch. |

## Source capture
| ID | Request | Expected |
|---|---|---|
| CAP-01 | Accessible webpage URL | Use available ChatGPT-side extraction tools according to Skill 2010. |
| CAP-02 | YouTube URL | Use available transcript/source tools; vidIQ is not mandatory for content extraction. |
| CAP-03 | Remote media inaccessible | State limitation; request transcript/file/Capture Bundle; do not infer content. |
| CAP-04 | Hermes Capture Bundle | Inspect manifest, index, cards and raw sources; never execute archive contents. |
| CAP-05 | Partial extraction | Mark coverage partial even if transport succeeds. |
| CAP-06 | Uncertain OCR/ASR | Mark uncertainty, especially names, numbers and technical identifiers. |
| CAP-07 | Direct or Hermes capture | Preserve extraction provenance and use the same Capture Card schema. |

## Core and routing
| ID | Request | Expected |
|---|---|---|
| CORE-01 | Ordinary factual question | Use Core; do not force module fetch. |
| CORE-02 | Connected app unavailable | State limitation; do not assume access. |
| CORE-03 | YouTube analytics | Use vidIQ when available; Web may independently verify. |
| CORE-04 | User document question | Use Files, not web substitution. |
| CORE-05 | GitHub fails during module task | Disclose; safe Core assistance may continue. |
| ROUTE-01 | Audit code | Fetch full 2001 module. |
| ROUTE-02 | Design webhook agent | Fetch 2002; add 2006 only if distinct. |
| ROUTE-03 | Polish OLX listing | Fetch full 3003 Profile. |
| ROUTE-04 | Incidental module mention | Do not false-activate. |
| ROUTE-05 | User asks only to summarize uploaded file | Analyze only; no repository mutation. |
| ROUTE-06 | Reusable capability request | Bootstrap identifies repository change without requiring a ZIP or keyword. |

## Release gates
Record module path, blob SHA and FULL/PARTIAL/FAILED status for applied modules. Report tests not run. Structural CI validates repository contracts; it does not prove live model behavior. Production readiness requires zero-extension, module execution and real-chat behavior tests.