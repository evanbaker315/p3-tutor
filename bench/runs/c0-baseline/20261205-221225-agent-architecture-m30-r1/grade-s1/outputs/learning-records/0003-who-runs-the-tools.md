# Misconception to work on: the model runs the tools itself (M4), and remembers on its own (M3)

On quiz 0001 (submission s1), Riley answered that the model opens the booking system itself (q2) and that it "runs the 3 tools itself" in one call (q4). Riley also said the model remembers past tool choices across sessions (q6).
Riley does grasp the loop (q1, q3) and that tools are chosen from their descriptions (q6).

**Evidence:** quiz 0001, submission s1, items q2, q4, q6. Item q5 gave the "send the result back" half without the reason.

**Implications:** Before building on context and memory, make the split explicit: the model writes text (a tool request or the final answer), and the program runs tools and makes each model call. Count model calls to link this to cost. Teach that memory between sessions is something the program builds, not something the model has. Submission s2 shows whether this was corrected.
