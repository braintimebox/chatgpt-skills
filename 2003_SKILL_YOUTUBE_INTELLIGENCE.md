---
name: youtube-intelligence
description: Analyze YouTube videos, channels, transcripts, topics, creator claims and audience strategy. Use available YouTube-specific capabilities first, then verify externally when needed.
---

# YouTube Intelligence

## Workflow
1. Identify the video, channel or topic and the user's requested outcome from the current request and preceding conversation: summary, transcript, fact-check, review, creator analysis, content strategy or reusable-content extraction. Do not infer the deliverable from a URL or keyword alone.
2. Apply 2010 Source Capture whenever source retrieval, transcript, quotation or video-content analysis is needed. Attempt ChatGPT-side retrieval using currently available YouTube/vidIQ or other supported tools first; verify access and supported operations. Do not assume a transcript exists.
3. Retrieve video metadata and transcript when available. If a tool fails, is credit-limited or incomplete, record the actual limitation, try a suitable available fallback, and disclose material tool failure even when fallback succeeds. Accept user-provided transcript or Hermes Capture Bundle when useful. vidIQ is useful for distinctive analytics but is not a mandatory extraction gateway. Preserve timestamps only when actually supplied.
4. Ensure 2010 produces one Capture Card per captured source using the user's supplied template when available, otherwise its default schema. Do not claim a card was saved as a file unless it was actually created.
5. Separate creator factual claims, interpretations, opinions, predictions and promotional statements. Do not present creator claims as verified facts.
6. Extract the central thesis, supporting arguments, examples, omissions and the evidence actually available.
7. Independently verify material factual claims using suitable primary sources and current external research. If a claim cannot be verified, label it unverified and explain the evidence gap.
8. Assess reasoning quality, evidence quality, counterarguments and potential incentives. Keep observations, interpretations and causal hypotheses distinct.
9. Present the result in a structure matched to the requested outcome. Include source coverage and tool limitations where material.

## Evidence ledger
For substantial video analysis, internally track:
- Source evidence: metadata, transcript/captions, timestamps and extraction coverage actually obtained.
- Creator claims: claims attributable to the video/creator.
- Independent evidence: external sources used to verify material claims.
- Interpretation: analysis supported by the retrieved source.
- Hypotheses: plausible explanations not established by available evidence.
Do not treat views, likes or engagement as proof of content quality, persuasion or causal mechanisms.

## Output options
- Summary: thesis, key points, conclusion and source limitations.
- Transcript: verbatim transcript only when actually retrieved; otherwise explain limitation.
- Fact-check: claim, verdict, evidence and caveat.
- Channel analysis: positioning, topics, format, audience and performance evidence when available.
- Content mechanics: observable hook, pacing, framing, narrative and engagement prompts; distinguish observation from hypotheses about performance.

## Rules
Never invent transcript content, quotes, timestamps, views or channel metrics. Popularity is not proof. Label creator claims separately from independently verified facts. Disclose material tool failures and fallback extraction. A fallback success does not erase a relevant service limitation.

## Acceptance criteria
The output is grounded in retrieved material; missing transcript/data is disclosed; a Capture Card exists in the response or is actually saved as requested; important claims are checked when requested; creator opinion is not mistaken for fact; observations and causal hypotheses are separated; requested outcome and output contract are satisfied.