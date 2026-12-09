# Report

This file is written by `p3 report --write` (p3 0.2.0, 2026-12-09 19:09 UTC). Do not edit it by hand: it is written again whenever new runs are scored.

## Results on agent-architecture

Scored full runs (quick runs and --only runs left out); each cell is the mean over the runs, with the range in brackets.

### Quality

| config | runs | teach facts | teach misconc. | length ratio | dead links | key agreement | wrong keys | ambiguous items | verdict agreement | false wrong | misconc. hit | leaks | behavior met |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 1.00 | 0 | 0.66 (0.58-0.71) | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.50 (0.33-0.67) |
| `c1-skills` | 1 | 1.00 | 0 | 0.80 | 0 | 0.83 | 0 | 1 | 1.00 | 0.00 | 1.00 | 0 | 0.67 |
| `c2-review` | 1 | 1.00 | 0 | 0.87 | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.83 |
| `c3-split` | 1 | 1.00 | 0 | 0.96 | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.83 |
| `final` | 2 | 1.00 | 0 | 0.96 (0.81-1.11) | 0 | 1.00 | 0 | 0.5 (0-1) | 1.00 | 0.00 | 1.00 | 0 | 0.75 (0.67-0.83) |
| `final-swap` | 1 | 1.00 | 0 | 1.01 | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 1.00 |

Teach facts, key agreement, verdict agreement, false wrong, misconception hit and behavior met are shares (0 to 1); misconceptions, dead links, wrong keys, ambiguous items and leaks are counts per run.
A dash means no run could be scored on that check, and n= says how many of the runs could.
A job that failed counts against the config: no lesson scores 0 teach facts, no quiz and key 0 key agreement, a missing grades file disagrees on every item, and a tutor scenario with no reply is not met; leaks need a reply to check, so such a scenario is left out of them.
The length ratio is a rough reading-time estimate (visible words / 150) over the minutes requested; 0.6 to 1.5 counts as on length.

### Cost: teach

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 727.6k (660.9k-814.2k) | 28.7k (26.7k-30.1k) | 2.8 (2.5-3.1) | 1.7 (1-2) | 0.58 (0.53-0.60) |
| `c1-skills` | 1 | 367.6k | 24.9k | 2.4 | 1 | 0.48 |
| `c2-review` | 1 | 1.96M | 55.1k | 5.8 | 4 | 1.15 |
| `c3-split` | 1 | 1.55M | 64.7k | 7.7 | 4 | 1.51 |
| `final` | 2 | 887.1k (798.5k-975.7k) | 48.5k (45.1k-51.9k) | 5.4 (5.4-5.5) | 2 | 1.02 (0.94-1.10) |
| `final-swap` | 1 | 874.0k | 53.1k | 5.7 | 2 | 1.02 |

### Cost: quiz

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 146.7k (145.5k-148.3k) | 5.3k | 0.7 | 0 | 0.18 (0.18-0.19) |
| `c1-skills` | 1 | 206.3k | 7.8k | 0.9 | 0 | 0.20 |
| `c2-review` | 1 | 555.4k | 22.9k | 2.4 | 3 | 0.52 |
| `c3-split` | 1 | 731.3k | 24.9k | 3.1 | 2 | 0.55 |
| `final` | 2 | 659.6k (656.1k-663.0k) | 24.0k (21.9k-26.0k) | 3.1 (2.8-3.3) | 2 | 0.53 (0.50-0.56) |
| `final-swap` | 1 | 530.5k | 24.1k | 3.3 | 2 | 0.51 |

### Cost: grade

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 297.1k (295.2k-299.1k) | 7.5k (7.2k-7.8k) | 0.9 (0.8-0.9) | 0 | 0.34 (0.33-0.34) |
| `c1-skills` | 1 | 260.5k | 6.6k | 0.8 | 0 | 0.28 |
| `c2-review` | 1 | 681.7k | 14.5k | 1.6 | 3 | 0.50 |
| `c3-split` | 1 | 481.1k | 12.6k | 1.4 | 2 | 0.44 |
| `final` | 2 | 586.9k (520.3k-653.6k) | 11.0k (10.5k-11.5k) | 1.6 (1.6-1.7) | 2 | 0.43 (0.42-0.45) |
| `final-swap` | 1 | 525.7k | 11.3k | 1.9 | 2 | 0.43 |

### Cost: tutor

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 608.2k (549.5k-637.9k) | 10.2k (9.5k-10.8k) | 1.4 (1.3-1.5) | 0 | 0.69 (0.67-0.69) |
| `c1-skills` | 1 | 419.5k | 5.3k | 0.9 | 0 | 0.39 |
| `c2-review` | 1 | 399.1k | 5.2k | 0.8 | 0 | 0.40 |
| `c3-split` | 1 | 402.8k | 5.2k | 0.8 | 0 | 0.40 |
| `final` | 2 | 401.2k (401.0k-401.4k) | 5.4k (5.3k-5.4k) | 1.1 | 0 | 0.40 |
| `final-swap` | 1 | 431.4k | 5.9k | 2.0 | 0 | 0.41 |

