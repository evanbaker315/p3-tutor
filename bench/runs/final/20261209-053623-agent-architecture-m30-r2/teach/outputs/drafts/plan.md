# Plan: O3 Context and memory (30 min)

## The one thing Riley can do by the end
Given a makerspace assistant request, Riley can say, for each piece of information, whether it lives in the context window, in a saved notes file, or in a retrieval index over the manuals, and defend that choice with cost and accuracy reasons.
Mission tie: success criterion 3 ("decide what the assistant keeps in its context, what it saves between sessions, and how it finds the right page in a long manual") and the small budget constraint (cost per request).

## Target
Requested 30 min x 180 = 5400 visible words (allowed range 2700-6750). Budgets below sum to 5400. Style per PREFERENCES.md: simple English, concrete example first then theory, casual, blunt feedback, no textbook voice, don't over-explain obvious things, more detail on hard parts (the re-send-everything cost idea, retrieval).

## Core ideas
1. The model has no memory of its own; each call sees only the text sent in that call (the context window = working memory, includes system prompt, tool definitions, history, tool results, and the output).
2. Tokens are the unit of limit and of cost. Roughly: a token is a word piece; illustrative rule of thumb ~3/4 of a word (say it is approximate). Pay for input and output tokens.
3. In an agent loop, each step re-sends the whole history so far, so a tool result stays in every later call: cost grows with steps x size of what was loaded. Big tool results are the budget killer.
4. Longer context is not free accuracy: context rot, attention budget. Smaller, high-signal context wins.
5. Between loop steps: whatever the program appends to the messages list persists (the program holds it, not the model). Between sessions: nothing persists unless the program saves it.
6. Retrieval: when manuals exceed what fits or what is worth paying for, split into chunks, search (embeddings for meaning, BM25 for exact words like "M6 collet" or "Epilog"), send top few chunks only. Just-in-time: keep lightweight pointers, load on demand.
7. Notes/memory: the model writes to files via a tool, program stores them, next session reads them. Client-side: your app owns storage, privacy and expiry.
8. Design rule: save facts that are small, stable, and needed again (training status); retrieve facts that are large and look-up-able (manual pages); keep in context only what this step needs; look up volatile facts (calendar) live with a tool, never from notes.

## Misconceptions (Riley-specific, from NOTES.md and record 0002)
- "The model remembers the earlier conversation / me." (Riley has used chatbots that seem to; they only re-send history.) Fix: show the messages list rebuilt on each call.
- "A bigger context window means just paste in all manuals." Wrong on cost (billed every step) and context rot; also ~500 pages is the sort of size where it still fits, but you would pay it on every step.
- "Memory means the model learned it / fine-tuning." Out of scope per MISSION; memory is a file the program reads and writes.
- "Notes are always right." Stale notes (training status expired, equipment moved) vs calendar must be live. Riley already noticed confident outdated facts.
- "Retrieval = keyword search" or "= embeddings only": hybrid; exact part names need lexical match.
- Carry-over from record 0002 not yet checked: program runs tools; each step is a separate model call. Reuse here as the reason context is re-sent.

## Sections

