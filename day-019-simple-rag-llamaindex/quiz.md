# Day 019 quiz: 3.5/5
1. T24 sparse vs dense example: partial. Sparse wins on a code like E4012, dense wins on "money back" vs "refund". Give concrete examples.
2. T25 CLIP: partial. Joint space trained on text-image pairs; unrelated models have separate spaces so vectors cannot be compared.
3. T8 self-consistency: correct. Run several reasoning paths, take the most common answer. Cost: N times the tokens and latency.
4. T19 chunking: correct. Too big dilutes meaning and costs tokens, too small loses context. 300-800 tokens, 10-20% overlap.
5. RAG for non-engineer: partial. Order: index first, then embed the question. Answers only from retrieved passages, so less invention.
Weak: RAG for non-engineers, chunk vs word, concrete examples.