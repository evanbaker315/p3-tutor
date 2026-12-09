# Open: agents need a stopping condition, and the program (not the model) runs tools

In the quiz 0001 retake (s2), Riley chose "left to run longer, it will eventually fix the bug" (M6) and explained a correct count of 4 model calls with "the model can only run one tool itself" (M4).
Riley does understand that tool results feed back as the next input, and that the model outputs a tool request, but still blurs who runs the tool.

**Evidence:** quiz 0001, submission s2, items q3, q4, q2, q5.

**Implications:** Revisit the split between model (requests) and program (runs, loops, stops). Include a step limit when building anything agentic. Tool descriptions (not just names) are the next gap, from q6.
