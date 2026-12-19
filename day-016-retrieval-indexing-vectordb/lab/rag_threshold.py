docs = [
    "I do weight training and protein shakes every morning",
    "Best way to cook paneer butter masala at home",
    "Tips to crack a GenAI engineer interview",
    "India won the cricket match by five wickets",
    "How to write a resume for an AI developer role",
    "Easy recipe for crispy dosa batter",
    "A GenAI engineer should know Python, embeddings, RAG and APIs",
    "Most AI developer interviews include a coding round and a system design round",
]

q1 = "What skills does a GenAI engineer need?"
q2 = "Who won the 2018 football world cup?"

import math
import os
from google import genai
from dotenv import load_dotenv

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
EMBED_MODEL = "gemini-embedding-001"   # for embed_content
CHAT_MODEL  = "gemini-3.5-flash-lite"  # for generate_content
d_embed = client.models.embed_content(model=EMBED_MODEL, contents=docs)
d_vecs = [e.values for e in d_embed.embeddings]

def cosine(a, b):
        dot = sum(x*y for x, y in zip(a, b))
        norm = math.sqrt(sum(x * x for x in a)) * math.sqrt(sum(y * y for y in b))
        return dot/norm

def retrieve(question, k=3):
        qe = client.models.embed_content(model=EMBED_MODEL, contents=question)
        q_vecs = qe.embeddings[0].values
        ranked = sorted([(d, cosine(q_vecs, v)) for d, v in zip(docs, d_vecs)], key=lambda p: p[1], reverse=True)[:k]
        return ranked

def answer(question, k=3, min_score=0.6):
        hits = retrieve(question, k)
        print(hits)
        if not hits or hits[0][1] < min_score:
                return "I don't know", []
        context = "\n".join(f"[{i+1}] {c}" for i, (c, s) in enumerate(hits))
        prompt = f"Answer only using this context, Say I dont know if there is no match. Cite sources like [1] \nContext: \n{context} \nQuestion: {question}"
        r = client.models.generate_content(model=CHAT_MODEL, contents=prompt)
        return r.text, hits

print(answer(q1))
print(answer(q2))