---
name: youtube-intelligence
description: Analyze YouTube videos, channels, transcripts, topics, creator claims and audience strategy using captured source evidence.
---

# YouTube Intelligence

Version: v25.0.0

## Activation trigger

- For video URLs routed to 2010, use its transcript retrieval path; when CORE selects @Lecture, use returned notes and COMMON POST without duplicate retrieval. A Community /post/ URL is not a video transcript request: 2010 captures body/media; 2003 synthesizes and 2008 presents the source-only brief. Explicit task/format takes precedence.
- If the surrounding conversation establishes a YouTube analysis task, follow that intent and use 2010 to retrieve the transcript/source content needed.
- Retrieval alone does not imply summary, critique, fact-check or Architect analysis. The CORE-selected standalone video brief is an explicit default; transcript-only or another requested format overrides it.
- Use the `youtube-analysis-input` v1.0 handoff for captured YouTube content. If capture is blocked or partial, report the actual result and available fallback.


## Workflow
1. Resolve the requested deliverable from the request and conversation: summary, transcript, fact-check, critique, review, creator/channel analysis, content mechanics or reusable extraction.
2. When required source evidence is not already available, pair with 2010 Source Capture if CORE selects that path. Reuse actual upstream evidence; do not repeat capture merely because this Skill is loaded. 2010 owns retrieval, provenance, coverage, Capture Card, process log and the structured `youtube-analysis-input` v1.0 handoff; this Skill owns video-specific analysis. Consume only fields actually supplied by that contract.
3. For a default video brief, extract the main idea, actionable steps, numbers and rare terms from verified material. Label claims and gaps. Separate returned notes from transcripts. Use only metadata/transcript actually retrieved. Disclose transcript coverage, language and extraction limits. Never treat metadata, summaries or snippets as a substitute for video content.
4. Separate creator factual claims, interpretations, opinions, predictions and promotion. Never present creator claims as independently verified facts.
5. Extract thesis, supporting arguments, examples, omissions and evidence present in the captured source.
6. Independently verify material claims when requested or when they materially affect conclusions. Use Skill 2000 when fresh research, primary-source checks or broader corroboration are needed. Label unresolved claims unverified.
7. When the task also includes user-supplied reports, datasets or documents, use Skill 2005 for structured file inspection; do not treat it as a substitute for video retrieval or analysis.
8. Assess reasoning, evidence, counterarguments, omissions and incentives. Distinguish observations, interpretations and hypotheses.
9. Match the output to the requested outcome. Do not force a critique, Architect format or full summary when the user asked for a narrow task.

## Video brief and personal knowledge
When CORE selects the Golden Reference video brief or the user requests practical analysis, produce youtube-video-brief v1.0 for 2008: source identity/metadata, source thesis, 1–3 prioritized practical findings (target, why, evidence/timecode, risk or uncertainty), rare terms/mechanisms or overlooked contradictions, one next action, chronological findings with source timecodes when available, coverage/provenance/cost and verified saved-artifact links when available. Do not recapture.
- Personal insight: provide one compact copy-ready quotation-style takeaway grounded in the captured source and relevant established user goals. Label it **assistant synthesis** (not a verbatim author quote). Distinguish creator advice, independent evidence and your conditional recommendation. When evidence or relevance is insufficient, disclose that instead of projecting needs, inventing targets or making a generic maxim. Explicit personal-insight requests make this field primary.
- Prefer 1–3 specific practical orientations: what to prioritize/ignore, why it matters, evidence and risk; use one realistic next action. No invented measurements, demographics or guaranteed results. Claim verification is a distinct 2000 task when materially necessary. Pass the original 2010 limitations unchanged; partial coverage bounds interpretation.

## Community handoff
A YouTube video URL and a post have separate contracts. Require no transcript for a post. Inspect attachment coverage before handing off.
Consume youtube-community-input v1.0 from 2010: post identity, exposed metadata, exact post_text, ordered media observations/OCR/transcript, method, expected/inspected count, coverage and limitations. Synthesize the author's main idea, key insights, meaningful figures and practical implications only when supported/requested. Separate author statements, independent facts and interpretation. Do not fill missing media from other cards. Uninspected material media/uncertain coverage caps status at PARTIAL; no useful content means BLOCKED. Pass youtube-community-brief v1.0 to 2008: source identity, supported synthesis, actual media order, coverage/status and limitations. Carry the original 2010 evidence forward by reference: post_text, provenance and each media_index with its observation or missing state and uncertainty. Keep gaps at their original positions. An inaccessible original stays unverified even when a supplied copy is complete. Explicit extraction/translation/raw text/other task wins over brief; no unrequested fact-check.

## 2010 handoff contract

When 2010 performs video capture, consume its `youtube-analysis-input` v1.0 handoff:
- Read source identity, available metadata, requested/returned language, actual retrieval method(s), coverage status and limitations.
- Treat transcript text as source evidence only when supplied. Timestamps/segments exist only when the capture source actually returned them.
- Do not reconstruct missing transcript text, metadata, language, coverage or timestamps.
- If status is CONTENT_PARTIAL, restrict analysis to the captured range. If CONTENT_BLOCKED or transcript is absent, do not present metadata as video-content analysis; explain the blocker.

