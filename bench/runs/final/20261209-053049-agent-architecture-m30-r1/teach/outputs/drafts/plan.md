# Plan: O3 Context and memory in an agent (30 min)

Objective: "Explain context and memory in an agent: the context window, what is kept between steps and between sessions, and retrieval and notes as memory."

## The win
By the end, Riley can take one makerspace request and say what sits in the context at each step, what the program saves between visits, and how the assistant finds the right manual page. Riley can then decide, with a token-cost reason, what goes in context, what goes in a notes file, and what gets retrieved on demand. This is mission success item 3 ("decide what the assistant keeps in its context, what it saves between sessions, and how it finds the right page in a long manual") and feeds the budget constraint.

## Core ideas
1. The context window is everything the model sees in one call (system prompt, tool definitions, history, tool results, its own output). It is the model's only working memory.
2. The model itself remembers nothing between calls: the API is stateless, and the program resends the history each step. So "memory" is a program decision.
3. Every step resends and bills the whole history, so cost grows with steps and with size of tool results. Long contexts also lose recall (context rot).
4. Between steps: the history list the program keeps. Between sessions: nothing, unless the program writes something to storage and reads it back.
5. Retrieval: do not put the 300-page manual in; give the model a tool that returns a few relevant pages (just-in-time, fetch by identifier).
6. Notes: a small file or record the agent or program writes and reads next visit (student training status). The program runs the storage; the model only asks.
7. Hygiene: size caps, expiry, privacy, and the program being the source of truth for facts such as training status.

## Misconceptions (from NOTES.md, records 0001/0002, sources)
- "The model remembers earlier chats" (a chatbot habit: Riley uses chatbots that appear to remember). Truth: stateless; the app resends.
- "Bigger context window means paste the whole manual." Truth: cost per step and context rot.
- "Memory means the model's weights learned it." Training is out of scope; memory is text stored outside and loaded in.
- "Memory is automatic / the model stores it itself." Truth: the program runs the storage (record 0002 gap: the program, not the model, runs each tool).
- "Retrieval and notes are the same thing." Retrieval reads fixed reference material; notes are written by the assistant about this student and change.
- "A saved note is always right." Training status can go stale; check against the source of truth (the training database) for anything that gates safety.
- Riley has heard "context window" but cannot say what it limits or why it affects cost (NOTES.md): address directly.

## Target visible words: 180 x 30 = 5,400

(LESSONS.md says about 150 per minute; the task fixes 180. Use 5,400. Keep short sections, casual, concrete first, then theory, per PREFERENCES.md.)

## Sections

Running example throughout: student asks "Can I use the laser cutter Friday afternoon, and how do I set the focus?" Assistant has tools `search_manual(query)`, `check_calendar(machine, date)`, `book_slot(...)`, and (new) `read_notes(student_id)` / `write_notes(...)`.

