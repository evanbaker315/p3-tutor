# Sources for O3 (context and memory)

## 1. Anthropic Engineering, "Effective context engineering for AI agents"
URL: https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents (opened this session; PRIMARY source)
- "Context refers to the set of tokens included when sampling from a large-language model (LLM)." It is more than the prompt wording: the whole information state the model sees.
- Recall degrades as context grows ("context rot"); the model has an "attention budget" that each new token draws down, so more is not better and the context must be curated.
- Compaction: take a conversation nearing the window limit, summarize it, and restart with the summary. Clearing old tool results is one of the lightest forms.
- Structured note-taking (agentic memory): "the agent regularly writes notes persisted to memory outside of the context window", pulled back in later. Cheap persistent memory.
- Just-in-time retrieval: the agent keeps lightweight identifiers (file paths, stored queries) and loads data with tools at runtime instead of loading everything up front; trade-off is speed.
- Sub-agents with clean windows return only a condensed summary (for a later lesson, not this one).

## 2. Claude Platform Docs, "Context windows"
URL: https://platform.claude.com/docs/en/build-with-claude/context-windows (opened this session)
- The context window is "all the text a language model can reference when generating a response, including the response itself", distinct from training data; it is the model's "working memory".
- "More context isn't automatically better. As token count grows, accuracy and recall degrade ... context rot."
- Each turn's input is all previous history plus the new message; each output becomes part of the next input ("previous turns are preserved completely").
- Everything counts toward the window: system prompt, every message including tool results and documents, and tool definitions; the model's output counts too.
- Compaction and tool-result clearing are the listed ways to manage a growing window. If input alone exceeds the window the API returns a "prompt is too long" error.
- Tip: for agents spanning multiple sessions, design state artifacts so context recovery is fast when a new session starts (points to the memory tool and notes pattern).
- Caution: window sizes and model names change often; the lesson should say "up to hundreds of thousands or a million tokens, depending on the model" and not name a model.

## 3. Search-result summaries only (NOT opened; cite only if the writer opens them)
- Elastic Search Labs, "Agentic memory management with Elasticsearch": https://www.elastic.co/search-labs/blog/agentic-memory-management-elasticsearch
- Du, "Memory for Autonomous LLM Agents" (arXiv 2603.07670): https://arxiv.org/pdf/2603.07670 (PDF text could not be read here.)
- Claims seen only in snippets: short-term memory is what sits in the window and long-term memory lives outside and is fetched; RAG is a read-only lookup for one step, while an agent memory also manages writing and upkeep; saved notes go stale unless updated or deleted. Treat as unverified until opened.
- Not found: official docs on retrieval for manuals specifically. The writer may search "retrieval augmented generation" docs for a short cited definition of retrieval/chunks.
