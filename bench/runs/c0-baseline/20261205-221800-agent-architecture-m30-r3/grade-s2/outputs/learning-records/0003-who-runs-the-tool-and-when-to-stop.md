# Open: Riley still says the model runs the tools (M4), and does not yet expect a stopping condition (M6)

On the repeat of quiz 0001 (submission s2), Riley chose the right option for "what does the model output" (q2) and explained that a tool result goes back in as the next input (q5). But in q4 the reasoning was still "the model runs the tools itself, one per call", and in q3 Riley chose "left to run longer, it will eventually fix the bug". The count of 4 model calls was right.
Riley also chose the tool by its name alone in q6, so the idea that the model relies on the full tool description is not yet firm.

**Evidence:** quiz 0001, submission s2, items q3, q4 and q6. In s1, Riley had also said the model "remembers on its own" from earlier sessions (M3) and that it runs the tools itself (M4). The M3 claim is gone in s2.

**Implications:** Before building on the loop, check M4 again by asking who runs the tool and who pays for each call. Teach stopping conditions (step limit, repeated failure) as part of the loop. When writing tool descriptions, show that the model chooses from the description, not the name.
