## T19 Chunking
- Split documents into chunks so each embedding covers one idea and retrieval finds the exact paragraph.
- Whole document as one vector is blurry. Tiny chunks lose context. Huge chunks blur the vector and waste the context window.
- Overlap (10 to 20 percent) keeps text cut at an edge whole in the next chunk.
- chunk(text, size, overlap): step = size - overlap, slice text[i:i+size] for i in range(0, len, step).
- Lab: 628 chars, size 200, overlap 40 gives [200, 200, 200, 148]. Tune size on real questions.

## T20 RAG fundamentals
- RAG = open-book exam: fetch the right chunks first, then let the LLM answer from them.
- Index once: load, chunk, embed, store vectors. Query every time: embed question, top-k by cosine, build prompt, LLM answers.
- Prompt rule: "answer only from the context, else say I don't know". It stops guessing and mixing in training data.
- Most RAG failures are retrieval failures. Check the retrieved chunks first. Return sources with answers.
- Lab: rag_mini.py with 8 docs, k=2. EMBED_MODEL (gemini-embedding-001) and CHAT_MODEL are separate. q1 answered, q2 gave "I don't know".
