import os
import time
from dotenv import load_dotenv
from google import genai
from google.genai import errors

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
for attempt in range(1, 4):
        try:
                g = client.models.generate_content(
                        model="gemini-3.8-flash",
                        contents="say hello in 5 words.",
                )
                print("Gemini:", g.text)
                break
        except errors.ServerError as e:
                print(f"Attempt: {attempt} failed: {e.code}")
                time.sleep(2)
        else:
                print("Gave up after 3 tries")