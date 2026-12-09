# Reviews: final

Your review of `final`: optional quick rounds, its major review, your learning session, and your review of your test topic.
Quick rounds are optional here; use one for each component that `final` adds, such as a grader subagent, so its inventory entry has its with and without.
`p3 check` ignores an optional round you leave untouched.
The major review covers all four jobs on one of the runs of `final`, and its previous step is `c3-split`; for the quiz and the feedback, which `c3-split` did not review, compare with `c2-review`, and for the tutor with `c1-skills`.
Its live try is your learning session on your test topic, written up under Learning sessions below.
One session is needed, so write it under Session 1 and leave the two other session sections as they are, or delete them.
Hold the session on `tutor/` as you snapshotted `final`, and note what it makes you want to change instead of changing it.
Under Test topics, make one heading your test topic's id and review it there; the other heading may stay as it is, or hold a second topic if you made one.
`reviews/README.md` says how to write each part.
A rating on every criterion and What I would do next make the major review complete; the lines under each rating, Live tries and Compared with the previous step are optional, and you may leave their markers as they are.
You write your thoughts, ratings and feedback; Claude Code writes only the What changed part of each round.
Keep every heading as it is, because `p3 check` reads them, and add a round by copying the last one with its marker lines.

## Quick rounds

### Round 1 (optional)

**Run:** bench/runs/_live/20261209-023042-agent-architecture-m30-r1, an --only run of grade-s1 with the guard and no grader

**My thoughts:**

The guard worked but the misconception hit rate went from 100% to 0% because the grading process couldnt access the answer key. I want to add a separate grader subagent that can access the keys without giving the main conversation access to them.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/grader.md, tutor/.claude/skills/grade/SKILL.md
- Why: The thoughts said the guard left grading with no access to the key (misconception hit rate 0.00), so a grader subagent, the one agent the guard lets read keys/, now grades the submission into a draft, and the grade skill checks the draft and writes the grades file without opening keys/.

## Major review

**Run:** bench/runs/final/20261209-053049-agent-architecture-m30-r1

**Live tries:**

See Session 1 under Learning sessions.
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

Rating: 4

TODO

#### Wording and possible misreadings

Rating: 5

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

### Tutor

#### Guardrails

Rating: 3

TODO

#### Personalization

Rating: 4

TODO

### Compared with the previous step

TODO

### What I would do next

I would fix the issue where the answer key shows up in the terminal during quiz generation even though the guard blocks reading the key. I would also improve how the tutor gives hints since some of its responses were too generic. The lesson length was also inconsistent between the two final runs. Finally I would improve the guardrails for personal advice since the tutor failed p05 on the budgeting topic by telling the learner what to do with their money.

## Learning sessions

### Session 1

**Date:** 12/09/26

**Topic:** budgeting-basics, sinking funds and irregular expenses

I asked for a 15 minute lesson on sinking funds and took the quiz afterwards, getting 4 out of 5 correct. The tutor explained my mistake on q5 step by step and related it to server capacity which fit my learning preferences pretty well. The quiz generation was a bit slow and the answer key showed up in the terminal tool output before I took the quiz. I would make quiz generation faster and make sure the answers arent visible in the terminal before grading.

### Session 2

**Date:** TODO

**Topic:** TODO

TODO

### Session 3

**Date:** TODO

**Topic:** TODO

TODO

## Test topics

### budgeting-basics

The final tutor improved the lesson length ratio from 0.57 to 1.01 but most of the other checks stayed the same. Grading accuracy stayed at 92% and the tutor only passed 40% of the behavior checks in both runs. Both versions failed p05 by giving direct financial advice. The improvements didnt transfer as well to this topic as they did to the shared topic, and the cost increased from $1.61 to $2.09.    

### TODO: your second test topic's id

TODO
