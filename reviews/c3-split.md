# Reviews: c3-split

Your quick rounds while you split up the teach job, and then the major review of `c3-split`.
Add one subagent of the teach pipeline per round, so the run before it shows the lesson without it and the run after it shows the lesson with it.
The major review covers the lesson only, and its previous step is `c2-review`.
`reviews/README.md` says how to write each part.
A rating on every criterion and What the next step should fix make the major review complete; the lines under each rating, Live tries and Compared with the previous step are optional, and you may leave their markers as they are.
You write your thoughts, ratings and feedback; Claude Code writes only the What changed part of each round.
Keep every heading as it is, because `p3 check` reads them, and add a round by copying the last one with its marker lines.

## Quick rounds

### Round 1

**Run:** bench/runs/c2-review/20261208-234531-agent-architecture-m30-r1, the c2-review full run

**My thoughts:**

I want to separate the lesson planning from the actual writing. The lesson reviewer used over 5 times as many tokens and still didnt get the lesson to the requested length. I want the planner to figure out the sources, structure and word counts before writing starts so there is less that needs to be fixed afterwards.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/lesson-planner.md, tutor/.claude/skills/teach/SKILL.md
- Why: The thoughts asked to separate planning from writing so sources, structure and word counts are settled before writing starts, so a lesson-planner subagent now reads the sources and writes drafts/plan.md with a word budget per section, and the teach skill writes from that plan.

### Round 2

**Run:** bench/runs/_live/20261209-002356-agent-architecture-m30-r1, an --only run of teach

**My thoughts:**

The planner didnt really improve the lesson and increased the cost from $1.15 to $1.31. The length ratio only went from 0.87 to 0.88 and the reviewer actually found more issues. I want the lesson writer to follow the plan's word budget for each section and avoid going into unnecessary technical details.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/lesson-writer.md, tutor/.claude/skills/teach/SKILL.md
- Why: The thoughts asked for a writer that follows the plan's word budget per section and leaves out unneeded technical detail, so a lesson-writer subagent now writes the draft from drafts/plan.md section by section to budget and inside the objective, and the teach skill only checks the draft before the review loop.

## Major review

**Run:** bench/runs/c3-split/20261209-024154-agent-architecture-m30-r1

**Live tries:**

TODO

### Lesson

#### Technical correctness and facts

Rating: 5

TODO

#### Pedagogy

Rating: 5

TODO

#### Alignment with the learning goal

Rating: 5

TODO

#### Overall quality

Rating: 4

TODO

### Compared with the previous step

TODO

### What the next step should fix

Splitting the lesson helped with both length and fit to the learner. The length ratio went from 0.87 to 0.96 but the reviewer still found 11 issues on the first pass and 9 on the second. I think the planning and writing should stay separate but we should try removing the expensive review loop. The final version should focus on keeping the improvements without spending as much on each lesson.
