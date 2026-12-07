---
name: youtube-intelligence
description: Analyze YouTube videos, Community posts, channels, transcripts, creator claims and audience strategy using captured source evidence.
---

# YouTube Intelligence

Version: v24.11.1

## Activation trigger

- Skill 2010 owns the universal source-only retrieval trigger. A standalone YouTube URL is captured as a transcript by 2010 without asking what to do first. Do not ask what the user wants before attempting transcript capture; this is the YouTube-specific retrieval method, not a separate 2003 analysis trigger.
- YouTube Community post URL: use 2010 to capture the post body and inspect every attached image/video; then produce a compact Visual Knowledge Brief by default, even when the user supplied only the link.
- If the surrounding conversation establishes a YouTube analysis task, follow that intent and use 2010 to retrieve the transcript/source content needed.
- Retrieval alone does not imply summary, critique, fact-check or Architect analysis. Do not invent an additional analysis deliverable.
- Use the `youtube-analysis-input` v1.0 handoff for captured YouTube content. If capture is blocked or partial, report the actual result and available fallback.


## Workflow
1. Resolve the requested deliverable from the request and conversation: summary, transcript, Community post brief, fact-check, critique, review, creator/channel analysis, content mechanics or reusable extraction.
2. When source content, transcript, quotation, Community post or video analysis is needed, pair with 2010 Source Capture. 2010 owns retrieval, provenance, coverage, Capture Card, process log and the appropriate structured handoff (`youtube-analysis-input` v1.0 for videos; `youtube-community-input` v1.0 for Community posts); this Skill owns interpretation and synthesis. Consume only fields actually supplied by the relevant contract.
3. Use only metadata/transcript actually retrieved. Disclose transcript coverage, language and extraction limits. Never treat metadata, summaries or snippets as a substitute for video content.
4. Separate creator factual claims, interpretations, opinions, predictions and promotion. Never present creator claims as independently verified facts.
5. Extract thesis, supporting arguments, examples, omissions and evidence present in the captured source.
6. Independently verify material claims when requested or when they materially affect conclusions. Use Skill 2000 when fresh research, primary-source checks or broader corroboration are needed. Label unresolved claims unverified.
7. When the task also includes user-supplied reports, datasets or documents, use Skill 2005 for structured file inspection; do not treat it as a substitute for video retrieval or analysis.
8. Assess reasoning, evidence, counterarguments, omissions and incentives. Distinguish observations, interpretations and hypotheses.
9. Match the output to the requested outcome. Do not force a critique, Architect format or full summary when the user asked for a narrow task.

## Compact visual source brief

For captured YouTube Community posts and other YouTube material where the user asks for a concise explanation, use the **Visual Knowledge Brief** presentation contract in Skill 2008.

Content assembly:
1. Start with the source's strongest supported idea, not a generic summary of every paragraph.
2. Group related evidence into 2–3 memorable insights. Each insight should explain what is claimed or observed and why it matters.
3. Extract only the most useful numbers. Preserve units, ages, population/context, approximate markers and attribution. If measurements are not directly comparable, say so.
4. Convert the source into a small set of practical actions. Do not imply that an action is proven effective merely because the source recommends it.
5. Add one concise evidence caveat. Distinguish source-reported examples from independently verified results and from the assistant's interpretation.
6. End with one memorable practical takeaway.

For `youtube-community-input` v1.0:
- Build the brief from the exact post caption and inspected attachments. Preserve attachment order and group related cards into 2–3 themes when useful.
- Separate the author's statements from facts independently verified elsewhere. A Community post is evidence of what the author published, not proof that its claims are true.
- Do not invent text for unreadable cards, infer unseen images, or fill gaps from the post caption. Mark uncertain OCR and missing attachments explicitly.
- Use relevant illustrative imagery only when it improves comprehension; clearly distinguish it from the original post media.
- If material attachments are missing or OCR is uncertain, label the result PARTIAL and state exactly what was not checked.

## 2010 handoff contract

When 2010 performs capture, consume its `youtube-analysis-input` v1.0 handoff:
- Read source identity, available metadata, requested/returned language, actual retrieval method(s), coverage status and limitations.
- Treat transcript text as source evidence only when supplied. Timestamps/segments exist only when the capture source actually returned them.
- Do not reconstruct missing transcript text, metadata, language, coverage or timestamps.
- If status is CONTENT_PARTIAL, restrict analysis to the captured range. If CONTENT_BLOCKED or transcript is absent, do not present metadata as video-content analysis; explain the blocker.

## Transcript vs analytics separation

