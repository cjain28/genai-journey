import math
import os
from google import genai
from dotenv import load_dotenv

load_dotenv()
client = genai.Client(api_key = os.getenv("GEMINI_API_KEY"))
MODEL = "gemini-embedding-001"

texts = ["I like muscle building", "I enjoy lifting weights", "I need a job in genai"]
res = client.models.embed_content(model=MODEL, contents=texts)
vecs = [e.values for e in res.embeddings]

print(len(vecs), len(vecs[0]))

def cosine(a, b):
        dot = sum(x*y for x, y in zip(a, b))
        norm = math.sqrt(sum(x*x for x in a)) * math.sqrt(sum(y*y for y in b))
        return dot/norm

print("Gym vs Lifting:", cosine(vecs[0], vecs[1]))
print("Gym vs Job:", cosine(vecs[0], vecs[2]))