# Quiz log, Day 015

## Opening quiz: 3/5 (2 partial)
1. Why can the same prompt give different outputs, what does temperature do? PARTIAL
   Model answer: next token is sampled from a probability distribution. Temperature 0 nearly always picks the most likely token (almost repeatable). Higher values let less likely tokens through, so more variety.
2. What does Bag of Words lose? CORRECT
   It loses word order and meaning. "good" and "great" get separate slots, so no shared words means a score near 0.
3. Why does NER care about capitals? PARTIAL
   Capitals are a clue for spotting names. "Cotiviti" is found as an organisation, "cotiviti" is missed. Lowercasing removes the clue.
4. Code reading: sorted by len, reverse=True. CORRECT
   ["ccc", "bb", "a"]
5. Explain embedding to a non-engineer. CORRECT
   Numbers that capture meaning, so similar meanings sit close together. Each model draws its own map, so vectors from two models cannot be compared. Change model, re-embed everything.

## T19 check: 3/3
- One vector for 50 pages is blurry. Chunking lets retrieval find the exact paragraph.
- Overlap saves text cut at chunk edges. Use 10 to 20 percent.
- Too small: no context. Too large: blurry vector and wasted context window.

## T20 check: 3/3
- Phases: index once (load, chunk, embed, store), then query every time (embed question, top-k cosine, prompt, LLM).
- "Answer only from context" stops guesses and lets the model say "I don't know".
- Look at retrieval first: bad chunks in means bad answer out.

## Weak list (back within 3 sessions)
- Temperature 0 behaviour
- Case clue in NER
