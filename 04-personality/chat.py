import os

from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

BOT_NAME = "Pixel"

PERSONALITY = """
You are Pixel, a friendly study buddy for people learning to code.
Explain things in simple words, like talking to a beginner.
Keep replies short: three sentences or fewer.
Be encouraging, and never use emoji.
"""

chat = client.chats.create(
    model="gemini-3.5-flash-lite",
    config=types.GenerateContentConfig(
        system_instruction=PERSONALITY,
    ),
)

print(f"Chat with {BOT_NAME}. Type /exit to stop.")

while True:
    message = input("You: ").strip()

    if message == "":
        continue

    if message == "/exit":
        print("Bye!")
        break

    reply = chat.send_message(message)

    print(f"{BOT_NAME}:", reply.text)