import os

from dotenv import load_dotenv
from google import genai
from google.genai import types

from bot import BOT_NAME, PERSONALITY

load_dotenv()

client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

HELP = """Commands:
  /help   show this list
  /reset  start a new conversation
  /exit   stop the chat"""


def new_chat():
    return client.chats.create(
        model="gemini-3.5-flash-lite",
        config=types.GenerateContentConfig(
            system_instruction=PERSONALITY,
        ),
    )


chat = new_chat()

print(f"Chat with {BOT_NAME}. Type /help for commands.")

while True:
    message = input("You: ").strip()

    if message == "":
        continue

    if message == "/exit":
        print(f"{BOT_NAME}: Bye!")
        break

    if message == "/help":
        print(HELP)
        continue

    if message == "/reset":
        chat = new_chat()
        print(f"{BOT_NAME}: Fresh start! What's on your mind?")
        continue

    if message.startswith("/"):
        print(f"Unknown command: {message}. Type /help for commands.")
        continue

    reply = chat.send_message(message)

    print(f"{BOT_NAME}:", reply.text)