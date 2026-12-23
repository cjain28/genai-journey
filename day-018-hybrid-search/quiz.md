# Day 018 quiz: 4/5
1. T23 same embedding model for index and query: partial. Each model has its own vector space, so numbers from two models cannot be compared. FAISS returns ids only, so keep your own id-to-text map.
2. T23 L2 vs cosine: correct. L2 smaller = closer, cosine larger = closer.
3. T8 ReAct: correct. Reason = decide the next step, Act = call a tool, Observe = feed the result back into the loop.
4. Code: correct. Prints {'a': 2, 'b': 1}. get(w, 0) returns 0 for a missing key; then +1 is stored.
5. Explain RAG to a non-engineer: partial. Missing the why: the model searches documents by meaning first, then answers only from those passages, so it makes things up less.
Weak: RAG for non-engineers, ReAct loop, RRF.