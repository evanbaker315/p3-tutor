# Plan: O1, sinking funds for irregular expenses (15 min)

No MISSION.md, NOTES.md, records or earlier lessons exist. No warm-up recall is possible; skip it, and say in the opening that this is lesson 1. Lesson number 0001, slug e.g. `sinking-funds`.
Style from PREFERENCES.md: simple English, concrete example first then the rule, step by step for the tricky part, short, casual, programming/SWE/AI/real-life examples, no textbook voice. Mission is unknown: tie to "budgeting basics" (the learner's stated topic), and say the lesson is the first in a budgeting path.

## The one thing the learner can do
List their non-monthly expenses, compute each one's monthly set-aside (amount / months until due), and add the sum as a line in a regular monthly budget. Mission tie: budgeting basics, so a big bill never knocks the monthly budget over.

## Target
Visible words = 180 x 15 = 2700.

## Core ideas
1. Irregular (non-monthly) expense: predictable but not monthly (insurance, annual domain or SaaS renewal, laptop replacement, holiday gifts, car repair).
2. Sinking fund: money set aside gradually for a known future expense.
3. Monthly set-aside = amount / months until due (not / 12 by default).
4. Run it alongside the monthly budget: the set-aside is one more line, and the total of all set-asides is one number you plan around.
5. Sinking fund (known) vs emergency fund (unknown).

## Misconceptions (learner-type: technical, new to personal finance)
- "Divide by 12 always." Wrong when the due date is sooner than a year; use months remaining. (Money Crashers $1,200 in 4 months example.)
- "Irregular means unexpected, so the emergency fund covers it." No: predictable bills are the sinking fund's job.
- "I will just pay it from that month's income / a credit card." Works only if that month has slack; a $600 bill breaks a month that already spends everything.
- "It needs a separate bank account each." Not required; a budget category or a tracked line is enough (YNAB, Ramsey says either).
- "Skip small ones." The $200 to $1,000 range is where people get hit (YNAB).
- Typical to forget: the set-aside is real spending in the monthly budget, not leftover money.

## Sections

| # | Section | One idea | Concrete example | Practice question | Facts and source | Words |
|---|---|---|---|---|---|---|
| 1 | Opening | Win statement, 15 min, why it matters, this is lesson 1 | Prod bill: annual domain/SaaS renewal lands in a month that already spends all income, like a surprise deploy bill | none | -- | 200 |
| 2 | What is an irregular expense, and how to find yours | Predictable but not monthly; find them by scanning last year's statements, the calendar, items that wear out | A dev's year: laptop (24 months), domain renewal, annual cloud plan, car insurance twice a year, friend's wedding gift | Multiple choice: which of 4 items is a sinking-fund item vs emergency (equal-length options, correct not first) | USU (finding method); YNAB (definition, true expenses); Ramsey (known vs unknown) | 380 |
| 3 | The formula | set-aside = amount / months until due; step by step; estimate when unsure and adjust | $240 annual SaaS plan due in 8 months is $30/month; $840 insurance per year is $70/month (YNAB) | Compute: $450 laptop-repair buffer due in 9 months | YNAB (formula, $840 example); Ramsey (formula); YNAB (estimate and adjust) | 400 |
| 4 | Run it alongside the monthly budget | Set-asides are lines in the budget; sum them into one "irregular" total; two layers: regular monthly lines and sinking lines; pay yourself the set-aside every month, tracked per item | Table: income $3,000, rent/food/etc $2,400 regular, sinking lines total $300, remaining $300. Analogy: a cron job that pre-pays a future invoice monthly | Question: income $2,800, regular $2,350, sinking total $320; how much is left? (arithmetic then judgment: is it enough?) | Ramsey ("only works if in monthly budget"); YNAB (categories in same account, like any bill); USU (line item) | 400 |
| 5 | Misconceptions | Three warnings: divide-by-12 trap, emergency fund mix-up, "just use the card" | $1,200 premium in 4 months: $100/month gives $400, short $800 (Money Crashers snippet, arithmetic checked); emergency vs known | One quick true/false-and-why per warning folded in as a reveal | Money Crashers (snippet); Ramsey; YNAB | 350 |
| 6 | Worked example | Full pass through the 3 steps (list, compute, add to budget) | Learner persona in programming terms: laptop in 18 months $1,800, domain/hosting $120 in 6 months, holiday gifts $300 in 10 months, car insurance $600 in 4 months; compute each, sum, add to a budget with income | Narrated steps, each labelled step 1/2/3 | YNAB, Ramsey, USU | 450 |
| 7 | Faded practice task | Do it again with steps removed progressively | New list: phone upgrade, annual app-store developer fee, trip, tires; step 1 given, step 2 half, step 3 blank; solution on demand | The task itself, plus "is the plan affordable at income X?" | USU (month-by-month idea optional note: totals per month) | 350 |
| 8 | Summary and go further | 3 to 5 line recap; prompt to explain in own words; primary source YNAB; other sources Ramsey, USU; closing line about questions and the quiz | -- | Own-words prompt | all | 170 |

Total: 200+380+400+400+350+450+350+170 = 2700.

## Notes for the writer
- Figures: one SVG at section 4 (two stacked layers: regular lines and sinking lines summing to income) and optionally one at section 3 (bar climbing to the due date). Keep each under budget words.
- Worked example numbers must be re-checked; the faded task needs different numbers and different items from anything in the later quiz.
- Do not use the lesson practice items as quiz items.
- Community for "Wisdom": a personal-finance subreddit or YNAB community; only link URLs seen in search (none yet seen for communities, so search before linking, or describe by name without a link).
- Money Crashers page returned 403: cite it only via the arithmetic, or leave it out of Go further.
- Skip "is it better to use separate bank accounts" beyond one aside.
