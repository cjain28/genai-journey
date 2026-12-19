# Quiz log, Day 016
Note: no opening quiz today (done on Day 015).

## T21 check: 3/3
- Threshold vs prompt only: the guard skips the LLM call, so no cost and no guess. Prompt only always pays and can still hallucinate.
- k=1 is fragile (one wrong top hit, no backup). k=20 adds noise, cost and a long context. Use 3 to 5.
- Number chunks: for citations and so logs show which chunk was used.
- Threshold question: compare best scores of answerable and unanswerable questions, pick in the gap, set by cost of the mistake. Re-tune when anything changes.

## T22 check: 3/3
- Metadata (id, source, page): filtering and citations.
- Dedupe: duplicates waste top-k slots and repeat facts.
- Update rule: changed doc means re-embed its chunks (and delete old ones). Model change means re-embed everything.

## Weak list (back within 3 sessions)
- Temperature 0 behaviour (from Day 015)
- Case clue in NER (from Day 015)
- Threshold compares the BEST score (hits[0][1]), not the weakest hit
- Sets hold only hashable values: use c["text"], not the dict