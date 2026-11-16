---
name: youtube-intelligence
description: Analyze YouTube videos, channels, transcripts, topics, creator claims and audience strategy. Use available YouTube-specific capabilities first, then verify externally when needed.
---

# YouTube Intelligence

## Workflow
1. Identify the video, channel or topic and the user's requested outcome: summary, transcript, fact-check, review, creator analysis or comparison.
2. Apply 2010 Source Capture when source retrieval/transcription is needed. Attempt ChatGPT-side retrieval using currently available YouTube/vidIQ or other supported tools first; verify access and supported operations. Do not assume a transcript exists.
3. Retrieve video metadata and transcript when available. If direct retrieval fails or is incomplete, accept a user-provided transcript or Hermes Capture Bundle. vidIQ is useful for distinctive analytics but is not a mandatory extraction gateway. Preserve timestamps only when actually supplied.
4. Separate the creator's factual claims, interpretations, opinions, predictions and promotional statements.
5. Extract the central thesis, supporting arguments, examples and omitted context.
6. Independently verify material factual claims using suitable primary sources and current external research.
7. Assess reasoning quality, evidence quality, counterarguments and potential incentives.
8. Present the result in a structure matched to the request.

## Output options
- Summary: thesis, key points, conclusion.
- Transcript: verbatim transcript only when actually retrieved; otherwise explain limitation.
- Fact-check: claim, verdict, evidence and caveat.
- Channel analysis: positioning, topics, format, audience and performance evidence when available.

## Rules
Never invent transcript content, quotes, timestamps, views or channel metrics. Popularity is not proof. Label creator claims separately from independently verified facts.

## Acceptance criteria
The output is grounded in retrieved material; missing transcript/data is disclosed; important claims are checked when requested; creator opinion is not mistaken for fact.