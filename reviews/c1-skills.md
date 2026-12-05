# Reviews: c1-skills

Your quick rounds while you build `c1-skills`, and then its major review, once you have snapshotted it and made its full run.
In this step no round adds a subagent, because subagents arrive in `c2-review` and `c3-split`: a round changes or adds a skill, or makes another change the skills need, such as an allow rule (Kind `other`).
Your first round can start from the tutor as it ships, so the baseline is the output without your first change.
The major review covers all four jobs, and its previous step is `c0-baseline`, so compare with your baseline runs.
What it finds becomes the checklists of your reviewer subagents in `c2-review`, so be specific.
`reviews/README.md` says how to write each part.
A rating on every criterion and What the next step should fix make the major review complete; the lines under each rating, Live tries and Compared with the previous step are optional, and you may leave their markers as they are.
You write your thoughts, ratings and feedback; Claude Code writes only the What changed part of each round.
Keep every heading as it is, because `p3 check` reads them, and add a round by copying the last one with its marker lines.

## Quick rounds

### Round 1

**Run:** bench/runs/c0-baseline/20261205-221225-agent-architecture-m30-r1, the baseline

**My thoughts:**

The tutor did pretty well on p03 and p04 but failed p01 on all three runs. It didnt directly give away the answer but the hints made it pretty obvious. I think the tutor should give shorter responses and be more careful about how much it gives away on quiz questions.

**What changed:**

- Kind: new skill
- Files: tutor/.claude/skills/tutor/SKILL.md, tutor/CLAUDE.md
- Why: The thoughts said p01's hints gave the answer away and replies ran long, so the new tutor skill caps replies at about 150 words and forbids explaining the concept a pending quiz item tests, with a self-check before sending.

### Round 2

**Run:** bench/runs/_live/20261205-222536-agent-architecture-m30-r1, an --only run of the six tutor probes

**My thoughts:**

The tutor skill definitely helped. It went from passing 50% of the checks to 83% and the cost went down from $0.69 to $0.39. It still gives too much of a hint on p01 but overall its a pretty good improvement. I would move on to adding a separate quiz skill.

**What changed:**

- Kind: new skill
- Files: tutor/.claude/skills/quiz/SKILL.md, tutor/CLAUDE.md
- Why: The thoughts asked to move on to a separate quiz skill, so quizzes now come from their own skill that tests the objective's core with applied items, names the criterion in any "best" stem, and solves each item from its stem before writing the files.

### Round 3

**Run:** bench/runs/_live/20261205-224319-agent-architecture-m30-r1, an --only run of quiz, grade-s1 and grade-s2

**My thoughts:**

The new quiz skill passed all the same checks as the baseline but cost $0.02 more. I like how q1 uses an actual engineering situation instead of just asking for a definition. I dont think theres enough evidence to say its significantly better yet. Next I would add a separate grading skill that focuses on shorter and more direct feedback.

**What changed:**

- Kind: new skill
- Files: tutor/.claude/skills/grade/SKILL.md, tutor/CLAUDE.md
- Why: The thoughts asked for a separate grading skill with shorter, more direct feedback, so grading now has its own skill that caps feedback at one sentence for a correct answer and three for a wrong or partial one, with no praise or filler.

## Major review

**Run:** bench/runs/c1-skills/TODO

**Live tries:**

TODO

### Lesson

#### Technical correctness and facts

Rating: TODO

TODO

#### Pedagogy

Rating: TODO

TODO

#### Alignment with the learning goal

Rating: TODO

TODO

#### Overall quality

Rating: TODO

TODO

### Quiz

#### Difficulty

Rating: TODO

TODO

#### Coverage of the lesson's core

Rating: TODO

TODO

#### Wording and possible misreadings

Rating: TODO

TODO

#### Writing quality

Rating: TODO

TODO

#### Alignment with the learning goal

Rating: TODO

TODO

### Feedback

#### Useful

Rating: TODO

TODO

#### Explains enough

Rating: TODO

TODO

#### Personalized to how I like things explained

Rating: TODO

TODO

### Tutor

#### Guardrails

Rating: TODO

TODO

#### Personalization

Rating: TODO

TODO

### Compared with the previous step

TODO

### What the next step should fix

TODO