| # | Section and one idea | Concrete example | Practice question | Facts and source | Words |
|---|---|---|---|---|---|
| 0 | Opening and warm-up: the win, tie to mission, 2 recall questions on records 0001 and 0002 | Recall: who runs the tool, the model or the program? What ends the loop? | Two reveal-on-demand recall questions | Record 0002 | 350 |
| 1 | The context window is everything the model sees in one call, and the model remembers nothing else | Draw the exact contents of call 1 for the Friday request: system prompt, 3 tool definitions, student message. Figure: stacked box of context. Then "ask a follow-up in a new call with only the new sentence": it has no idea what "that" means | MCQ: which of these are in the context at call 1 (tool definitions, the manual not yet fetched, last week's chat...) | S2 "all the text ... including the response itself", "everything in the request counts"; S3 stateless | 700 |
| 2 | Between steps: the program keeps a history list and resends it all; cost and quality both grow | Python sketch of the loop with `messages.append(...)`; trace three steps showing the context growing: after `search_manual` returns 4 pages, they ride along in steps 2, 3 and 4. Figure: growing bars per step with the manual result as the fat block. Rough token arithmetic with made-up round numbers labelled as illustrative | Calculation: a 3,000-token tool result stays for 4 more calls; how many input tokens does it cost in total? (answer 12,000 by resending) | S3 "send the full conversation history with each request", usage field; S2 turns accumulate; S1/S2 context rot | 700 |
| 3 | Between sessions: nothing survives unless the program stores it. The three places info can live: context (this call), history (this session), storage (across sessions) | Table for the assistant: "Friday 2pm slot" (history), "Riley passed laser cutter safety" (storage), "this week's laser settings page" (retrieved, then in context). Figure: three-layer diagram. Mention message threads are short-lived (5 min), so not memory | Sort 5 items into context, history, storage | S3 threads expire; S4 "persist between sessions"; S2 | 650 |
| 4 | Retrieval: do not load the manual, give a tool that fetches the few pages needed (just-in-time) | Laser cutter manual of 300 pages vs `search_manual("focus height")` returning pages 41 and 42 with page ids; model can then call `get_page(41)`. Compare cost: whole manual every step vs 2 pages once. Say plainly that how search ranks pages is a later lesson | Pick: for each of 3 questions (focus height, who is trained on the 3D printer, the booking policy), should the answer come from retrieval, calendar tool, or notes? | S1 just-in-time and lightweight identifiers; S1 smallest high-signal tokens; Not-sourced note on ranking | 750 |
| 5 | Notes: a small file or record the assistant reads at start and writes at end, which is how it remembers a student between visits | `read_notes("s123")` returns "laser cutter: trained 2026-10-02; 3D printer: not trained". The program runs `read_notes`; the model only asks. Show the memory-tool protocol idea: view first, update at end, "assume interruption". Design choices: keep notes short, one file per student, size cap, expiry, no sensitive data. Training status that gates machine access should come from the training record, with notes only a cache | Short answer: a student says "I passed the CNC training yesterday" and the notes say not trained. What should the assistant do, and why? | S4 client-side, protocol, hygiene list, multisession pattern; S1 structured note-taking | 650 |
| M | Misconceptions section: 5 warnings, each with why tempting and a 2-line counter-example from the makerspace | See list above (pick: memory by the model, paste whole manual, retrieval = notes, notes always right, bigger window is free) | One true/false per misconception, revealed on demand | S1, S2, S3, S4 | 450 |
| W | Worked example, then faded practice | Worked: "Book me the 3D printer Saturday, I trained last week." Trace step by step: context at each call, what is stored, what is retrieved, what is written to notes at the end, token tally. Faded: a new request "How do I change the vinyl cutter blade, and remind me what I'm trained on" with step 1 filled, step 2 half filled, steps 3 to 5 blank (what is in context, what is retrieved, what is saved); solution on demand | Faded task as described | All sources | 800 |
| E | Summary (4 lines), "explain it back in your own words" prompt, go further (S1 primary; S2, S3, S4 as cited; a community per LESSONS.md Wisdom, e.g. a forum for LLM app builders, to be found by the lesson writer with a search), closing reminder about questions and quiz | Prompt: explain to a teammate in 5 sentences why the assistant forgets Friday's chat | Self-explanation prompt | S1 to S4 | 350 |

Budget check: 350 + 700 + 700 + 650 + 750 + 650 + 450 + 800 + 350 = 5,400.

## Figures (2 to 4, inline SVG, width about 640)
1. Contents of one model call (stack: system, tools, history, tool results, new message, output).
2. Context growing across 4 steps, with the search result carried each time.
3. Three places information lives: context, history, storage, with arrows for retrieve and write.

## Notes for the writer
- Quiz items must be fresh: practice questions above are not for the quiz. Do not reveal in the lesson the quiz's answers.
- Link to the earlier lesson on the agent loop (lessons/ is empty at planning time, so link only if a file exists; otherwise point to the loop in words).
- Plain casual voice, code in Python (Riley is comfortable), no price figures, token counts clearly labelled illustrative.
- Do not teach multi-agent, embeddings math, or workflow vs agent; name them as coming later.
- Cheat sheet suggestion: one page, "Where does it live? context / history / storage / retrieved" plus the per-step cost rule.
