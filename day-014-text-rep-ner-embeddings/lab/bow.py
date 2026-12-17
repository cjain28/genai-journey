sentences = [
        ("My name is Chirag"), ("I am an IT engineer"), ("I like muscle building"), ("I need to get a job in genai")
]

from collections import Counter
import math

vocab = sorted({w for d in sentences for w in d.lower().split()})
vecs = [[Counter(d.lower().split())[w] for w in vocab] for d in sentences]
a = vecs[1]
b = vecs[3]
def cosine(a, b):
        dot = sum(x*y for x, y in zip(a, b))
        norm = math.sqrt(sum(x*x for x in a)) * math.sqrt(sum(y*y for y in b))
        return dot/norm

print(cosine(a, b))