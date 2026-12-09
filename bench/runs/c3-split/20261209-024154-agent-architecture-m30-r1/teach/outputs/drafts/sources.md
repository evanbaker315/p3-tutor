# Sources for O3 (context and memory)

All three were opened in this session. Primary source for "Go further": source 1.

## 1. Effective context engineering for AI agents (Anthropic Engineering)
URL: https://anthropic.com/engineering/effective-context-engineering-for-ai-agents
Facts (closely paraphrased; the fetch tool summarised the page, so quotes are short):
- Context is "the set of tokens included when sampling from a large-language model". Context engineering is curating the best set of those tokens at each model call.
- Context is a finite resource. The model has an "attention budget", and each new token uses some of it. Recall of information in the context weakens as the window grows (context rot). Aim: the smallest set of high-signal tokens that gets the job done.
- Pre-loading (retrieve relevant data before the call) vs just-in-time: the agent keeps light identifiers (file paths, stored queries) and loads data at runtime with tools. Trade-off: "runtime exploration is slower than retrieving pre-computed data". A hybrid is recommended for many tasks.
- Compaction: summarise a nearly full context and start a new window with the summary. Clearing old tool results is a light-touch form of it.
- Structured note-taking: the agent "regularly writes notes persisted to memory outside of the context window" and reads them back later.
- Sub-agents work in clean context windows and return a condensed summary to the lead agent (for the later multi-agent objective; mention in one line only).

## 2. Context windows (Claude Platform Docs)
URL: https://platform.claude.com/docs/en/build-with-claude/context-windows
Facts:
- The context window is "all the text a language model can reference when generating a response, including the response itself". It is the model's "working memory", distinct from the training data.
- More context is not automatically better: "As token count grows, accuracy and recall degrade, a phenomenon known as context rot." Curating what is in context matters as much as how much space there is.
- Each turn's input is all previous history plus the new message; the output becomes part of the next turn's input. Previous turns are preserved completely (the history accumulates).
- Everything in the request counts: system prompt, every message including tool results, images and documents, and tool definitions. The generated output counts too. Each response reports usage in a `usage` field; a token counting API can estimate before sending.
- Window sizes go up to 1M tokens depending on model (200k on others). Prompt caching changes what you pay for tokens, not whether they occupy the window.
- Overflow: if input alone exceeds the window the API returns a "prompt is too long" 400 error.
- Options for long runs: server-side compaction; context editing (tool result clearing).
- Chat interfaces may manage the window first-in, first-out (footnote): the app, not the model, decides what stays.

## 3. Memory tool (Claude Platform Docs)
URL: https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool
Facts:
- The memory tool lets the model "store and retrieve information across conversations in a directory of memory files" that it can create, read, update and delete, "without keeping everything in the context window".
- It supports just-in-time retrieval: record what is learned in files, read back on demand, keeping active context focused.
- It is client-side: "Claude only requests memory operations. Your application runs each request against storage you control" (a per-user directory or database keys). Memory lives in the application. This is the same tool-use loop as any other tool (ties to lesson 0002 / record 0002).
- The injected protocol: view the memory directory first; record progress as you go; "ASSUME INTERRUPTION: Your context window might be reset at any moment".
- Safety: cap file sizes, expire stale memories, validate paths (path traversal), and note that sensitive data should be stripped by your handler.
- Pairs with compaction: "compaction keeps the active context small... memory preserves the information that must survive summarization."
- Multisession pattern: an initial session sets up a progress log; each later session opens by reading it and closes by updating it.

## Search-result-only claims (not opened; do NOT cite as fact in the lesson)
- Anthropic's "context management" announcement reports memory tool + context editing improved an agent eval by 39% (context editing alone 29%). Seen only in search excerpts; skip or hedge.

## Gaps to handle in the lesson
- Token size rule of thumb (about 3/4 of an English word) and prices are not in the sources I opened; either leave it out, tell the learner to check the pricing page, or have the worked example use symbolic "N tokens". Do not invent prices. Use round made-up numbers clearly labelled "illustrative".
- Do not name specific models or companies as a comparison (out of scope in MISSION.md).
