# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic Engineering)](https://anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Primary source on context as a finite budget, context rot, just-in-time retrieval, compaction and note-taking. Use for: what to keep in context, how an agent finds things in long documents.
- [Docs: Context windows (Claude Platform Docs)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  What counts toward the window, how history accumulates each turn, overflow errors, clearing and compaction. Use for: token and cost questions.
- [Docs: Memory tool (Claude Platform Docs)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  How a client-side memory tool works across sessions, plus safety notes. Use for: designing per-student saved notes.

## Wisdom (Communities)

## Gaps

- No verified community link yet for LLM app builders.
- No source opened that gives a token-size rule of thumb or pricing; use the token counting API and the provider's pricing page.
