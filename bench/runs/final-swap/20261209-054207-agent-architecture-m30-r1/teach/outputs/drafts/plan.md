# Plan: O3, context and memory in an agent (30 minutes)

Learner: Riley. Little technical background, knows Python basics, the loop (record 0002) and that a model sees only training plus the text given (record 0001). Prefers slow, step-by-step, longer explanations, analogies and several examples from cooking, shopping, gardening and everyday life; defines every term; gentle feedback that names what was right first; friendly tone with questions throughout.

## The one thing Riley can do by the end
Given the makerspace assistant, Riley can decide and justify, for three kinds of information (the conversation so far, a student's training status, and a 200-page laser cutter manual), what stays in the context window, what is saved between sessions as notes, and what is fetched by retrieval.
Tie to the mission: this is the success item "decide what the assistant keeps in its context, what it saves between sessions, and how it finds the right page in a long manual", and it drives cost per request.

## Core ideas
1. Context window = all the text the model sees in one call (system prompt, tool definitions, history, tool results, and its own output); it has a limit and is the model's only working memory.
2. Between steps: the model remembers nothing; the program resends the whole history every call, so context grows each step and cost and slowness grow with it (tokens introduced as units of text).
3. More is not better: context rot, so curate; ways to shrink: clear old tool results, summarize (compaction), fetch only what is needed.
4. Between sessions: nothing is kept unless the program saves it. Notes (written to a file or database, read back at the start) are the simplest memory.
5. Retrieval: keep the long material outside, search it, and put only the few relevant pieces in the window.
6. Memory has upkeep: notes can go stale or be wrong.

## Misconceptions to address (Riley-specific first)
- "The model remembers earlier chats, like a person." Tempting from chatbot use. Truth: every call starts blank; the program resends history. Ties to record 0002 gap (every step is a separate call).
- "A bigger context window means I can paste in the whole manual and be done." Truth: cost per call, context rot, and the window still resets between sessions.
- "Memory means the model learns or is retrained from chats." Out of scope (training); memory is just saved text put back into the prompt.
- "Retrieval and notes are the same thing." Notes are what the agent writes down about things; retrieval is searching existing documents. Both put text into the window.
- "Saved notes are always right." Riley already noticed confident outdated facts; connect to stale notes (a student's status changes).
- "Tokens are words." Light touch: roughly word pieces; only enough to explain the limit and cost.

## Target
Target visible words = 180 x 30 = 5400 (budget sums to 5400). Note that LESSONS.md and FORMATS.md use 150 words per minute for the estimate, so check FORMATS.md before the writer finishes; if the bench uses 150, the writer should treat 4500 as the floor and keep the plan's proportions.

## Sections

| # | Section and one idea | Concrete example (Riley's world) | Practice question | Facts and source | Words |
|---|---|---|---|---|---|
| 0 | Opening and warm-up: the win, the tie to the mission, two recall questions | Warm-up: (a) who runs the tool in the loop, the model or the program? (b) why can a chatbot state an outdated fact? | Recall, answers on demand | Records 0001, 0002 | 400 |
| 1 | The context window is the model's whole desk for one call | A cook's counter: only what is on the counter can be used for this dish; recipe card, ingredients, and the dish being made all take space. Then: the assistant's system prompt, tool descriptions, the question, the calendar result | Which of these count toward the window: the question, the calendar tool result, the tool descriptions, the model's reply? (all) | S2: window is all text referenced including the response; everything counts (system prompt, messages, tool results, tool definitions, output); "working memory" distinct from training. Define token briefly | 600 |
| 2 | Between steps: the model remembers nothing, the program resends everything | Shopping list rewritten in full on a fresh page each trip, with new items added at the bottom; trace "Is the laser cutter free Friday?" over 3 model calls, showing the growing pile | Predict: at step 3, what text is sent? Is the step-1 calendar result still there? (yes, resent) Why does the third call cost more than the first? | S2: each turn's input is all previous history plus the new message; outputs become next input; S1 context definition. Cost link: more tokens per call | 650 |
| 3 | More is not better: context rot and ways to trim | Overstuffed pantry or a crowded recipe: you can still cook but find the salt slowly and mistake things; clearing old tool results = clearing finished dishes off the counter; summarizing = a note card of the stew so far | A long manual search result sits in context after the answer is found; which fix: clear it, summarize, or leave it? Choose and justify (cost) | S2: more context is not automatically better, recall degrades; S1: attention budget, compaction, tool-result clearing | 500 |
| 4 | Between sessions: a new session starts empty unless the program saved something | A garden: you come back next week and the plants are there, but only because the soil kept them; the model has no soil. A student returns for a second visit and the assistant does not know they passed the laser training | Two-option: after the session ends, where is the student's training status? Choose between the window, the model, and a saved file or database (saved file) | S2 tip on multi-session state; S1: memory persisted outside the context window. Short-term versus long-term only as plain words (inside window / outside it) | 600 |
| 5 | Notes as memory: write them down, read them back | Gardener's notebook or a recipe card with "less salt next time"; a Python dict saved as JSON (Riley knows JSON): {"riley": {"laser_training": "passed", "date": ...}}. Show the two moves: write a note with a tool, read the note at the start of the next session and put it into the window | Which of these three facts deserve a note (student's training status, today's weather chat, the machine booking rules)? Design one note entry | S1: structured note-taking, agent writes notes outside the window and pulls them back; S2 tip. Keep notes small, to save tokens | 600 |
| 6 | Retrieval: find the right page of a long manual and bring only that | Cookbook index: you do not read the whole cookbook to find the bread recipe; you look up "bread" and open page 112. Manual split into pages or chunks; a search tool returns the 2 or 3 best; only those enter the window. Mention just-in-time (hold a page reference, load when needed) | The student asks about the laser cutter's air assist. Order the steps: search, get page, put into window, answer. Then: why not paste the whole manual each call? (cost, rot, repeated every step) | S1: just-in-time retrieval with lightweight identifiers, loads at runtime, trade-off is speed. S2: cost of everything in window; context rot. Define chunk and search plainly; do not teach embeddings beyond one sentence | 650 |
| 7 | Misconceptions: four to five from the list above, each as "tempting idea / why it is tempting / small example showing why it fails" | Mostly the chatbot-remembers idea, the paste-it-all idea, and stale notes (student's status revoked) | One true/false with feedback per misconception (short) | S1, S2 | 450 |
| 8 | Worked example then faded practice | Worked: "Book me the 3D printer tomorrow, and I still need the safety training, right?" Step by step: what is in context at each step, what is read from notes, what is retrieved from the manual, what is saved at the end, with a final tally of what stays out. Faded: the same table for "What settings should I use for 3 mm acrylic on the laser cutter, and remember I prefer mornings", with step 1 filled, step 2 half, steps 3 to 5 blank, solution on demand | Fill the table: window / note / retrieval for each item | S1, S2 (all) | 650 |
| 9 | Summary, own-words prompt, go further, closing | Own-words prompt: "Explain to a teammate why the assistant does not keep the whole manual in the prompt." Primary source S1; others S2 (and Elastic only if opened). Community: suggest a place to test judgment, such as an agent-builders forum or subreddit found by search, or ask the tutor; reminder to ask follow-ups and that a quiz is ready | Self-explanation | S1, S2 | 300 |
| | Total | | | | 5400 |

## Figures (two to three, inline SVG, 640-wide viewBox)
1. Window as a box that grows over three calls, with labeled layers (instructions, tools, history, results, reply).
2. Three stores: in the window / saved notes / manual outside, with arrows labeled "resend", "read at start", "search".
3. Optional: the worked-example table as a diagram.

## Notes for the writer
- Quiz 0001 is ungraded; do not rely on records beyond 0001 and 0002. No earlier lessons exist, so there are no lesson links yet.
- Keep every practice question out of the future quiz; the quiz will test fresh cases (for example a recipe-app or shop assistant).
- Keep options equal in length and vary the correct position.
- Do not name specific model products or versions; sizes change.
- Out of scope: embeddings math, training, hosting, multi-agent (next lessons: workflows versus agents, and multi-agent).
