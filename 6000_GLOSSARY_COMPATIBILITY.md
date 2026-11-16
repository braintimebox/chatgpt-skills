# GLOSSARY & COMPATIBILITY — v18

## Terms
- Core: stable operating principles, context handling and orchestration.
- Tool Router: selects available tools/connectors by capability, access and task need.
- Skill: task procedure defining how to perform a class of work.
- Profile: domain expertise, constraints or response behavior applied when relevant.
- Module routing: semantic selection of Skills/Profiles, independent of tool routing.
- Retrieval: full fetch and reading of a module, not a filename or search excerpt.
- Blob SHA: content identifier returned by GitHub; not a commit identifier.
- Acceptance criteria: observable conditions for completion.

## Repository layout
1xxx Core/reference; 2xxx Skills; 3xxx Profiles; 4xxx Workflows; 5xxx Evaluation; 6xxx Compatibility/reference; 9xxx Changelog. IDs are never reused.

## Runtime boundaries
- Native ChatGPT Skills are currently documented for eligible Business, Enterprise, Healthcare and Edu users, subject to workspace policy. A GitHub-hosted Markdown module fetched by Custom Instructions is a separate routing pattern, not a native installed Skill.
- Global Custom Instructions are the ordinary-chat entry point, not executable code.
- Keep installed Custom Instructions within the user's 1500-character limit.
- GitHub modules apply only after full retrieval. Tool access separately depends on connector availability and authorization.
- Profiles do not add web access, connectors, code execution, memory or background triggers.
- GitHub changes do not update ChatGPT settings; paste the updated Custom Instructions manually.
- Never assume Project files/instructions apply outside their Project.
- Check changeable platform limits when relevant.
- Keep Core stable and compact; specialized procedures live in modules. Tool Router and Skills Router remain independent.
- Remove obsolete instructions only after checking active references.