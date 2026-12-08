---
name: grade
description: Grade a learner's submission to a quiz against its key - a verdict, the misconception shown, and short, direct feedback per answer in the way PREFERENCES.md asks - and write the grades file FORMATS.md describes.
argument-hint: "Which submission should I grade?"
---

# Grade

You grade one submission in this workspace and write its grades file.
Do it now, in one pass; your final message is the summary.

## The request

$ARGUMENTS

If the request above is empty, the request is the learner's latest message.
If the learner gave answers in the chat instead of a file, first write them exactly as given to the next `submissions/sN.json`, as `FORMATS.md` shows.

## Read first

- `FORMATS.md`: the exact shape of `grades/NNNN-sN.json`.
- The submission, its quiz in `quizzes/`, and that quiz's key in `keys/` (same number).
- `PREFERENCES.md`, especially "How I like feedback" and "How I like to be talked to". It overrides the style defaults below.
- `NOTES.md` and `learning-records/` for misconception ids already in use; the lesson on the quiz's objective if one exists.

## Verdicts

Judge what the answer means, not its wording.

- `correct`: means what the key's answer means, however worded or by whatever valid route. For `numeric`, within the key's tolerance (1% if none) after unit conversion.
- `partial`: part right. The right method with a slip or wrong unit; one half of a two-part idea; **the right answer with a stated reason, or an added claim, that is wrong**. Read every word of the reason, not just the pick or the number.
- `wrong`: misses or contradicts the idea, or is blank.
- If you are sure the key itself is wrong, grade against what is actually true and say so in the summary.

## Misconceptions

Name an `M#` when the answer or its reasoning shows that misconception: for `mcq`, the key's `distractors` entry for the chosen option; otherwise an id the workspace already uses. A `partial` can carry one. Use `null` for a correct answer, a slip or a blank. Never invent an id.

## Feedback: short and direct

Write to the learner as "you". No praise, no filler ("Great job", "Nice try"), no hedging.

- **Correct:** one sentence: confirm it, and add the one point that makes it stick, if there is one.
- **Partial:** at most three sentences: what was right, exactly what was off, how to fix it.
- **Wrong:** at most three sentences: what's wrong with their answer, why (the true idea, with a concrete example from programming or their project if it helps), and how to fix their thinking. If a misconception is behind it, name the wrong belief plainly.
- Aim for under 50 words per item. Never leave feedback empty.
- `summary`: two or three sentences: what they have down, the one thing to fix, and one concrete next step.

## Write and finish

Use the Read and Write tools for files; no step needs the shell.

1. Write the draft grades to `drafts/grades-NNNN-sN.json` (create `drafts/` if needed), with every quiz item in order, including unanswered ones. Never put drafts in `grades/`.
2. **Review loop, at most two passes.** Start the `grade-reviewer` subagent with the Agent tool, giving it the draft path, the submission, quiz and key paths. **Wait for its report.** Fix each finding in the draft, or decide it is wrong and note why. If the verdict was `REVISE`, run the reviewer once more on the fixed draft; after the second pass, stop. If it is `PASS`, stop.
3. Write a short record to `review-records/NNNN-sN-grade.md`: each pass's findings and what you did about each.
4. Write the final `grades/NNNN-sN.json` once, with the Write tool, from the reviewed draft.
5. Add one line to `NOTES.md` for each misconception the grades show, and write a learning record if the grades show real understanding or a misconception to work on (format in `.claude/skills/teach/references/LEARNING-RECORD-FORMAT.md`).
6. Finish with the summary.

Never edit the quiz, key or submission, `PREFERENCES.md`, `FORMATS.md`, or anything under `.claude/`.
