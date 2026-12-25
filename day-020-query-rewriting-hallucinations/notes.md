# Day 020: T27 query rewriting, T28 reducing hallucinations

## T27 Query rewriting and multi-hop
- Rewrite vague or chatty questions into one clear search query before retrieval. The LLM only sees what retrieval returns.
- Decompose multi-hop questions into sub-questions, answer each, combine. Example: "Is shipping free for returned items?" = refunds.txt + shipping.txt.
- Multi-query: several paraphrases, merge results with RRF.
- Rewrite prompt must say "keep codes and numbers unchanged", but a bare code can still score low in dense search (E4012 fell below 0.6).

## T28 Reducing hallucinations
- Grounding prompt: answer only from context, else say you do not know.
- Score cutoff (SimilarityPostprocessor): enforced in code, no LLM call when nothing passes.
- Cutoff 0.6 sat between junk (0.55) and real hits (0.64 to 0.72); the gap is thin, tune on more questions and retune if the embedding model changes.
- Citations: print source file and score, check the file really says it.
- Always handle empty source_nodes (no IndexError).

## Lab: rag_safe.py
rewrite -> cutoff engine -> sources + scores -> "I do not know" when empty. Gift cards correctly returned no answer.