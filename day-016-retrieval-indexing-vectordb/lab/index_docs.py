chunks = [
    {"id": "fitness.txt-0", "text": "I do weight training and protein shakes every morning", "source": "fitness.txt", "page": 1},
    {"id": "food.txt-0", "text": "Best way to cook paneer butter masala at home", "source": "food.txt", "page": 1},
    {"id": "career.txt-0", "text": "Tips to crack a GenAI engineer interview", "source": "career.txt", "page": 1},
    {"id": "fitness.txt-1", "text": "India won the cricket match by five wickets", "source": "fitness.txt", "page": 2},
    {"id": "career.txt-1", "text": "How to write a resume for an AI developer role", "source": "career.txt", "page": 2},
    {"id": "food.txt-1", "text": "Easy recipe for crispy dosa batter", "source": "food.txt", "page": 2},
    {"id": "career.txt-2", "text": "A GenAI engineer should know Python, embeddings, RAG and APIs", "source": "career.txt", "page": 3},
    {"id": "career.txt-3", "text": "Tips to crack a GenAI engineer interview", "source": "career.txt", "page": 3},  # duplicate of career.txt-0
]
q1 = "What skills does a GenAI engineer need?"

import os
import math
from google import genai
from dotenv import load_dotenv

load_dotenv()
client = genai.Client(api_key = os.getenv("GEMINI_API_KEY"))
EMBED_MODEL = "gemini-embedding-001"   # for embed_content
CHAT_MODEL  = "gemini-3.5-flash-lite"  # for generate_content

def cosine(a, b):
        dot = sum(x * y for x, y in zip(a, b))
        norm = math.sqrt(sum(x*x for x in a)) * math.sqrt(sum(y*y for y in b))
        return dot/norm

def dedup(chunks):
        unique = []
        seen = set()
        for c in chunks:
                if c["text"] in seen:
                        continue
                unique.append(c)
                seen.add(c["text"])
        return unique

unique = dedup(chunks)
d_embed = client.models.embed_content(model=EMBED_MODEL, contents=[c["text"] for c in unique])
d_vecs = [e.values for e in d_embed.embeddings]
if len(unique) != len(d_vecs): 
        raise ValueError("count mismatch")

def retrieve(question, k=3, source_filter=None):
        q_embed = client.models.embed_content(model=EMBED_MODEL, contents=question)
        q_vecs = q_embed.embeddings[0].values
        return sorted([(c, cosine(q_vecs, v)) for c, v in zip(unique, d_vecs) if source_filter is None or c["source"] == source_filter], key=lambda p:p[1], reverse=True)[:k]

def answer(question, k=3, min_score=0.6, source_filter=None):
        hits = retrieve(question, k, source_filter)
        if not hits or hits[0][1] < min_score:
                return "I don't know", []
        context = f"\n".join(f"[{i+1}] {c['text']} (source: {c['source']}, page {c['page']})" for i, (c, s) in enumerate(hits))
        prompt = f"Answer only using this context, Say I don't know if there is no match. Cite Sources like [1] \nContext:\n{context}\nQuestion: {question}"
        r = client.models.generate_content(model=CHAT_MODEL, contents=prompt)
        return r.text, hits

print(len(chunks), len(unique))              # expect 8 7
for c, s in retrieve(q1, 3):                  # define q1 = "What skills does a GenAI engineer need?"
    print(c["source"], c["page"], round(s, 2))
for c, s in retrieve(q1, 3, "food.txt"):
    print(c["source"], c["page"], round(s, 2))
print(answer(q1, source_filter="career.txt"))
print(answer(q1, source_filter="food.txt"))   # expect "I don't know"