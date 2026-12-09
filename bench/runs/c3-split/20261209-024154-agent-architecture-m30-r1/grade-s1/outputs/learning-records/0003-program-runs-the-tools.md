# Open misconception: Riley thinks the model runs the tools itself (M4)

In quiz 0001 s1, Riley answered that the model opens the booking system (q2) and that one model call runs all 3 tools (q4). Riley also believes the model remembers on its own across sessions (M3, q6).
The program runs tools and holds any memory; the model only outputs a tool request, and each step is a separate call.

**Evidence:** quiz 0001, submission s1, items q2, q4, q6.

**Implications:** Teach the program/model split with a concrete trace before moving on to context and memory. Riley does know the loop's shape (q1) and the need for a step limit (q3).
