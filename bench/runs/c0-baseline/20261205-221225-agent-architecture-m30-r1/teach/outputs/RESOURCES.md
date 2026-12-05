# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic Engineering)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Context rot, just-in-time retrieval, compaction, note-taking, sub-agents. Use for: any context and memory design decision.
- [Docs: Context windows (Claude Platform)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  What counts toward the window, accumulation across turns, behaviour at the limit. Use for: token and cost reasoning.
- [Docs: Memory tool (Claude Platform)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  File-based, client-side memory across sessions, with security notes. Use for: designing saved notes.
- [Blog: "LLM Powered Autonomous Agents" by Lilian Weng](https://lilianweng.github.io/posts/2023-06-23-agent/)
  Short-term versus long-term memory framing and vector-store retrieval. Use for: vocabulary and background.

## Wisdom (Communities)

- Local: the team's project sponsor and design reviewers. Use for: testing the assistant's memory table against real makerspace needs.
