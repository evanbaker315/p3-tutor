# Open misconception: the model runs the tools itself (M4), and remembers on its own (M3)

In quiz 0001 (s1), Riley believed the model opens the booking system and runs all the tools inside one call (q2, q4), and that it remembers earlier sessions by itself (q6). Riley did get the loop (q1), the stopping condition (q3) and tool choice from descriptions (q6) right.
Not yet shown corrected: the model only outputs a tool request, the program runs the tool and calls the model again, and memory has to be put into the model's input by the program.

**Evidence:** quiz 0001, submission s1, items q2, q4 and q6.

**Implications:** Teach the model/program split with a trace before context and memory. Memory lessons should start by showing that nothing persists between calls unless the program supplies it. Submission s2 may show whether this has changed.
