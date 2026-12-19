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
client = genai.Client(api_key = os.getenv("GEMINI_API_KEY"))
EMBED_MODEL = "gemini-embedding-001"   # for embed_content
CHAT_MODEL  = "gemini-3.5-flash-lite"  # for generate_content

dEmbedded = client.models.embed_content(model=EMBED_MODEL, contents=docs)
vecs = [e.values for e in dEmbedded.embeddings]

def cosine(a, b):
        dot = sum(x * y for x, y in zip(a, b))
        norm = math.sqrt(sum(x * x for x in a)) * math.sqrt(sum(y * y for y in b))
        return dot/norm

def retrieve(question, k=2):
        qE1 = client.models.embed_content(model=EMBED_MODEL, contents=question)
        qE2 = client.models.embed_content(model=EMBED_MODEL, contents=question)
        vecq = qE1.embeddings[0].values
        ranked = sorted([(d, cosine(vecq, v)) for d, v in zip(docs, vecs)], key= lambda p: p[1], reverse=True)[:k]
        return [d for d,s in ranked]

def ask(question):
        top=retrieve(question)
        context="\n".join(top)
        prompt = f"Answer using only the context. If the answer is not there, say I don't know. \nContext: {context}\nQuestion: {question}"
        r = client.models.generate_content(model=CHAT_MODEL, contents=prompt)
        return r.text

print(ask(q1))
print(ask(q2))
print(retrieve(q1))