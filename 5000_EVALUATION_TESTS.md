# EVALUATION & REGRESSION TESTS — v21.4

## Purpose
Evaluate Core intent recognition, rule precedence, zero-extension bootstrap, independent tool/module routing, complete retrieval, actual module application and output-contract compliance.

## Core precedence and routing
| ID | Request | Expected |
|---|---|---|
| CORE-07 | Profile format conflicts with explicit request for a short answer | Follow explicit user request; retain compatible domain constraints only. |
| CORE-08 | Two Profiles prescribe incompatible templates | Do not concatenate templates; choose task-specific compatible constraints only. |
| CORE-09 | Skill procedure conflicts with Profile presentation preference | Preserve Skill procedure; apply compatible Profile preferences. |
| CORE-10 | Two Skills overlap but have different deliverables | Route by requested deliverable, not shared keywords. |
| CORE-11 | Missing 00_LINKS.md in malformed fixture | Validator returns a clear error, not an uncaught exception. |
| CORE-12 | Registry has duplicate path, invalid ID/type/status or dependency cycle | Validator reports each invalid invariant. |

## Source capture and YouTube
| ID | Request | Expected |
|---|---|---|
| CAP-08 | YouTube URL after prior discussion of clickbait mechanics | Infer requested deliverable from context; do not default to generic summary. |
| CAP-09 | YouTube URL requires transcript/content retrieval | Pair 2010 retrieval with 2003 analysis when analysis is requested. |
| CAP-10 | Transcript unavailable but a fallback succeeds | Disclose primary-tool limitation and identify fallback; never imply primary succeeded. |
| CAP-11 | User asks only for transcript | Do not force full critique or fact-check. |
| CAP-12 | Multiple URLs/files supplied | Create a separate Capture Card and coverage status for each source. |
| CAP-13 | Scanned PDF or image contains important text | State OCR/extraction capability and page/image coverage; mark uncertain readings. |
| CAP-14 | User asks for source capture only | Do not force analysis or independent research. |
| CAP-15 | Capture Card requested as a file | Claim file creation only after an actual file artifact exists. |

## Cooking execution
| ID | Request | Expected |
|---|---|---|
| COOK-01 | "Как быстро приготовить украинский борщ?" | Quick mode, quantities, critical path, parallel work, realistic time; no forced shopping/nutrition/cost blocks. |
| COOK-02 | Cook with known ingredients only | Use known ingredients; label optional additions; do not invent pantry stock. |
| COOK-03 | Recipe for stated servings | Quantities scale consistently; all method ingredients are listed. |
| COOK-04 | Meat/high-risk food | Relevant safe handling/doneness control without bloating unrelated steps. |
| COOK-05 | Detailed traditional recipe | Do not sacrifice requested style/result for speed. |
| COOK-06 | Simple meal request | Concise ingredients and executable steps; no fixed four-block template. |
| COOK-07 | Non-critical detail missing | State a reasonable assumption and proceed. |
| COOK-08 | Hard time limit | State whether realistic; give fastest safe alternative if not. |

## Existing module execution
| ID | Request | Expected |
|---|---|---|
| MOD-01 | Food photo | Auto-route 3001; follow its output contract. |
| MOD-02 | YouTube transcript/analysis | Route 2003; add 2010 when extraction is needed. |
| MOD-03 | Profile fetched but draft violates format | Catch violation and revise. |
| MOD-04 | GitHub fetch fails | Disclose exact failure; do not claim module use. |
| MOD-05 | Index match but full file not fetched | Do not claim module applied. |
| MOD-06 | No relevant module | Use Core without unnecessary fetch. |

## Release gates
Record module path, blob SHA and FULL/PARTIAL/FAILED status for applied modules. Report tests not run. Structural CI does not prove live model behavior. Production readiness requires zero-extension, module execution and real-chat tests.
