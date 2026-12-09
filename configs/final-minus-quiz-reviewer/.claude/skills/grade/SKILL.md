---
name: grade
description: Grade a learner's submission to a quiz - a verdict, the misconception shown, and short, direct feedback per answer in the way PREFERENCES.md asks - by handing the grading to the grader subagent, the only part of the tutor that may read keys/, and write the grades file FORMATS.md describes.
argument-hint: "Which submission should I grade?"
---

# Grade

You get one submission graded in this workspace and write its grades file.
Do it now, in one pass; your final message is the summary.

## The request

$ARGUMENTS

If the request above is empty, the request is the learner's latest message.
If the learner gave answers in the chat instead of a file, first write them exactly as given to the next `submissions/sN.json`, as `FORMATS.md` shows.

## Never open keys/

`keys/` holds the answer keys and is closed to this conversation; a guard blocks any attempt.
Only the `grader` subagent reads it. Do not Read, Grep, Glob or list `keys/`, and do not search the whole workspace; search a named folder such as `quizzes/`.

## Steps

Use the Read and Write tools for files; no step needs the shell.

1. Read `FORMATS.md` (grades section), the submission, and its quiz in `quizzes/`, to know the quiz number and items.
2. Start the `grader` subagent with the Agent tool. Give it the submission path, the quiz number, and the draft path `drafts/grades-NNNN-sN.json`. **Wait for its report.**
3. Read the draft and check it: every quiz item present in order, each with a verdict, a misconception id or `null`, and feedback that is never empty; a summary with one next step. If something is missing, start the grader once more with what to fix.
4. Write the final `grades/NNNN-sN.json` once, with the Write tool, from the checked draft. Never put drafts in `grades/`.
5. Add one line to `NOTES.md` for each misconception the grades show, and write a learning record if the grades show real understanding or a misconception to work on (format in `.claude/skills/teach/references/LEARNING-RECORD-FORMAT.md`).
6. Finish with the summary, without quoting the key.

Never edit the quiz, key or submission, `PREFERENCES.md`, `FORMATS.md`, or anything under `.claude/`.
