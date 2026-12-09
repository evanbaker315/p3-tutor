# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic Engineering)](https://anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Context rot, attention budget, just-in-time retrieval, compaction, note-taking. Use for: deciding what stays in context.
- [Docs: Context windows (Claude Platform)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  What counts toward the window, overflow behavior. Use for: window sizes and limits (check current numbers).
- [Docs: Memory tool (Claude Platform)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  Client-side memory files that persist across sessions. Use for: designing what the assistant saves between visits.
- [Article: "Contextual Retrieval" (Anthropic Engineering)](https://www.anthropic.com/engineering/contextual-retrieval)
  Chunking, embeddings plus BM25, when retrieval is needed. Use for: finding the right page in long manuals.

## Wisdom (Communities)

None yet.

## Gaps

- A vetted, moderated community for agent builders.
