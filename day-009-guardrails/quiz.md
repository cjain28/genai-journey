# Day 009 quiz: 2.5/5

Q1 (conceptual). Why does self-consistency need a higher temperature to work?
A: You ask the same question several times and take the most common final answer. At low temperature every run is the same, so voting adds nothing. A higher temperature makes the runs take different reasoning paths. If most still agree, the answer is more trustworthy.
Mine: partial. High temperature gives variety, and the voting gives soundness.

Q2 (conceptual). In ReAct, what are the parts of the loop, and who runs the Action?
A: Thought, Action, Observation, repeat, then Answer. The model only writes the Action as text. My code runs it and sends the result back as the Observation.
Mine: partial. I forgot that the code runs the Action.

Q3 (conceptual). When do you pick streaming, and when batch?
A: Streaming for chat screens, where users see words as they are produced. Batch for bulk jobs like labelling 1,000 reviews. It is cheaper and slower, and nobody waits.
Mine: correct, but I wrongly said the user waits in batch.

Q4 (code-reading). What does this print?
groups = {}
for s in ["ab", "cd", "ab"]:
    groups.setdefault(s, []).append(s)
print(groups)
A: {'ab': ['ab', 'ab'], 'cd': ['cd']}
setdefault(s, []) inserts [] if key s is missing and returns the list under s. .append(s) adds to that list.
Mine: partial. The s goes into the list under key s, not into groups.

Q5 (explain to a non-engineer). Why check what an AI returns before using it?
A: The AI can be wrong while sounding sure, so the app checks first.
Mine: correct.

Weak: self-consistency temperature (3rd time), setdefault, who runs the ReAct Action.