
import os
import json
import urllib.request
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL = "gemini-3.5-flash-lite"

if not API_KEY:
    raise ValueError("GEMINI_API_KEY not found.")

url = f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent"

headers = {
    "Content-Type": "application/json",
    "x-goog-api-key": API_KEY
}

body = {
    "contents": [
        {
            "parts": [
                {
                    "text": "Explain what an API is in simple terms."
                }
            ]
        }
    ]
}

data = json.dumps(body).encode("utf-8")

request = urllib.request.Request(
    url,
    data=data,
    headers=headers,
    method="POST"
)

with urllib.request.urlopen(request) as response:
    result = json.loads(response.read().decode("utf-8"))

answer = result["candidates"][0]["content"]["parts"][0]["text"]

print("\nGemini Answer:")
print(answer)

print("\nToken Usage:")
print("Prompt tokens:", result["usageMetadata"]["promptTokenCount"])
print("Response tokens:", result["usageMetadata"]["candidatesTokenCount"])
print("Total tokens:", result["usageMetadata"]["totalTokenCount"])
