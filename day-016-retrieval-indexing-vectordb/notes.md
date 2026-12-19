## T21 Retrieval + generation
- Top-k balances missing the answer against noise and cost. Start at 3 to 5.
- Threshold on the best cosine score (hits[0][1]): below it, skip the LLM and say I don't know.
- Pick the threshold from data: best scores of answerable vs unanswerable questions, then choose in the gap. Re-tune if model, chunking or docs change.
- Number chunks in the prompt so the model can cite them and the logs show which chunk was used.
- Lab: q1 best 0.88 answered with [1], q2 best 0.53 gave I don't know, no LLM call.

## T22 Data handling and indexing
- Pipeline: load, clean, chunk, add metadata, embed, store vectors next to the chunk dict.
- Chunk dict: id, text, source, page. Metadata gives filtering and citations.
- Dedupe on c["text"] with a set (dicts cannot go in a set). Duplicates waste top-k slots.
- Document changed: re-embed only its chunks (stable id or content hash). Model changed: re-embed everything.
- Lab: 8 chunks, 7 after dedupe. source_filter="food.txt" dropped q1 scores to 0.44.
- Filter in the comprehension: [... for c, v in zip(unique, d_vecs) if source_filter is None or c["source"] == source_filter]