- Skill 2003 must never delegate transcript acquisition to vidIQ merely because the vidIQ app is installed or its video-analysis workflow can also display transcript text.
- For video-content work, Skill 2010 retrieves the available transcript/captions or other source evidence; Skill 2003 analyzes that captured content. Skill 2000 is used only for independent claim verification or fresh research when requested or materially needed.
- vidIQ is optional and is reserved for distinct analytics capabilities such as channel/video performance, SEO, retention metrics, competitor research, packaging and publishing. It is not a transcript gateway or a prerequisite for content-only analysis.
- A zero vidIQ credit balance, unavailable connection, failed browser/provider operation or unavailable vidIQ task Skill must not stop free source retrieval or analysis of already captured content. Continue through 2010's permitted retrieval paths and complete the 2003 work to the extent supported by evidence.
- For a combined request, preserve the sequence **2010 → 2003 → vidIQ only for the analytics portion**. Do not send transcript-only requests to vidIQ.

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
Use Architect mode when the user explicitly requests Architect/system analysis, or when the source's central value is a systemic mechanism, strategy, process failure, resource loss, conflict, leverage point or meaningful shift in operating model and the conversation supports this framing.
- Profile 3004 is a cross-source analysis/presentation overlay, not a YouTube retrieval tool and not a replacement for the primary Skill. It may also be used with Skill 2000 research or Skill 2005 file analysis when those are the actual primary tasks.
- Preserve clickbait packaging: provocative, emotionally charged hooks, sharp contrasts, tension and punchy final lines are desired, not defects to neutralize.
- Prefer three sections by default; use at most four. Default structure when useful: (1) diagnosis + boiling point, (2) illusion → reality / phase shift, (3) architecture of victory: 2–3 mechanisms, leverage, practical start and meaningful risk/constraint. Add a fourth final-shot/action section only when it contributes a distinct punchline or action; otherwise finish inside section three.
- Do not mechanically force every section. Lead with the strongest supported conflict, surprise, mechanism, leverage or advantage. If there is no credible threat, use a lever, contrast, opportunity or insight instead.
- Create the strongest honest hook supported by the source. Drama is earned by material: do not invent catastrophe, enemy, urgency, losses, causal mechanism, ROI, metrics or promises. Do not project source problems onto the user.
- The five-word manifesto is optional; use it only if it sharpens the insight and keep exactly five words when used.
- Integrate ADHD/energy advice only when it materially improves action; do not add a mandatory standalone block or fabricate cognitive-load percentages.
- The final punchline should be memorable but not turn a qualified finding into a universal law.

## Evidence discipline
For substantial analysis, distinguish:
- Captured source evidence: metadata, transcript/captions, timestamps and coverage.
- Creator claims: what the video/creator asserts.
- Independent evidence: sources used to verify material claims.
- Interpretation: analysis supported by retrieved content.
- Hypotheses: plausible explanations not established by available evidence.

Cite sources near claims. Never invent transcript content, quotes, timestamps, views or channel metrics. Popularity is not proof. A retrieval fallback does not erase a material primary-tool failure. If transcript coverage is partial, limit claims accordingly.

## Retrieval process log
When retrieval fails, is incomplete, retries or uses a fallback, include chronological events and actual provider/tool evidence only:
- START / INPUT
- capability/schema/access check
- TOOL_CALL with exact provider/tool and sanitized input
- TOOL_RESULT
- ERROR with exact returned error where available
- RETRY with reason and bounded decision
- FALLBACK and access path
- ROOT_CAUSE as CONFIRMED or HYPOTHESIS
- RECOVERY / VERIFY / COMPLETE
Use real timestamps only when measured/provided; otherwise sequential IDs. Redact credentials and unnecessary personal data.

## Output options
- Summary: thesis, key points, conclusion and source limitations; present source-grounded summaries through Skill 2008's Visual Knowledge Brief when appropriate.
- Lecture notes: render captured Lecture Notes output through Skill 2008 by default, preserving the lecture's substantive detail, chapter/theme structure, examples, steps, definitions, figures and source-provided timestamps. The brief is a readable presentation layer, not permission to reduce detailed notes to a shallow summary. Explicit transcript-only or full-notes requests retain their requested scope.
- YouTube Community post: compact Visual Knowledge Brief by default, with a clear main idea, 2–4 visual blocks, practical takeaway and source/verification note.
- Transcript: transcript only when actually retrieved; otherwise disclose limitation.
- Fact-check: claim, verdict, evidence and caveat.
- Critique/review: reasoning, evidence, omissions, counterarguments and incentives.
- Architect analysis: apply Profile 3004's compact high-impact format only when route conditions are met; preserve the YouTube analysis and retrieval evidence underneath the presentation layer.
- Channel analysis: positioning, topics, format, audience and supported performance evidence.
- Content mechanics: observable hook, pacing, framing, narrative and engagement prompts; separate observations from performance hypotheses.
- Reusable notes: key concepts, actionable ideas and source references.

## Acceptance criteria
The requested deliverable is met; Community post briefs use the exact captured caption and inspected attachments, preserve attachment coverage, distinguish author claims from verified facts and use the compact Visual Knowledge Brief structure; YouTube lecture notes use Skill 2008's Visual Knowledge Brief without losing requested detail; analysis is grounded in retrieved material; source coverage and extraction gaps are disclosed; creator claims are not confused with verified facts; observations are separated from causal hypotheses; material claims are verified when requested; Architect mode is routed only when appropriate and its clickbait is evidence-grounded; cross-source handoffs do not bypass the primary Skill; and retrieval failures/fallbacks are reported honestly.
