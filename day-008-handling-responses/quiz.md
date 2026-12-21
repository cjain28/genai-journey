# Quiz log, Day 008 (T8) | 3.5/5
- CoT definition and use: correct. Step-by-step reasoning helps when each step feeds the next.
- ToT vs CoT: correct. ToT explores several paths and picks the best one.
- ReAct: partial. Reason decides the next step, Act calls a tool, Observe feeds the result back, in a loop. Usually one agent with tools.
- Self-consistency: partial. Ask several times and take the most common answer. Cost: N model calls, so more tokens, money and latency.
- Non-engineer explanation: correct. Step-by-step guidance keeps the model from getting lost (biscuit-shop analogy).
Weak: ReAct loop, self-consistency cost