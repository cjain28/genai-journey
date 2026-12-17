# Day 014: T16 Text representation, T17 NER and POS, T18 Embeddings

## T16
- Bag of words: one slot per vocab word, filled with counts. Loses order and meaning.
- TF-IDF: count x rarity. IDF ~ log(N / docs containing word), so "the" gets about 0.
- Vectors are sparse (mostly zeros). "good" vs "great" look unrelated. Embeddings fix this.
- Cosine similarity = dot(a, b) / (norm(a) * norm(b)). 1 = same direction, 0 = unrelated.
- Lab: BoW on 4 sentences, cosine(s1, s3) = 0.158, only "I" is shared.
- BoW only scores shared words: "I like muscle building" vs "I enjoy lifting" look unrelated.

## T17
- POS tags every word by grammar (noun, verb). NER finds only real-world things (ORG, GPE, DATE, PERSON).
- GPE = country, city or state. "Apple" is ambiguous (fruit, company, phone): context decides.
- Capital letters are a strong NER clue: "Cotiviti" found as ORG, "cotiviti" missed. Do not lowercase before NER.
- The small English spaCy model does not know Hinglish: "Aaj" was wrongly tagged PERSON.
- nlp() takes one string, not a list. Loop, or use nlp.pipe(list).
- Date format 27/11/2026 was found as DATE.

## T18
- Embedding = text to a vector (gemini-embedding-001 gives 3072 numbers). Similar meaning = close pins on a map.
- Semantic search: embed docs once and store, embed the query, rank docs by cosine.
- gym vs lifting scored 0.77 with embeddings, near 0 with BoW.
- Never mix vectors from different models (different maps, maybe different lengths). If the model changes, re-embed everything.
- Scores rarely fall near 0: compare ranks and gaps, not fixed thresholds like "0.7 means similar".
- Lab: 6 docs, query "How do I prepare for an AI job?". Top 2: resume (0.74), interview (0.72). Last: cricket (0.45). No shared keywords, still found.
- Cost: embedding costs money and time, so embed docs once, store vectors (T23 vector DBs).

## Python
- Mutable default arg: use None, then create the list inside.
- sorted(items, key=lambda p: p[1], reverse=True): sort pairs by score, keep the document with it.
- zip(docs, vecs) pairs each document with its vector.

## Cheat sheet
1. BoW = counts, no order or meaning. TF-IDF downweights common words.
2. POS = grammar for every word. NER = real-world entities only.
3. Embedding = meaning as a vector. Cosine measures closeness.
4. Same model for docs and query. Embed docs once.
5. Rank by relative score.