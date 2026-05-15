---
name: update-claude-code-cheatsheet
description: Update and verify this project's claude-code-cheatsheet.md bilingual Claude Code quick reference. Use when the user asks to update, refresh, modernize, fact-check, sync with official docs, or add/remove content in claude-code-cheatsheet.md, especially for Claude Code installation, CLI commands, slash commands, skills, subagents, MCP, hooks, settings, permissions, models, or related official documentation changes.
---

# Update Claude Code Cheatsheet

Maintain `claude-code-cheatsheet.md` in the project root as a concise, source-verified, bilingual Claude Code quick reference.

## Workflow

1. Read the target file first and identify the sections affected by the request.
2. Verify changed claims against current official sources before editing.
   - Prefer the `claude-code-guide` agent for Claude Code, Claude Agent SDK, and Claude API details.
   - Ask the agent for focused verification and citations; do not delegate editing.
   - If fetching pages directly, use existing URLs from the file's official-source section or verified official URLs returned by tools. Do not invent documentation URLs.
3. Edit only the affected sections unless the user asks for a full refresh.
4. Preserve the document's bilingual style.
5. Update the official-docs update date line only after checking official sources.
6. Run the bundled validator after editing:

```bash
python .claude/skills/update-claude-code-cheatsheet/scripts/check_cheatsheet.py claude-code-cheatsheet.md
```

## Content rules

- Keep copy-pasteable commands, flags, file paths, model IDs, package names, JSON keys, and protocol names in English.
- For explanatory prose, keep the existing pattern: English sentence first, then the Simplified Chinese sentence on the next line.
- Keep section headings bilingual with `English / Chinese` where practical.
- Prefer official documentation over blogs, screenshots, old cheat sheets, or model memory.
- Remove outdated recommendations instead of adding compatibility notes unless the distinction is still useful to users.
- When a feature is uncertain or undocumented, omit it or mark it as needing verification rather than presenting it as current behavior.

## Quality checks

Before reporting completion, confirm:

- The updated sections match current official documentation.
- Code fences are balanced and examples are copy-pasteable.
- The official-source list still covers the changed topics.
- The validator passes, or any remaining warning is explained to the user.
