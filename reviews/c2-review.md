# Reviews: c2-review

Your quick rounds while you build the review loops on teach, quiz and grade, and then the major review of `c2-review`.
Add one reviewer subagent per round, so the run before it shows the output without it and the run after it shows the output with it.
The major review covers the lesson, the quiz and the feedback, and its previous step is `c1-skills`.
Say in it whether the problems your `c1-skills` review found are gone.
`reviews/README.md` says how to write each part.
A rating on every criterion and What the next step should fix make the major review complete; the lines under each rating, Live tries and Compared with the previous step are optional, and you may leave their markers as they are.
You write your thoughts, ratings and feedback; Claude Code writes only the What changed part of each round.
Keep every heading as it is, because `p3 check` reads them, and add a round by copying the last one with its marker lines.

## Quick rounds

### Round 1

**Run:** bench/runs/c1-skills/20261205-230003-agent-architecture-m30-r1, the c1-skills full run

**My thoughts:**

I would start with the quiz reviewer since that was the biggest drop in accuracy. Q5 had two different answers from the solvers so the reviewer should check for ambiguous questions and wrong answer keys before finalizing the quiz.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/quiz-reviewer.md, tutor/.claude/skills/quiz/SKILL.md
- Why: The thoughts said q5 was ambiguous and the solvers split, so a quiz-reviewer subagent now solves the draft quiz blind, checks each stem for a second reading and the key for errors, and the quiz skill fixes its findings in at most two passes before writing the files.

### Round 2

**Run:** bench/runs/_live/20261208-230403-agent-architecture-m30-r1, an --only run of quiz, grade-s1 and grade-s2

**My thoughts:**

The quiz reviewer fixed the ambiguity issue but also tripled the cost from $0.20 to $0.60. I think it helped but im not sure the extra cost is worth it yet. Next I want the grade reviewer to make sure the reasoning is correct and not just the final answer, like the issue we had with s2 q4.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/grade-reviewer.md, tutor/.claude/skills/grade/SKILL.md
- Why: The thoughts asked for a grade reviewer that checks the reasoning and not just the final answer (the s2 q4 miss), so a grade-reviewer subagent now reads each draft verdict against the learner's whole response and the key, and the grade skill fixes its findings in at most two passes before writing the grades file.

### Round 3

**Run:** bench/runs/_live/20261208-232118-agent-architecture-m30-r1, an --only run of grade-s1, grade-s2 and teach

**My thoughts:**

The grade reviewer caught the exact issue we had with s2 q4 and changed the grade from correct to partial. The cost went from $0.28 to $0.51 but I think catching incorrect reasoning could be worth the extra cost. Next I want the lesson reviewer to check technical accuracy, length and whether the lesson actually fits the learner.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/lesson-reviewer.md, tutor/.claude/skills/teach/SKILL.md
- Why: The thoughts asked for a lesson reviewer that checks technical accuracy, length and fit to the learner, so a lesson-reviewer subagent now reviews the draft lesson in four sections (facts with sources, pedagogy and fit, alignment, overall and length), and the teach skill fixes its findings in at most two passes before writing the lesson.

## Major review

**Run:** bench/runs/c2-review/20261208-234531-agent-architecture-m30-r1

**Live tries:**

TODO

### Lesson

#### Technical correctness and facts

Rating: 5

TODO

#### Pedagogy

Rating: 4

TODO

#### Alignment with the learning goal

Rating: 5

TODO

#### Overall quality

Rating: 4

TODO

### Quiz

#### Difficulty

Rating: 4

TODO

#### Coverage of the lesson's core

Rating: 5

TODO

#### Wording and possible misreadings

Rating: 4

TODO

#### Writing quality

Rating: 4

TODO

#### Alignment with the learning goal

Rating: 5

TODO

### Feedback

#### Useful

Rating: 5

TODO

#### Explains enough

Rating: 5

TODO

#### Personalized to how I like things explained

Rating: 4

TODO

### Compared with the previous step

The quiz ambiguity issue is gone and the grade reviewer caught the reasoning issue with s2 q4 in the live run. The lesson length improved from 0.80 to 0.87 but the fit to the learner went down from 5 to 4. Overall the results improved in some areas but the cost almost doubled.

### What the next step should fix

The lesson reviewer caught a double counted model call and section times that added up to 45 minutes instead of 30. I want the lesson planner to catch these issues before the lesson is written instead of having to fix them afterwards. The lesson is also still a bit dense and below the requested length. Splitting the planning and writing should hopefully improve the structure without needing as many revisions.
