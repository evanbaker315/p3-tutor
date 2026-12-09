# Plan: O2 lesson (30 min)

Objective: Split take-home pay among needs, wants and savings with the 50/30/20 guideline, and give every dollar a job with a zero-based budget.

## The win
By the end Casey can take a take-home number, split it 50/30/20 as a first draft, then build a zero-based monthly budget where Income - Expenses = 0, with savings paid first and annual bills turned into monthly sinking-fund lines. Mission tie: "a simple plan for my paycheck so I stop running short before payday and start saving on purpose" and "include the bills that do not come every month."

## Learner notes
- Voice: simple English, concrete example first then theory, casual, blunt, short, no filler. Programming/software examples (budget as config/function, sinking fund as a cache/accumulator, zero-based as an assertion that unallocated == 0, savings as a scheduled job/cron not a leftover).
- Spreadsheet-comfortable, not finance-term-comfortable: define each term once (needs, wants, sinking fund, pay yourself first, zero-based).
- Records: 0001 knows take-home pay and fixed vs variable. Warm-up from it.
- Gaps: forgets annual/semiannual bills; savings = leftover.

## Target
30 min x 180 = 5400 visible words. (LESSONS.md says ~150/min; FORMATS fits 2700-6750. Use ~4800-5400; the budgets below sum to 5400.)

## Running example
Casey's invented numbers (label as example, not Casey's real data): take-home $3,200/month. Rent $1,150, utilities+internet $160, phone $45, groceries $350, transport $140, student loan minimum $220, renter's insurance $15, car insurance $660 per 6 months (= $110/month), annual software/Prime/gym-type subscription $144/yr, annual laptop/phone repair or car registration $180/yr, holiday gifts, dining out $250, streaming $40, etc. Compute in plan so the numbers work: 50/30/20 of $3,200 = $1,600 / $960 / $640.
Check: needs listed = 1150+160+45+350+140+220+15+110 = 2,190 (68%): needs exceed 50%, a deliberate lesson that the guideline is a starting point, then adjust (e.g. 65/15/20 or 65/20/15). Lesson writer: verify the arithmetic when drafting.

## Sections

| # | Section | One idea | Concrete example | Practice question | Facts / source | Words |
|---|---|---|---|---|---|---|
| 0 | Opening + warm-up | The win and why; recall take-home and fixed/variable | "Checking balance as a debugger with no logs" | Warm-up 1: gross $52k offer vs what the budget starts from. Warm-up 2: classify car insurance paid every 6 months (fixed? it exposes the gap; answer: fixed amount but irregular timing, teaser) | Record 0001 | 350 |
| 1 | 50/30/20 as a default config | Three buckets of after-tax pay: needs 50, wants 30, savings/debt 20; it is a guideline, starting point | $3,200 take-home to $1,600/$960/$640 | Compute the three buckets for $2,800 take-home (1400/840/560) | Acorns: Warren and Tyagi 2005, after-tax base, buckets | 500 |
| 2 | Needs vs wants test | Need = real consequences for not paying; only the minimum debt payment is a need; the rest of loan payment is savings/debt bucket | Sort: rent, phone plan, streaming, groceries vs restaurant, loan minimum vs extra $100 | MC: which is a need (equal-length options; vary position): e.g. loan minimum, extra loan payment, unlimited cloud-IDE upgrade, takeout | Acorns needs/wants definitions | 500 |
| 3 | When the guideline doesn't fit | Percentages are a starting point; high rent pushes needs above 50 | Casey's needs at 68% so adjust to 65/15/20 rather than give up; keep savings fixed first | Question: needs are 62% of take-home; what to do? (trim wants first, keep savings; wrong: take from savings, abandon budget) | Acorns limitations and alternatives 60/30/10 | 450 |
| 4 | Pay yourself first | Savings is a bill you pay first, not leftover; automate | Treat savings like a scheduled cron job / standing transfer on payday vs "run when idle" that never runs | MC: on payday, which order is right (savings transfer, then bills, then wants) or leftover-style; equal length options | Acorns pay yourself first, automation; Banzai order savings first | 500 |
| 5 | Zero-based budget: every dollar a job | Income - Expenses = 0 means every dollar assigned, not spent or account emptied | Budget as a function with an assertion: unassigned == 0; spreadsheet "Left to assign" cell | Question: Casey assigns all but $85; what is it and what to do (assign it, e.g. to savings goal; not "it's fine, leave it")| Banzai formula, steps, zero does not mean empty account | 550 |
| 6 | Irregular bills via sinking funds | Annual cost / 12 = monthly line; money sits in a "for later" bucket | Car insurance $660 per 6 months = $110/month; $144 yearly subscription = $12; sinking fund as an accumulator/ cache warmed before the deadline; stops "surprised twice" | Compute monthly amount for $840/year insurance ($70) and $2,000 auto repair guess ($167); plus: list 3 annual bills of your own | YNAB sinking fund method; FinancialAha lines in zero-based plan | 600 |
| 7 | Misconceptions | (a) 50/30/20 is a law (b) savings = what is left (c) zero-based means spend it all or empty account (d) a sinking fund is optional spending money / mixing with emergency fund (e) irregular bills are "unexpected" (they are predictable) (f) wants are bad / no fun money | Each: why tempting, one-line counterexample; budget leaves no room for fun so it fails | 2 quick true/false with feedback | Acorns, Banzai, YNAB | 450 |
| 8 | Worked example then faded practice | Full build: $3,200 take-home to 50/30/20 draft, adjust, add sinking funds, assign to zero | Worked: Casey's numbers step by step (steps: 1 take-home, 2 savings first, 3 fixed needs, 4 sinking funds, 5 variable needs, 6 wants, 7 check zero). Faded: new person ("Dev", junior engineer, take-home $3,600, semiannual car insurance $720, annual domain/hosting $120, annual conference or license $240); steps 1-3 given, learner does 4-7; solution on demand | Banzai step order, YNAB division | 1000 |
| 9 | Summary + self-explain + go further + closing | 3-5 lines; prompt: explain zero-based in own words; primary source (Acorns for 50/30/20); other sources; community suggestion (e.g. r/personalfinance, r/budgeting) | Next lesson: emergency fund size and where to keep it | none (prompt) | All | 500 |

Sum: 350+500+500+450+500+550+600+450+1000+500 = 5400.

Misconceptions section (7) budget: 450. Worked example plus faded task (8) budget: 1000.

## Figures (2 to 3, inline SVG)
1. Stacked bar of $3,200 into 50/30/20 draft vs Casey's adjusted split.
2. Sinking fund line: monthly $110 steps rising to $660 on the due month then dropping to 0 (sawtooth) vs the surprise spike.
3. Optional: payday order flow (savings, sinking funds, bills, wants, zero left).

## Notes for the writer
- Do not use the practice questions as quiz items; the quiz will cover e.g. a different take-home number and different annual bills.
- Do not claim 50/30/20 is empirically optimal; Ramsey's 80% claim is unverified, avoid.
- Emergency fund and extra debt payoff are for later lessons; mention only as next steps. Savings bucket here includes the emergency fund start, retirement, and extra debt paydown beyond minimum.
- Cite inline with links to the URLs in sources.md only. Add to RESOURCES.md.
- Meta tags: p3-minutes 30, p3-objective O2. Keep sections short; casual tone; no praise filler.
