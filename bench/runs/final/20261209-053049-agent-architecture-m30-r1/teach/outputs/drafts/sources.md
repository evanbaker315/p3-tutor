# Sources for O3 (context and memory in an agent)

All four pages were opened in this session (2026-12-08). Primary source for "Go further": source 1.

## 1. Effective context engineering for AI agents (Anthropic Engineering)
URL: https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
Facts:
- "Context refers to the set of tokens included when sampling from a large-language model (LLM)": the full information state the model sees at inference time.
- Context rot: as the context grows, "the model's ability to accurately recall information from that context decreases". It appears in all models, to varying degrees.
- Finite "attention budget": every added token uses some of it, so the aim is the smallest set of high-signal tokens that gets the job done.
- Just-in-time retrieval: the agent keeps lightweight identifiers (file paths, stored queries, web links) and loads the data with tools at runtime, instead of stuffing everything in up front.
- Compaction: when a conversation nears the limit, summarize it and start a new window with the summary; clearing redundant tool outputs is the first, cheapest step.
- Structured note-taking: the agent writes notes outside the context window and reads them back later, giving persistent memory across long tasks.
- Sub-agents work in clean windows and return a condensed summary (about 1,000 to 2,000 tokens). Mention only; multi-agent is a later objective.

## 2. Context windows (Claude Platform docs)
URL: https://platform.claude.com/docs/en/build-with-claude/context-windows
Facts:
- The context window is "all the text a language model can reference when generating a response, including the response itself"; it is a "working memory", different from the training data.
- "More context isn't automatically better. As token count grows, accuracy and recall degrade ... context rot."
- Everything in the request counts: system prompt, every message including tool results, images and documents, tool definitions, and the output the model generates.
- Each turn's input is all previous history plus the new message; the output becomes part of the next turn's input (turns accumulate).
- If the input alone exceeds the window the API returns a 400 error ("prompt is too long"); a token counting API exists to estimate before sending.
- Compaction (server-side summarizing) is the primary strategy for long agent runs; context editing can clear old tool results.

## 3. Using the Messages API (Claude Platform docs)
URL: https://platform.claude.com/docs/en/build-with-claude/working-with-messages
Facts:
- "By default, the Messages API is stateless, so you send the full conversation history with each request."
- To continue, you append the model's response as an assistant message and then the next user message.
- The response's `usage` field reports `input_tokens` and `output_tokens` for the request (example: 30 input, 309 output on a short chat), so resending history is what you pay for each step.
- Message threads exist in beta but are short-lived (expire 5 minutes after last response, deleted within 1 hour), and the app must still keep the whole conversation. So nothing here is long-term memory.

## 4. Memory tool (Claude Platform docs)
URL: https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool
Facts:
- The memory tool lets the model "store and retrieve information across conversations in a directory of memory files" that "persist between sessions"; it supports just-in-time retrieval: record what it learns, read back on demand.
- It is client-side: the model only requests operations (view, create, str_replace, insert, delete, rename); your application runs them against storage you control and returns the result as a `tool_result`. Memory lives entirely in your application.
- The API adds a system-prompt protocol: view the memory directory first; record progress as you go; "ASSUME INTERRUPTION: Your context window might be reset at any moment".
- Security and hygiene are the app's job: restrict paths to `/memories` (path traversal), cap file sizes, expire old files, and strip sensitive data before writing (the model usually, but not always, refuses to write it).
- Multisession pattern: an initializer session sets up a progress log; each later session opens by reading it and ends by updating it.
- Compaction and memory pair: compaction keeps the active context small; memory preserves what must survive summarization.

## Not sourced (say so in the lesson, do not assert)
- How embedding or vector search ranks passages. The lesson teaches retrieval as "a tool that returns a few relevant pages", with the fetch-by-identifier idea from source 1. Ranking methods are for a later lesson.
- Dollar prices. Teach cost as "tokens in per step" and point to the usage field; do not quote prices.
