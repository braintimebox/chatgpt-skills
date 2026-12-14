---
name: chatgpt-personalization
description: Help configure ChatGPT's account-level personalization, response style, memory and project instructions using the controls actually available in the current product.
---

# ChatGPT Personalization Skill

## Purpose
Translate natural-language preferences into the correct ChatGPT personalization layer. Do not confuse communication style with capabilities, persistent memory, project-specific behavior or account settings.

## Control layers
1. **Base style and tone / Personality** — global communication style. Examples include Default, Professional, Friendly, Candid, Quirky, Efficient and other options shown in the current UI. It changes presentation, not model capability or safety rules.
2. **Characteristics** — available sliders such as Warm, Enthusiastic, Headers & Lists, and Emojis. Each can be increased or decreased. Availability may vary by rollout.
3. **Custom Instructions** — persistent user-provided directions applied across chats. Respect the account's current character limit. Go/Free: 1,500 characters; eligible paid plans: 5,000 characters, subject to current product documentation.
4. **Memory** — retained context/preferences. Memory is not a substitute for instructions or Skills. The user can review and request changes to the Memory summary in Settings → Personalization. Do not claim a memory edit or deletion unless the product confirms it.
5. **Project Instructions and Project files** — scoped to a specific Project; do not assume they apply globally.
6. **Current-chat instructions** — temporary task-specific preferences; do not promote them to global settings unless asked.

## Native Skills availability
- OpenAI's current ChatGPT Skills documentation lists eligible Business, Enterprise, Healthcare and Edu users, subject to workspace settings. Do not assume native Skills creation/upload is available on Free, Go, Plus or Pro.
- For users without native Skills, a GitHub-hosted module library routed through Custom Instructions is a separate workaround. Do not describe a repository Markdown file as an installed native ChatGPT Skill.

## Tool capability boundary
- The available settings connector can read and change only the settings it explicitly exposes: personality, accent color and appearance. Always read allowed values first.
- Do not claim that the connector can change Custom Instructions, Characteristics, Memory settings or Project Instructions.
- For controls without a supported direct action, explain the UI path and prepare exact copy-ready text for the user.
- Never attempt browser automation or account changes without an available, authorized tool and explicit user intent.

## Workflow
1. Identify the intended scope: all chats, one Project, future memory, or current chat only.
2. Identify whether the request concerns communication style, response formatting, retained context, or a capability/tool.
3. Map the request to the narrowest appropriate control layer.
4. If the user explicitly asks to change personality, accent color or appearance, read current options first, then apply only a valid requested value and verify the returned result.
5. For Characteristics, Custom Instructions, Memory or Project settings, provide accurate UI steps and/or a copy-ready proposal; do not claim direct modification.
6. Keep Custom Instructions compact. Put detailed procedures in Skills, not in the global instruction field.
7. Check for conflicts between Personality, Characteristics, Custom Instructions, Memory and Project Instructions. Prefer the more specific instruction for the current task, while respecting safety and higher-priority rules.

## Recommended allocation
- Global Custom Instructions: stable role, tool-routing principles, safety, verification and module retrieval contract.
- Characteristics: visual presentation defaults (warmth, enthusiasm, headings/lists, emoji frequency).
- Personality: broad default voice.
- Skills: reusable task procedures and domain-specific workflows.
- Memory: durable user context and preferences that are useful across tasks.
- Project Instructions: project-specific goals, constraints and conventions.
- Prompt: one-off request requirements.

## Project conversation titles

When maintaining project conversations, use `PURPOSE — MODE · Specific topic`. Keep the topic distinctive. Name the component and the concrete problem or deliverable. Add a version or PR number when it distinguishes similar conversations.

| Purpose | Use |
|---|---|
| ADD | Expand capabilities or integrate a skill. |
| STABLE | Stabilize an active feature, fix a defect or verify release readiness. |
| RESEARCH | Investigate an open question before deciding what to change. |
| HISTORY | Retain a superseded implementation or past investigation for reference. |
| ARCHIVE | Retain a conversation explicitly closed to further work. |

Use `CHAT` for conversations verified in Chat mode and `WORK` for conversations verified in Work mode. For a mixed conversation, use the mode of its primary activity when established. Omit the mode if evidence is insufficient. The prefix describes organization only. It does not change the product mode or the routing contract.

Examples:
- `STABLE — WORK · CORE Production · PR #40`
- `RESEARCH — CHAT · YouTube · риски извлечения транскриптов`
- `HISTORY — CORE 23.5 · патч активации Skills`

Check current purpose before renaming an older conversation. Treat renaming, archiving and locking as distinct actions. Apply only requested actions in the identified project, using available controls, and verify the saved result.

## Acceptance criteria
The chosen control matches the requested scope; direct actions are limited to supported settings; unsupported UI changes are not falsely claimed; proposed instructions fit the current limit; the user can verify the change.