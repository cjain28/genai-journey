import os
import time
from google import genai
from dotenv import load_dotenv
from google.genai import errors, types

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
for attempts in range(1, 4):
        try:
                g = client.models.generate_content(
                        model= "gemini-3.8-flash",
                        contents= "Tell me how API key works in bullet points",
                        config=types.GenerateContentConfig(
                                system_instruction="You are a senior software developer",
                                temperature=1.5,
                        ),
                )
                print(g.text)
                break
        except errors.ServerError as e:
                print(f"Attempt: {attempts}, Failure: {e.code}")
                time.sleep(5)
else:
        print("Attempted last time and failed")