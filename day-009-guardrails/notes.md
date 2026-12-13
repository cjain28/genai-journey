Input guardrail: screen the user's message.
Output guardrail: screen the model's reply.
Pydantic = Zod for Python.
On failure: retry with limit, fallback, or human.
Log rejections.

## T10 check questions (2.5/3)

Q1. Difference between an input guardrail and an output guardrail?
A: Input guardrail checks the user's message before the model sees it (too long, banned topics, prompt injection like "ignore your rules"). Output guardrail checks the model's reply (valid JSON, allowed values, no private or banned content).

Q2. In the example, why is the output rejected?
A: Ticket expects confidence as a float, but the raw data had the text "very high". Pydantic cannot turn that into a number, so it raises ValidationError. Using 0.9 fixes it.

Q3. Name two things you can do when validation fails.
A: (1) Retry with a limit, adding the error message to the prompt. (2) Return a safe fallback message or hand off to a human.
Mine: I said "log the error" and "use a fallback". Logging is good but is not a recovery step. Fallback was right.