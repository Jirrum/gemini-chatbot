import os

from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

print("Chat with Gemini. Type /exit to stop.")

while True:
    message = input("You: ").strip()

    if message == "":
        continue

    if message == "/exit":
        print("Bye!")
        break

    reply = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=message,
    )

    print("Gemini:", reply.text)