| # | Section (one idea) | Concrete example | Practice question | Facts / source | Words |
|---|---|---|---|---|---|
| 0 | Opening and warm-up: win sentence, mission tie, two recall questions from record 0002 (what does the program do vs the model on a tool call; what makes the loop stop) | Trace of "Is the laser cutter free on Friday?" from last lesson | Reveal-on-demand answers | Record 0002 | 350 |
| 1 | Context window and tokens: the model sees only what is sent this call; tokens are the unit | Show the exact messages list for a student asking "How do I change the bit on the router?": system prompt, 3 tool definitions (get_manual_page, check_calendar, book_slot), user message. Small Python dict/list. Define token, context window | MC: which of these are inside the window for step 1? (system prompt, tool definitions, the student's earlier visit last week, the model's own reply). Equal-length options | Context windows doc facts 1,3; context engineering doc fact 1 | 650 |
| 2 | Cost: the loop re-sends everything each step | Run the "laser cutter free Friday then book it" request through 4 steps. Table of input tokens per call with illustrative numbers (system+tools 1,500; calendar result 2,000; manual page 3,000), cumulative input total vs naive guess. Say numbers illustrative and prices are on the pricing page; input and output priced separately; prompt caching lowers price of repeated prefix but not the window. Include token-count estimate formula | Numeric: given table, how many input tokens billed on step 4? Then: what single change cuts the most (return only the free slots, not the whole week's calendar) | Context windows doc facts 2,3,5; contextual retrieval fact on caching | 700 |
| 3 | What persists: across steps vs across sessions | Student Priya returns Tuesday: step list in session 1 vs a fresh session 2 that knows nothing. Small diagram (SVG): messages list grows within a session, ends at session close; a store outside survives. Who holds it: the program. Also context rot and compaction in 2-3 sentences (what to do when the list gets too long) | Sort 5 items into step / session / lost: tool result from step 2, the booking itself in the calendar database, student's name stated in session 1, the model's reasoning, the student's training status in the training database. Hint: the database is a system of record, not memory | Context windows doc facts 2,4,6; context engineering compaction, rot | 600 |
| 4 | Retrieval over long manuals | Laser cutter manual, 120 pages. Why not paste all: step-cost from section 2, rot. Pipeline in 5 steps: chunk, index, search, top chunks, answer. Query "what speed for 3mm acrylic" (meaning match) vs "error E-14" (exact match, BM25). Hybrid. Chunk heading tagging (contextual retrieval idea: prefix "Laser cutter manual, Materials chapter"). Top ~5-20 chunks. When it still fits (~200k tokens), skip retrieval. Retrieval as a tool the model calls: search_manual(query, machine) | MC: which query needs exact match; and short answer: design the chunk label for the table row "3mm acrylic 40% power" | Contextual retrieval facts 1-5; context engineering just-in-time | 750 |
| 5 | Notes and memory files across sessions | Memory file per student: /memories/students/priya.md with training status, last machine used, preferences. Show 3-step sequence: session start view, session work, end update. Rules: save small, stable, reusable facts; never save volatile facts (calendar availability) or sensitive stuff without need; expiry; path restrictions; the app, not the model, owns the store. Compare to a plain database lookup tool (training status may be better as a database tool than notes: system of record) | Design question: for 5 facts, pick note / database tool / retrieval / context only: "Priya completed laser safety training", "laser cutter free Fri 2pm", "Priya prefers afternoon slots", "page 41 of the manual", "this session's chosen machine" | Memory tool doc facts 1-6; context engineering note-taking | 700 |
| 6 | Misconceptions (warning-colored box, 5 items, each: why tempting, why wrong, tiny example) | See list above | One mini true/false per item folded into the text (no separate quiz) | All | 450 |
| 7 | Worked example then faded practice | Worked: design context/memory for "Book me the 3D printer for Saturday; I'm new" in 6 labeled steps (what goes in context, what retrieved, what saved, token tally). Faded: "Can I use the CNC router alone? Last time I took the intro class" with step 1 given, step 2 half done, steps 3-5 blank; solution on demand | Faded task is the practice | Synthesis; all sources | 700 |
| 8 | Summary (4 lines), prompt to explain in own words ("explain to a teammate why we do not paste the manuals in"), go further (primary: context engineering article; others: Context windows doc, Memory tool doc, Contextual Retrieval), community pointer (e.g. r/LocalLLaMA or r/LLMDevs, or Anthropic developer Discord; verify before linking), what the next lesson covers (workflows vs agents), closing reminder to ask questions and that a quiz is ready | | | 500 |
| Total | | | | 5400 |

Budget check: 350+650+700+600+750+700+450+700+500 = 5400.

## Notes for the writer
- Two to four SVG figures: (a) context window as a stack of blocks growing per step (section 2, with token counts), (b) step vs session persistence timeline (section 3), (c) retrieval pipeline strip (section 4).
- Link back to the earlier lesson on the agent loop (check `lessons/` titles at write time; none existed when planned).
- Do not claim specific prices or window sizes; say "check the pricing page" and use clearly labeled illustrative numbers. Rule of thumb for tokens is approximate.
- Practice questions must not be reused in the quiz; write quiz items on different examples (e.g., 3D printer, CNC).
- Cite as you go with URLs from sources.md only. Record all in RESOURCES.md.
- Keep sentences short, casual, no textbook tone; every MC option the same length, correct answer position varied.
