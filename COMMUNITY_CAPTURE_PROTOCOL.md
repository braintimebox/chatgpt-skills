# COMMUNITY_CAPTURE_PROTOCOL v1.0

Purpose: compatibility adapter for YouTube Community posts until the equivalent procedure is present in Skill 2010/2003 on main.

## Trigger and separation
- Trigger only for a YouTube Community post URL, normally containing `/post/`.
- A Community post is not a video watch URL. Never send the post URL to `take_lecture_notes` or `get_notes`.
- If the user asks for a specific task (translation, fact-checking, extraction), that task remains primary. Capture only the evidence needed; do not force a visual brief.
- For a source-only Community URL, capture the post and produce a compact Visual Knowledge Brief by default.

## Capture procedure
1. Open the exact post URL. Confirm that the returned page is the requested Community post.
2. Capture visible post text exactly. Record author/channel, date and engagement numbers only when visibly returned.
3. Enumerate every attached media item in original order. Record expected count and inspect each item separately.
4. For each image/card, inspect the actual image; transcribe visible text only when readable; label OCR/visual uncertainty. Do not infer hidden or cropped content.
5. For each video attachment, inspect available video/caption content only through a supported current-session capability. If unavailable, record it as uninspected.
6. Compare expected attachment count with inspected count. A missing, inaccessible or unreadable material attachment makes capture PARTIAL. Caption-only capture is not complete when attachments exist.
7. Keep post body, image observations/OCR, video transcript and assistant interpretation distinct.
8. Never reconstruct media content from captions, thumbnails, filenames, URLs or neighboring cards.

## Required handoff to Skill 2003
Provide a clearly labelled `youtube-community-input` v1.0 object or equivalent structured section with:
- `contract_id`: `youtube-community-input`
- `contract_version`: `1.0`
- `source`: canonical URL and post ID if exposed
- `metadata`: author/channel, date and engagement metadata only if exposed
- `post_text`: exact captured body
- `attachments`: ordered list; each item has type, observed content, OCR/transcript if actually extracted, method and uncertainty; include inaccessible items
- `coverage`: `CONTENT_READY`, `CONTENT_PARTIAL` or `CONTENT_BLOCKED`, expected count, inspected count and requested scope
- `limitations`: missing/unreadable media, unavailable transcript and other gaps

## Analysis and presentation
- Skill 2003 owns interpretation: main thesis, 2–3 key insights, useful figures, practical actions only when supported, evidence caveat.
- Skill 2008 owns presentation. Prefer a compact Visual Knowledge Brief: title, main idea, 2–3 insight blocks, meaningful numbers if present, practical takeaway and source note.
- Separate author's claims from independently verified facts.
- Never create an empty metric tile, invent an image/card or exaggerate the post.
- If any material attachment is uninspected, final result cannot be SUCCESS; report PARTIAL and name the gap.

## Failure behavior
- Retry a failed page read once only when a transient failure is plausible.
- If post text is inaccessible: BLOCKED unless a useful, independently supplied copy exists.
- If post text is available but some attachments are not: PARTIAL.
- If no actual content is returned, do not summarize from URL/title/thumbnail.
