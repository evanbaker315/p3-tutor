# Open misconception: the model runs the tools itself (M4)

In quiz 0001 (s1), Riley picked that the model opens the booking system itself (q2) and said the model "runs the 3 tools itself" in one call (q4).
Riley does know the loop and the stop condition (q1, q3) and that the model picks tools from their descriptions.

**Evidence:** quiz 0001, submission s1, items q2, q4 and q6 (M3 also shown in q6: the model remembers past tool picks across sessions).

**Implications:** Teach that the model only outputs a tool request, the program runs the tool, and each step is a separate model call. This also sets up the context and memory topic, since the model remembers nothing between calls unless the program supplies it.