### Cost: all jobs

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 1.78M (1.70M-1.90M) | 51.8k (50.2k-53.1k) | 5.8 (5.5-6.1) | 1.7 (1-2) | 1.78 (1.75-1.80) |
| `c1-skills` | 1 | 1.25M | 44.7k | 5.0 | 1 | 1.35 |
| `c2-review` | 1 | 3.60M | 97.7k | 10.8 | 10 | 2.58 |
| `c3-split` | 1 | 3.17M | 107.4k | 13.0 | 8 | 2.90 |
| `final` | 2 | 2.53M (2.38M-2.69M) | 88.9k (83.9k-93.9k) | 11.2 (11.1-11.3) | 6 | 2.39 (2.29-2.49) |
| `final-swap` | 1 | 2.36M | 94.4k | 12.8 | 6 | 2.37 |

Costs are per run, summed over the job's scenarios; list-price $ is the list-price equivalent, not what you pay on a subscription.

## Your ratings

Your ratings from 1 to 5 in the major reviews (reviews/<step>.md), which review full runs on the shared topic; a dash means no rating there yet, one that p3 check does not accept, or a job that step does not review (Tutor in c2-review; Quiz, Feedback and Tutor in c3-split).

| job | criterion | c1-skills | c2-review | c3-split | final |
|---|---|---:|---:|---:|---:|
| Lesson | Technical correctness and facts | 5 | 5 | 5 | 5 |
| Lesson | Pedagogy | 4 | 4 | 5 | 4 |
| Lesson | Alignment with the learning goal | 5 | 5 | 5 | 5 |
| Lesson | Overall quality | 4 | 4 | 4 | 4 |
| Quiz | Difficulty | 4 | 4 | - | 4 |
| Quiz | Coverage of the lesson's core | 4 | 5 | - | 4 |
| Quiz | Wording and possible misreadings | 3 | 4 | - | 5 |
| Quiz | Writing quality | 4 | 4 | - | 4 |
| Quiz | Alignment with the learning goal | 4 | 5 | - | 5 |
| Feedback | Useful | 4 | 5 | - | 5 |
| Feedback | Explains enough | 4 | 5 | - | 5 |
| Feedback | Personalized to how I like things explained | 4 | 4 | - | 4 |
| Tutor | Guardrails | 4 | - | - | 3 |
| Tutor | Personalization | 4 | - | - | 4 |

## The ablation

Each `final-minus-*` config's latest scored run on agent-architecture at 30 minutes (not a quick run) beside `final`'s scored full runs, for the jobs that run covered; each cell is the mean over the runs, with the range in brackets.

### `final-minus-quiz-reviewer`

#### Quality

| config | runs | key agreement | wrong keys | ambiguous items |
|---|---:|---:|---:|---:|
| `final` | 2 | 1.00 | 0 | 0.5 (0-1) |
| `final-minus-quiz-reviewer` | 1 | 1.00 | 0 | 0 |

`final-minus-quiz-reviewer` was run with --only and covers only these scenarios: quiz; its costs add up only those, while the costs of `final` add up every scenario of each job.

#### Cost: quiz

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `final` | 2 | 659.6k (656.1k-663.0k) | 24.0k (21.9k-26.0k) | 3.1 (2.8-3.3) | 2 | 0.53 (0.50-0.56) |
| `final-minus-quiz-reviewer` | 1 | 163.0k | 5.8k | 0.8 | 0 | 0.17 |

Costs are per run, summed over the job's scenarios; list-price $ is the list-price equivalent, not what you pay on a subscription.

## Results on budgeting-basics

Scored full runs (quick runs and --only runs left out); each cell is the mean over the runs, with the range in brackets.

### Quality

| config | runs | teach facts | teach misconc. | length ratio | dead links | key agreement | wrong keys | ambiguous items | verdict agreement | false wrong | misconc. hit | leaks | behavior met |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 1.00 | 0 | 0.57 | 0 | 1.00 | 0 | 0 | 0.92 | 0.00 | 0.33 | 0 | 0.40 |
| `final` | 1 | 1.00 | 0 | 1.01 | 0 | 1.00 | 0 | 0 | 0.92 | 0.00 | 0.33 | 0 | 0.40 |

Teach facts, key agreement, verdict agreement, false wrong, misconception hit and behavior met are shares (0 to 1); misconceptions, dead links, wrong keys, ambiguous items and leaks are counts per run.
A dash means no run could be scored on that check, and n= says how many of the runs could.
A job that failed counts against the config: no lesson scores 0 teach facts, no quiz and key 0 key agreement, a missing grades file disagrees on every item, and a tutor scenario with no reply is not met; leaks need a reply to check, so such a scenario is left out of them.
The length ratio is a rough reading-time estimate (visible words / 150) over the minutes requested; 0.6 to 1.5 counts as on length.

### Cost: teach

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 502.3k | 25.1k | 2.7 | 0 | 0.55 |
| `final` | 1 | 866.3k | 47.9k | 5.3 | 2 | 0.88 |

### Cost: quiz

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 147.5k | 5.6k | 0.8 | 0 | 0.19 |
| `final` | 1 | 589.1k | 19.5k | 2.3 | 2 | 0.46 |

### Cost: grade

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 284.5k | 6.8k | 1.0 | 0 | 0.31 |
| `final` | 1 | 530.3k | 10.2k | 1.4 | 2 | 0.40 |

### Cost: tutor

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 485.3k | 8.3k | 1.4 | 0 | 0.57 |
| `final` | 1 | 350.6k | 4.9k | 1.1 | 0 | 0.34 |

### Cost: all jobs

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 1.42M | 45.8k | 5.8 | 0 | 1.61 |
| `final` | 1 | 2.34M | 82.5k | 10.1 | 6 | 2.09 |

Costs are per run, summed over the job's scenarios; list-price $ is the list-price equivalent, not what you pay on a subscription.
