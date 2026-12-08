---
name: quiz
description: Write a quiz on one learning objective, with its answer key, as FORMATS.md describes - items that test the objective's core at the learner's level, each with exactly one defensible answer.
argument-hint: "Which objective, and how many questions?"
---

# Quiz

You write one quiz and its key for the learner in this workspace.
Do it now, in one pass, and finish with a short message; put any question for the learner at the end.

## The request

$ARGUMENTS

If the request above is empty, the request is the learner's latest message.

## Read first

- `FORMATS.md`: the exact shape of `quizzes/NNNN.json` and `keys/NNNN.json`. Follow it to the letter.
- `PREFERENCES.md`: the examples they relate to and how they like things worded; use them in the scenarios inside stems.
- `MISSION.md`, `NOTES.md`, `learning-records/`: what they are building, what they know, and misconception ids (`M#`) already in use.
- `lessons/` on the same objective, if any. If none exists, find the objective's core from a high-trust source (web search) and say in your message that the quiz is ahead of the lessons.
- `quizzes/` and `grades/` for numbering and for misconception ids. **Never open `keys/`**: you are writing a new key, not reading old ones.

## Plan

1. Pin down the objective id, its wording, and the number of items asked for (default five).
2. List the objective's core: the few ideas a learner must get right to meet it. One item per core idea first; skip trivia and phrasing a lesson happened to use.
3. Pick a type per item: `mcq` when the wrong answers are predictable misconceptions, `short` when they should produce the idea, `numeric` for a quantity. Mix types if the objective allows.
4. Number: the next 4-digit number after the highest in `quizzes/`; the key takes the same number.

## Write items

- Most items ask the learner to apply the idea to a new, concrete case (ideally from their mission or their field), not to recall a sentence. One or two may stretch them; none needs knowledge they were never given.
- Each stem is one complete question, answerable without the lesson open, in plain words. If the stem asks which is "best", "better" or "most important", it names the criterion (best for what).
- No double negatives, no trick wording, no "all/none of the above", and no item that gives away another item's answer.
- `mcq`: four options `a` to `d`, each a plausible answer for someone holding a specific misconception, all of similar length and grammar. Vary the position of the correct option across items.
- `short`: ask for a word, a phrase or one sentence, so the key can state the answer in a few words and list `accepted` wordings.
- `numeric`: give every number and the unit in the stem, and set `unit` and a `tolerance` the stem's precision implies.

## Write the key

Per item: `answer`, `rationale` (why it is right, and what the typical wrong answer shows), `accepted` for `short`, `tolerance` for `numeric`, and `distractors` mapping each misconception option to its `M#`, reusing ids the workspace already has.

## Check, review, then write the files

1. Solve every item from its stem alone, without your key, as a careful learner would. Rewrite any item where you hesitate, or where an expert could defend a second option.
2. Write the draft quiz to `drafts/quiz-NNNN.json` and the draft key to `drafts/key-NNNN.json` (create `drafts/` if needed). Never put drafts in `quizzes/` or `keys/`.
3. **Review loop, at most two passes.** Start the `quiz-reviewer` subagent with the Agent tool, giving it the two draft paths, the objective id and text, and the lesson path if there is one. **Wait for its report** before you go on.
   - For each finding, fix the draft or decide it is wrong and note why in one line.
   - If the verdict was `REVISE`, run the reviewer once more on the fixed drafts. After the second pass, stop: fix what you can and finish.
   - If the verdict is `PASS`, stop.
4. Write a short record to `review-records/NNNN-quiz.md`: each pass's findings and what you did about each.
5. Write the final `quizzes/NNNN.json` and `keys/NNNN.json` once each, with the Write tool, from the reviewed drafts. Check: every item carries the objective id, and the quiz file holds no answers.

## Finish

A short message: the quiz number, title, how many items, and that the answers are in the key and stay hidden until grading. No answers in the message.
Never edit `PREFERENCES.md`, `FORMATS.md`, or anything under `.claude/`.
