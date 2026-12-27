import os

from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

chat = client.chats.create(model="gemini-3.5-flash-lite")

print("Chat with Gemini. Type /exit to stop.")

while True:
    message = input("You: ").strip()

    if message == "":
        continue

    if message == "/exit":
        print("Bye!")
        break

    reply = chat.send_message(message)

    print("Gemini:", reply.text)