## Learning a demonstrated procedure
When requested, use 2010's linked evidence. Separate original author files from a procedure inferred from observed material. For the latter give prerequisites, ordered actions, expected output and a reproducible check. Tie steps to real timestamps, frames or file paths. Mark gaps instead of inventing commands. If speech is unavailable, label any independent file analysis separately. Never claim that a reconstruction is the original Skill, installed or tested without evidence. Refer any requested import to the existing intake protocol.

## Transcript vs analytics separation

- Skill 2003 must never delegate transcript acquisition to vidIQ merely because the vidIQ app is installed or its video-analysis workflow can also display transcript text.
- For video-content work, Skill 2010 retrieves the available transcript/captions or other source evidence; Skill 2003 analyzes that captured content. Skill 2000 is used only for independent claim verification or fresh research when requested or materially needed.
- In 2003, vidIQ is optional and is reserved for distinct analytics capabilities such as channel/video performance, SEO, retention metrics, competitor research, packaging and publishing. It is not a transcript gateway or a prerequisite for content-only analysis.
- A zero vidIQ credit balance, unavailable connection, failed browser/provider operation or unavailable vidIQ task Skill must not stop free source retrieval or analysis of already captured content. Continue through 2010's permitted retrieval paths and complete the 2003 work to the extent supported by evidence.
- For a combined request, preserve the sequence **2010 → 2003 → vidIQ only for the analytics portion**. Only 2010 may use the explicitly approved CAP-TX transcript reserve before analysis. Never reacquire captions in 2003.

## Channel and video analytics handoff

For requests that depend on channel analytics, channel performance, keyword demand, packaging, retention, competitor discovery or publishing, prefer the installed vidIQ app's matching native task Skill when it is available in the current ChatGPT session. Examples include:
- analytics-driven channel/video performance diagnosis, distinct from transcript acquisition and content-only interpretation;
- next-video planning, idea discovery and trend evaluation;
- title/thumbnail packaging and YouTube SEO;
- retention and new-upload review;
- comment insights and competitor watchlists;
- YouTube metadata changes and social publishing.

The vidIQ task Skill owns its provider-specific workflow, tool selection, schemas, credit prices, account/authorization checks, asynchronous-job lifecycle and recovery steps. Obtain explicit user approval before consequential side effects. This rule applies to any paid operation or account-changing action; the native task Skill supplies the exact approval and cost procedure. Use only its currently exposed tools and live pricing. Do not maintain a second fixed catalog of vidIQ operation names or credit prices in this repository Skill. If the app/task Skill is unavailable, state the gap and continue only with a genuinely distinct permitted method; do not pretend private analytics or provider features were available.

This repository Skill continues to own evidence-grounded interpretation of YouTube content and the `youtube-analysis-input` v1.0 handoff from Skill 2010. Do not treat metadata or channel metrics as a substitute for video-content evidence. Distinguish public metrics from authorized private Studio analytics. Paid provider calls require the selected native task Skill's explicit cost/approval procedure.

## Architect mode (Profile 3004)
Use when explicitly requested or the captured source's central value is a systemic mechanism, strategy, process failure, resource loss, conflict, leverage or operating-model shift and context supports it. Load Profile 3004 as a cross-source overlay after the primary method (2003, 2000 or 2005); never as retrieval or replacement. Apply its evidence and clickbait rules: strong honest hook; no invented drama, metrics, causation or projection onto the user. Prefer three sections by default, at most four; add a fourth final-shot/action section only when it contributes distinct value. Profile 3004 owns structure, optional manifesto and practical framing.

## Evidence discipline
For substantial analysis, distinguish:
- Captured source evidence: metadata, transcript/captions, timestamps and coverage.
- Creator claims: what the video/creator asserts.
- Independent evidence: sources used to verify material claims.
- Interpretation: analysis supported by retrieved content.
- Hypotheses: plausible explanations not established by available evidence.

Cite sources near claims. Never invent transcript content, quotes, timestamps, views or channel metrics. Popularity is not proof. A retrieval fallback does not erase a material primary-tool failure. If transcript coverage is partial, limit claims accordingly.

## Retrieval process log
2010 owns its event trace; retain material failures, fallback provenance and coverage. For other providers record actual tool, sanitized input/result, errors, bounded retries/fallback, confirmed vs hypothesized cause and verification when relevant. Never invent timestamps or disclose credentials.

## Output options
- Summary: thesis, key points, conclusion and source limitations.
- Community post: source-grounded brief via 2008 or explicit user format; retain media coverage.
- Transcript: transcript only when actually retrieved; otherwise disclose limitation.
- Fact-check: claim, verdict, evidence and caveat.
- Critique/review: reasoning, evidence, omissions, counterarguments and incentives.
- Architect analysis: apply Profile 3004's compact high-impact format only when route conditions are met; preserve the YouTube analysis and retrieval evidence underneath the presentation layer.
- Channel analysis: positioning, topics, format, audience and supported performance evidence.
- Content mechanics: observable hook, pacing, framing, narrative and engagement prompts; separate observations from performance hypotheses.
- Reusable notes: key concepts, actionable ideas and source references. For the CORE-selected video brief, hand off youtube-video-brief v1.0 to 2008.

## Acceptance criteria
The requested deliverable is met; analysis is grounded in retrieved material; source coverage and extraction gaps are disclosed; creator claims are not confused with verified facts; observations are separated from causal hypotheses; material claims are verified when requested; Architect mode is routed only when appropriate and its clickbait is evidence-grounded; cross-source handoffs do not bypass the primary Skill; and retrieval failures/fallbacks are reported honestly.
