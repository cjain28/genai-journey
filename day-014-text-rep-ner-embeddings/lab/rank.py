docs = [
    "I do weight training and protein shakes every morning",
    "Best way to cook paneer butter masala at home",
    "Tips to crack a GenAI engineer interview",
    "India won the cricket match by five wickets",
    "How to write a resume for an AI developer role",
    "Easy recipe for crispy dosa batter",
]
query = "How do I prepare for an AI job?"

import os
import math
from google import genai
from dotenv import load_dotenv

load_dotenv()
client = genai.Client(api_key = os.getenv("GEMINI_API_KEY"))
MODEL = "gemini-embedding-001"

res = client.models.embed_content(model = MODEL, contents = docs)
vecs = [e.values for e in res.embeddings]

def cosine(a, b):
        dot = sum(x*y for x,y in zip(a, b))
        norm = math.sqrt(sum(x*x for x in a)) * math.sqrt(sum(y*y for y in b))
        return dot/norm

def retrieve():
        q = client.models.embed_content(model = MODEL, contents=query)
        vecsq = q.embeddings[0].values
        return sorted([(d, cosine(vecsq, v)) for d, v in zip(docs, vecs)], key = lambda p: p[1], reverse = True)

print(retrieve())