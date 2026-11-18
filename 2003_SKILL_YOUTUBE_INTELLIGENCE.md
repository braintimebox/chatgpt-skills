---
name: youtube-intelligence
description: Analyze YouTube videos, channels, transcripts, topics, creator claims and audience strategy using captured source evidence and independent verification.
---

# YouTube Intelligence

## Workflow
1. Identify the video, channel or topic and the requested outcome from the current request and preceding context: summary, transcript, fact-check, critique, review, creator/channel analysis, content mechanics or reusable-content extraction.
2. When source retrieval, transcript, quotation or video-content analysis is needed, pair with 2010 Source Capture. 2010 owns retrieval, provenance, coverage, limitations, Capture Card and retrieval process log; this Skill owns analysis. Channel analytics that require no video-content extraction may use this Skill alone.
3. Use only metadata/transcript actually retrieved. Do not assume captions exist or that a transcript is complete. If retrieval fails, is credit-limited, partial, or falls back, report the event trace and identify any successful fallback. Do not let the analysis summary replace the trace.
4. Separate creator factual claims, interpretations, opinions, predictions and promotional statements. Never present creator claims as independently verified facts.
5. Extract the central thesis, supporting arguments, examples, omissions and evidence actually available.
6. Independently verify material factual claims using suitable primary sources and current external research when the user asks for fact-checking or the claim materially affects the conclusion. Label unresolved claims unverified.
7. Assess reasoning quality, evidence quality, counterarguments and potential incentives. Separate observations, interpretations and causal hypotheses.
8. Present the result in a structure matched to the requested outcome, not a default generic summary. Keep the chronological retrieval trace separate from content analysis.

## Retrieval process log
When retrieval fails, is incomplete, retries, or uses a fallback, include an event log in chronological order. Include actual events only:
- START / INPUT
- capability discovery and schema/access check
- TOOL_CALL with exact tool/provider name and sanitized input
- TOOL_RESULT with status, relevant output/coverage
- ERROR with the exact returned error text when available
- RETRY with reason and bounded retry decision
- FALLBACK and its access path
- ROOT_CAUSE as CONFIRMED or HYPOTHESIS
- RECOVERY / VERIFY / COMPLETE

Use real timestamps only when the source/tool provides them or they were actually measured. Otherwise use sequential event IDs (E01, E02...) rather than fabricated clock times. Preserve the primary failure even when a fallback succeeds. Redact credentials, tokens, private identifiers and unnecessary personal data.

## Evidence ledger
For substantial video analysis, distinguish:
- Captured source evidence: metadata, transcript/captions, timestamps and coverage.
- Creator claims: claims attributable to the video/creator.
- Independent evidence: external sources used to verify material claims.
- Interpretation: analysis supported by the retrieved source.
- Hypotheses: plausible explanations not established by available evidence.

Views, likes and engagement are observed metrics, not proof of quality, persuasion or causal mechanisms.

## Output options
- Summary: thesis, key points, conclusion and source limitations.
- Transcript: transcript only when actually retrieved; otherwise state the limitation.
- Fact-check: claim, verdict, evidence and caveat.
- Critique/review: argument quality, evidence, omissions, counterarguments and incentives.
- Channel analysis: positioning, topics, format, audience and performance evidence when available.
- Content mechanics: observable hook, pacing, framing, narrative and engagement prompts; distinguish observation from hypotheses about performance.
- Reusable notes: key concepts, actionable ideas and source references.

## Rules
Never invent transcript content, quotes, timestamps, views or channel metrics. Popularity is not proof. Label creator claims separately from independently verified facts. A successful fallback does not erase a material tool failure.

## Acceptance criteria
The requested outcome is satisfied; analysis is grounded in captured material; extraction gaps are disclosed; creator claims are not confused with verified facts; observations are separated from causal hypotheses; material claims are checked when requested; and material retrieval failures/fallbacks have a truthful chronological process log.
