# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic Engineering)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Primary source on context rot, just-in-time retrieval, compaction and note-taking. Use for: what to keep in context and what to fetch or save.
- [Docs: Context windows (Claude Platform)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  What counts toward the window and how turns accumulate. Use for: token and cost reasoning per step.
- [Docs: Using the Messages API (Claude Platform)](https://platform.claude.com/docs/en/build-with-claude/working-with-messages)
  Stateless API, history resent each call, usage field. Use for: why the program, not the model, keeps history.
- [Docs: Memory tool (Claude Platform)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  Client-side memory files across sessions, with hygiene rules. Use for: designing saved notes such as student training status.

## Wisdom (Communities)

## Gaps

- How retrieval ranks manual pages (search, embeddings): not yet sourced.
- Community for LLM app builders: none vetted yet.
