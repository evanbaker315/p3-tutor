# Sources for O3 (context and memory)

All three pages were opened in this session. URLs exactly as fetched.

## 1. Effective context engineering for AI agents (Anthropic Engineering) - PRIMARY
URL: https://anthropic.com/engineering/effective-context-engineering-for-ai-agents
(The Context windows doc links to it as https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
Facts:
- "Context refers to the set of tokens included when sampling from a large-language model (LLM)."
- Context rot: as the number of tokens in the window grows, the model's ability to accurately recall information from it decreases. More is not better.
- Attention budget: each new token uses up part of a finite budget, so context must be curated. Aim: the smallest set of high-signal tokens that makes the desired outcome likely.
- Just-in-time retrieval: the agent keeps lightweight identifiers (file paths, stored queries, links) and loads the data with tools only when needed.
- Structured note-taking: the agent writes notes to persistent memory outside the context window and reads them back later.
- Compaction: near the limit, summarize the contents and start a new window from the summary; choosing what to keep is the hard part. Sub-agents return condensed summaries (often 1,000-2,000 tokens) from clean windows (only a pointer; multi-agent is a later objective).

## 2. Context windows (Claude Platform Docs)
URL: https://platform.claude.com/docs/en/build-with-claude/context-windows
Facts:
- The context window is all the text the model can reference when generating a response, including the response itself; it is a "working memory", distinct from training data.
- Each turn's input is all previous history plus the new message; each output becomes part of the next input. Previous turns are preserved completely (progressive accumulation).
- Everything counts toward the window: system prompt, every message including tool results, images and documents, tool definitions, and the model's output.
- Context rot: as token count grows, accuracy and recall degrade, so curating context matters as much as capacity.
- Window sizes: 1M tokens on many current models, 200k on others. Prompt caching changes what you pay for cached prefix tokens, not whether they count toward the window.
- Overflow: input over the limit returns a 400 "prompt is too long" error. Mitigations: compaction, tool result clearing (context editing), token counting API to estimate before sending.
- For multi-session agents, design state artifacts so context recovery is fast at the start of a new session.
- Caution: window sizes and model names change often; the lesson should say "check the docs" and use round illustrative numbers.

## 3. Memory tool (Claude Platform Docs)
URL: https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool
Facts:
- The memory tool lets Claude store and retrieve information across conversations in a directory of memory files that persist between sessions, "without keeping everything in the context window".
- It is client-side: Claude only requests operations (view, create, str_replace, insert, delete, rename); your application runs them against storage you control and returns a tool_result. Memory lives entirely in your application.
- Claude checks the memory directory before starting; the injected prompt says "ASSUME INTERRUPTION: Your context window might be reset at any moment, so you risk losing any progress that is not recorded in your memory directory."
- Security: restrict paths to /memories (path traversal), cap file sizes, expire old memory, Claude usually refuses to write sensitive data but add your own validation.
- Multisession pattern: an initializer session sets up a progress log and checklist; each later session starts by reading them and ends by updating the progress log.
- Memory pairs with compaction: compaction keeps active context small; memory preserves what must survive summarization.

## 4. Contextual Retrieval (Anthropic Engineering)
URL: https://www.anthropic.com/engineering/contextual-retrieval
Facts:
- Knowledge bases "smaller than 200,000 tokens (about 500 pages of material)" can go into the prompt whole, no retrieval layer needed; larger ones need retrieval (RAG).
- Documents are split into chunks, usually a few hundred tokens; chunk size, boundaries and overlap affect quality.
- Embeddings capture meaning but can miss exact matches; BM25 is lexical (exact word/phrase) matching; combine both.
- Passing the top-20 chunks beat top-10 or top-5, but too much information can distract the model.
- Prepending a short chunk-specific context (50-100 tokens) before indexing cut top-20 retrieval failures by 35% (embeddings alone) and 49% (with BM25), 5.7% to 2.9%.
- Prompt caching can cut cost up to 90% and latency more than 2x for repeated prompts.

## Not used (search only, not opened)
- Anthropic "context management" news post (context editing + memory, 39% improvement claim): https://www.anthropic.com/news/context-management  Seen in search results, not opened; cite only as "seen in results" or skip.
