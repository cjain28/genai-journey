# Day 020 quiz: 3.5/5
1. T26 embedding model change: correct. Old and new vectors live in different spaces, delete storage and re-index.
2. T26 source_nodes[0]: partial. Prints top chunk score; risky because the list can be empty (IndexError), and a top score does not prove relevance.
3. T24 RRF: partial. Sums 1/(k+rank) across lists, k about 60. Sparse wins on "E4012", dense wins on "money back" vs "refund".
4. T8 ReAct: correct. Reason, act, observe, repeat until a final answer.
5. RAG for non-engineer: partial. Needs a concrete lab example and a clear last line.
Weak: concrete examples, non-engineer explanation, empty-result edge cases.

# T27 check: 2.5/3
1. Rewrite vs better answer prompt: partial. The LLM only sees what retrieval returns.
2. Two-hop question: partial. "Is shipping free for returned items?" = refund sub-question (refunds.txt) + shipping sub-question (shipping.txt), then combine.
3. Keep error codes in rewrite: correct. Codes are exact matches, a rewrite can drop them.

# T28 check: 2/3
1. Cutoff vs "I don't know" prompt: correct. Enforced in code, no LLM call.
2. Cutoff value: partial. About 0.6, between junk 0.55 and real hits 0.67; tune on more questions.
3. Citations: partial. Answer must name its source file; no file that says it means invented.
Weak: cutoff tuning, tying analogies back to the lab.