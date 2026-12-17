# Day 014 Quiz (4.5/5), T16 check (2.5/3), T17 check (2.5/3), T18 check (3/3 after retry)

## Opening quiz
1. Stop words: correct. Removing "not" from "not good" flips the meaning.
2. Mutable default: correct. Default list is created once and shared. Fix: acc=None, then `if acc is None: acc = []`.
3. Output varies: partial. Cause is sampling of the next token. Temperature controls it. Temp 0 is nearly, not perfectly, repeatable.
4. Token: correct. About 4 characters or 3/4 of a word. Billing unit.
5. sorted key=lambda: correct. ["ccc", "bb", "a"].

## T16 check
1. BoW loses word order and meaning: partial (defined BoW, did not say what it loses).
2. TF-IDF: correct. Words in every document get weight near 0.
3. good vs great: correct. Separate slots, no meaning.

## T17 check
1. POS vs NER: correct. POS tags every word, NER only real-world things.
2. GPE: correct. Country, city or state. "Apple" is tricky: fruit, company or phone, needs context.
3. Why not lowercase: partial. NER uses capital letters as a clue. Proven by Cotiviti (found) vs cotiviti (missed).

## T18 check
1. Embeddings vs BoW on gym vs lifting: partial. Embeddings place similar meaning close (0.77), BoW shared no words (near 0).
2. Two different models: partial, then correct after retry. Different maps, possibly different lengths, so re-embed all if the model changes.
3. Embed once and store: correct. Costs money and time. Only the query is embedded at search time.

## Labs
- bow.py: cosine 0.158. ner.py: case matters. embed.py: 3 vectors x 3072. rank.py: top 2 correct, last place guess wrong.

Weak topics: why outputs vary, what BoW loses, why case matters for NER, why embeddings beat BoW.