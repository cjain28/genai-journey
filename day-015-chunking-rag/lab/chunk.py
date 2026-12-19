def chunk(text, size, overlap):
        step = size - overlap
        return [text[i: i+size] for i in range(0, len(text), step)]

text = ("Retrieval augmented generation, or RAG, lets a language model answer questions using your own documents. "
        "First, the documents are split into small chunks so each piece covers one idea. Each chunk is turned into an embedding, "
        "which is a list of numbers that captures its meaning, and the vectors are stored for later search. "
        "When a user asks a question, the question is embedded too, and the closest chunks are retrieved by cosine similarity. "
        "Those chunks are placed in the prompt, so the model can answer from real facts instead of guessing. "
        "This reduces hallucinations and keeps answers up to date without retraining the model.")

print(len(text))

print([len(c) for c in chunk(text, 200, 40)])

cs = chunk(text, 200, 40)
print(repr(cs[0][-40:]))
print(repr(cs[1][:40]))
print(chunk(text, 200, 0))
