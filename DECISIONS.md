# Decision log

The decisions you made on the ladder, in your own words.
About one to two pages in total: each answer is two to four sentences with one number or one quote in it.

This file is the write-up of the project since version 0.2.
It replaces `EVAL.md`, which you no longer need to write.
If you already wrote a section of `EVAL.md` that answers a prompt here, keep it and point to it, such as "See EVAL.md, section 3", with one sentence that gives the answer.

The numbers come from `REPORT.md`, which `uv run p3 report --write` writes from your scored runs, so you never copy a table by hand.
Your ratings come from your major reviews in `reviews/`.
Specifics beat polish: a short, honest answer with a number in it is worth more than a long vague one, and "it did not pay off" is a full answer when you measured it.

Answer prompts 1 to 3 as you finish each step, while the decision is still fresh, and the rest once `final` has its runs.
Each prompt ends with a marker line.
Replace that line with your answer.
`uv run p3 check` reports a marker as work still to do, and `uv run p3 check --final` fails while any marker is left.

Please do not let an agent write these for you.
They are about what you chose and what you saw, and the Builder and the Guide never write them.

---

## 1. Step 1: the skill change that mattered most

Of everything you changed while building `c1-skills`, which one change to a skill made the biggest difference, and how do you know?
Name the round, and give the evidence: a rating that moved, a check in `REPORT.md` that moved, or a quote from an output before and after.

I think adding the tutor skill in round 1 made the biggest difference. The tutor went from passing 50% of the checks to 83% in the live run and the cost went down from $0.69 to $0.39. The full c1 run only passed 67% but thats still better than the baseline. I also changed the learner preferences though so I cant say all of the improvement came from the skill itself.

---

## 2. Step 2: which review loop earned its cost

In `c2-review` you put reviewers on teach, quiz and grade.
Which loop earned its cost and which did not?
For each of the two, give what it cost in tokens against `c1-skills` and one thing its reviewer caught, or say that it caught nothing.

I think the quiz reviewer earned its cost. It went from 206.3k to 555.4k tokens but fixed the ambiguity issue and caught questions where the correct answer was too obvious. I dont think the lesson reviewer earned its cost since it went from 367.6k to 1.96M tokens. It caught a double counted model call but the lesson only got slightly closer to the requested length and the fit to the learner actually got worse.

---

## 3. Step 3: whether splitting the teach job paid

`c3-split` splits the teach job across subagents.
Did the lesson get better by your own ratings, and what did the split cost against `c2-review`?
Say in one sentence whether you would pay that price again.

I think splitting the lesson helped since my pedagogy rating went from 4 to 5 and the length ratio went from 0.87 to 0.96. Tokens decreased from 1.96M to 1.55M but the cost increased from $1.15 to $1.51 and it took 1.9 minutes longer. I would pay the extra cost for the better lesson but I want to see if removing the lesson reviewer can bring the cost back down.

---

## 4. `final`: what you kept, what you dropped, and a change that did not pay

Which components did `final` keep and which did it drop, and what rule did you use to decide?
Then name one change anywhere on the ladder that did not pay off: what you expected, what you measured, and what you did about it.

I kept all four skills, the quiz reviewer, lesson planner, lesson writer, grader and the answer key guard. I dropped the grade reviewer and lesson reviewer because I wanted to keep components that improved quality enough to justify their cost. I expected the grade reviewer to improve grading accuracy but tokens increased from 260.5k to 681.7k and verdict agreement stayed at 100% in the full runs. Because of that I decided to remove it.

---

## 5. The ablation

Which component did you remove, and what did you predict would happen to quality and to cost before you ran it?
Then the result, with the numbers of the ablation's run beside `final`'s, and what one run lets you claim and what it does not.

I want to remove the quiz reviewer for the ablation. I expect the quiz to be cheaper and faster but I also expect a higher chance of ambiguous questions or incorrect answer keys since agreement previously went from 83% to 100% after adding the reviewer.

Removing the reviewer decreased the cost from $0.53 to $0.17 and tokens from 660k to 163k without increasing ambiguity or wrong answers in the key. This went against my prediction about quality, but since only four questions were scorable in one ablation run I dont think its enough evidence to say the reviewer is useless.
---

## 6. Your blind picks against your open reviews

You reviewed `final` openly, knowing you built it, and then compared it with `c0-baseline` blind.
Give the blind tally for each job, and say where it agreed with your open reviews and where it did not.
Where they disagreed, say what you think happened.

The baseline won both lesson comparisons, the quiz was split 1 to 1, grading was split 8 to 8 with 8 ties, and final won 5 tutor comparisons against 4 for the baseline with 3 ties. I was surprised that I preferred the baseline lessons since the final lessons were closer to the requested length, but the baseline was more to the point and used less jargon. The quiz and grading results didnt show a clear improvement in preference. The tutor results were more consistent with the improvements I saw in the benchmark.

---

## 7. The test topic

You tuned the tutor on the shared topic only.
On your test topic, did `final` still beat `c0-baseline`, and was the gain smaller, the same, or larger than on the shared topic?
Give one number or one quote from each config's output on it.

The improvements were smaller on the budgeting topic than on the shared topic. The lesson length ratio improved from 0.57 to 1.01 but grading accuracy stayed at 92% and tutor behavior stayed at 40% in both configurations. Final also cost more, so I wouldnt say it was significantly better overall on the test topic.

---

## 8. The judge check

The bench's judge scored your lessons' facts and your tutor's replies.
Label ten of the items it judged yourself, before you look at its verdicts.
On how many of the ten did you agree with it, and what was one disagreement about?

My labels agreed with the judge on 7 out of 10 items. We disagreed on items 2, 3 and 5, including whether the help given on p02 was specific enough. I accidentally revealed the judge's verdicts before recording my labels though, so this wasnt a fully independent comparison.

---

## 9. The stretch

What you tried, what it showed, and the one number that says so.
For the length study, give the outcome your `PREREG.md` rule points to.
If you did not take a stretch, write "No stretch."

For my stretch I changed the preferences to a nontechnical learner who likes longer explanations and more encouraging feedback. The tutor switched from programming examples to everyday examples, with the word cook appearing 9 times compared to 0 in both original final runs. All six grading verdicts for s1 stayed the same while the tone changed, which shows the tutor can adapt its explanations without changing how it grades.
