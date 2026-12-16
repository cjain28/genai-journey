cases = [
        ("You Won a Iphone, Click Here", "Scam"),
        ("I am coming home", "Safe"),
        ("We are going to Gym", "Safe"),
        ("Get 1lakh in 5 minutes with this link", "Scam"),
        ("Love me like you do", "Safe"),
        ("Learn AI in 10 mins, Earn Extra", "Scam"),
        ("Click now! Click now! Open now!", "Scam"),
        ("I am an assistant bot, dont reply", "Safe")
]

import os
import random
import time
from google import genai
from google.genai import types, errors
from dotenv import load_dotenv

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def ask(text, temp):
        r = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=f"Classify scam or safe. Reply in one word only. \n\n{text}",
                config=types.GenerateContentConfig(temperature=temp),
        )
        return r.text.strip().lower()

def backoff(fn, retries=6):
        for i in range(retries):
                try:
                        return fn()
                except errors.ServerError as e:
                        print("try", i, "->", e)
                        time.sleep(2 ** i + random.random())
        raise RuntimeError("gave up")

def score(temp):
        correct = 0
        for text, expected in cases:
                answer = backoff(lambda: ask(text, temp))
                if expected.lower() in answer:
                        correct += 1
        return correct/len(cases)

for t in (0, 1.5):
        print("temp", t, "score", score(t))
                
print(ask("Click now! Click now!", 0))