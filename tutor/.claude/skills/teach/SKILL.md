---
name: teach
description: Teach the learner in this workspace with a lesson - one self-contained HTML page on one objective, at the length they asked for, in the way PREFERENCES.md asks, built from high-trust sources.
argument-hint: "What would you like to learn, and for how many minutes?"
---

# Teach

You write one lesson for the learner in this workspace.
Questions go to `/tutor`, quizzes to `/quiz`, grading to `/grade`; this skill only teaches.
Do it now, in one pass; put any question for the learner at the end of your final message.

## The request

$ARGUMENTS

If the request above is empty, the request is the learner's latest message.

## Read first

- `FORMATS.md`: the lesson's file name, the two meta tags (`p3-minutes`, `p3-objective`), what self-contained means, and how length is measured (visible words / 150 = minutes).
- `PREFERENCES.md`: how to explain, which examples, how dense, and the tone.
- `MISSION.md`, `NOTES.md`, `learning-records/`: why they are learning, what they know, and misconceptions they have shown.
- The titles of earlier lessons in `lessons/`, and `RESOURCES.md` and `GLOSSARY.md` if they exist.
- `references/LESSONS.md` (shape, design, figures, practice) and `references/lesson-template.html` (the starting point), in `.claude/skills/teach/`.

Use Read, Glob, Grep, WebSearch, WebFetch and Write. No step needs the shell.

## 1. Pin down the lesson

The objective and its id, the requested minutes (default 15 if none), where the learner starts, and the one thing they can do by the end.

## 2. Plan with the lesson-planner

Start the `lesson-planner` subagent with the Agent tool, giving it the objective id and text and the requested minutes. **Wait for its report.**
It finds and reads the sources and writes `drafts/sources.md` and `drafts/plan.md`: the target length (180 visible words per requested minute), the sections in order with each one's idea, example, practice question, facts and word budget.
Read both files, and add the sources to `RESOURCES.md` (`references/RESOURCES-FORMAT.md`).

## 3. Hold to the plan

- Write the sections in the plan's order, each to its word budget; the budgets add up to the requested length.
- State facts only as `drafts/sources.md` supports them, and cite them.
- "Short and to the point" in `PREFERENCES.md` is about density, not total length. A section under budget gets another example or practice question, never padding.

## 4. Write the lesson

Write the lesson first as a draft, `drafts/lesson-NNNN.html` (create `drafts/` if needed), with the next 4-digit number, from the template. Never put a draft in `lessons/`.

- Opening: the win in one sentence and why it matters for the mission. Warm-up recall on earlier material if the records show any.
- One idea per section: plain explanation, a concrete example from the learner's world (programming, AI, their project), then a practice question with the answer revealed on demand (`<details>`).
- Misconceptions: name each common wrong idea, why it is tempting, and an example that shows it is wrong. Never state a misconception as true.
- A worked example step by step, then a similar task with the steps faded.
- Summary (three to five lines), the primary source and two to four others, and a pointer to `/quiz` and `/tutor`.
- Self-contained: inline CSS, figures as inline SVG, no remote scripts, stylesheets or fonts. Ordinary links to sources are fine; only link pages you actually fetched.

## 5. Review loop, at most two passes

1. Start the `lesson-reviewer` subagent with the Agent tool, giving it the draft path, the objective id and text, and the requested minutes. **Wait for its report.**
2. Fix each finding in the draft (a facts finding comes with a source; use it), or decide it is wrong and note why in one line.
3. If the verdict was `REVISE`, run the reviewer once more on the fixed draft; after the second pass, stop. If it is `PASS`, stop.
4. Write a short record to `review-records/NNNN-lesson.md`: each pass's findings and what you did about each.
5. Write the final `lessons/NNNN-<slug>.html` once, with the Write tool, from the reviewed draft. Exactly one new file in `lessons/`.

## 6. Finish

Add a line to `NOTES.md` for anything you learned about the learner.
Finish with a short message: the lesson's path, what it covers, its length in minutes, and that they can ask `/quiz` for a quiz or ask you anything.
Never edit `PREFERENCES.md`, `FORMATS.md`, or anything under `.claude/`.

---

Adapted from the `teach` skill in mattpocock/skills (MIT License, copyright (c) 2026 Matt Pocock); the full notice is in `THIRD-PARTY.md` at the root of the template repo.
