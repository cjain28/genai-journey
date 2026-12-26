# Day 021 quiz: 3.5/5
1. T28 cutoff 0.6: mostly correct. Junk about 0.55, real hits 0.64-0.72, thin gap; rewrite changes can push a real hit under it (E4012).
2. T27 moves: partial. Rewrite, decompose, multi-query (3 paraphrases merged with RRF).
3. T26 top_k=2: partial. Up to 2 chunks; one passing chunk is still used for the answer; "I do not know" only when zero pass.
4. T24 sparse vs dense: correct. Sparse on E4012, dense on "money back" vs "refund".
5. Hallucination for shop owner: partial. Add lab example (made-up gift-card policy).
Weak: top_k vs cutoff behaviour, lab-specific examples.