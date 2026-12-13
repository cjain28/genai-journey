# Day 010 big test, T1 to T10: 11.5/15

Q1. AI vs ML vs DL, one line each.
A: AI is the broad goal of machines doing tasks that need human-like intelligence. ML is AI that learns patterns from data. DL is ML using many-layer neural networks, good for complex tasks.
Mine: partial. Right ideas, but AI was vague.

Q2. One tradeoff of open-source vs closed-source models.
A: Open: downloadable, more control and privacy, but you run and pay for the hardware. Closed: reached through an API, easy and strong, but costs money, locks you in, and sends data out. Closed weights and data stay private.
Mine: partial. I said closed code is open, which is wrong.

Q3. Parts of a well-built prompt.
A: Role, task, context, format, constraints.
Mine: correct.

Q4. Zero-shot vs few-shot. When do you add examples?
A: Zero-shot is instructions only, for simple tasks. Few-shot adds 3 to 5 examples, for tasks where the format or pattern is hard to describe.
Mine: correct.

Q5. What is a role prompt, and why use one?
A: It sets who the model acts as (for example "you are a senior backend engineer"). That shifts tone, depth and vocabulary.
Mine: partial. Good example, but I did not say what it changes.

Q6. Chain of Thought vs Tree of Thought, in one line each.
A: CoT is one straight line of step-by-step reasoning. ToT explores several branches, scores them, and keeps the best.
Mine: partial. CoT is not a loop. The map analogy for ToT was good.

Q7. Why does self-consistency need a higher temperature?
A: Same question many times, take the most common answer. Higher temperature makes the runs take different reasoning paths. If most still agree, the answer is more trustworthy.
Mine: correct.

Q8. ReAct loop parts, and who runs the Action?
A: Thought, Action, Observation, repeat, then Answer. The model writes the Action as text. My code runs it and sends back the Observation.
Mine: correct.

Q9. Streaming vs batch, when each?
A: Streaming for chat screens, words appear as produced. Batch for bulk jobs like labelling 1,000 reviews, cheaper and slower, nobody waits.
Mine: correct.

Q10. Input vs output guardrail, plus two recovery steps when validation fails.
A: Input checks the user's message (length, banned topics, prompt injection). Output checks the reply (valid JSON, allowed values, no private data). Recovery: retry with a limit and backoff, adding the error to the prompt; safe fallback or human handoff.
Mine: correct.

Q11. Two ethical risks of GenAI and one way to reduce each.
A: Confident wrong answers: ground with RAG. Leaking private data: mask it and add guardrails.
Mine: correct.

Q12. What does this print?
groups = {}
for s in ["ab", "cd", "ab"]:
    groups.setdefault(s, []).append(s)
print(groups)
A: {'ab': ['ab', 'ab'], 'cd': ['cd']}
Mine: correct.

Q13. Ticket(label: Literal["A","B"], confidence: float). What happens with Ticket(**{"label": "C", "confidence": 0.5}), and which error?
A: "C" is not allowed, so Pydantic raises ValidationError, which is also a ValueError.
Mine: partial. I said ValueError, the parent type.

Q14. json.loads("not json") raises what, and what is it a subclass of?
A: json.JSONDecodeError, a subclass of ValueError. Valid JSON like '{"a": 1}' raises nothing.
Mine: partial. I gave the parent, not the exact name.

Q15. Explain to a non-engineer: why check what an AI returns before using it?
A: The AI can be wrong while sounding sure. A wrong answer can break the app or mislead a customer, so we check before trusting it.
Mine: partial. Needed the why.

Weak topics: AI/ML/DL wording, open vs closed, CoT vs ToT, exact error type names.