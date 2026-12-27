import os
import sys

from dotenv import load_dotenv
from google import genai
from google.genai import errors, types

from bot import BOT_NAME, PERSONALITY

load_dotenv()

api_key = os.environ.get("GEMINI_API_KEY")

if not api_key:
    sys.exit("No API key found. Copy .env.example to .env and put your key in it.")

client = genai.Client(api_key=api_key)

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


def explain(error):
    if "API key" in str(error):
        return "Gemini didn't accept the API key. Check the key in your .env file."
    if error.code == 429:
        return "Too many messages for now. Wait a minute, then try again."
    if error.code == 404:
        return "Gemini couldn't find the model. Check the model name in chat.py."
    if error.code >= 500:
        return "Gemini is having trouble right now. Try again in a moment."
    return f"Something went wrong with Gemini (error {error.code}). Try again."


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

    try:
        reply = chat.send_message(message)
    except errors.APIError as error:
        print(f"{BOT_NAME}: {explain(error)}")
        continue
    except Exception as error:
        print(f"{BOT_NAME}: I couldn't reach Gemini. Check your internet connection. ({type(error).__name__})")
        continue

    print(f"{BOT_NAME}:", reply.text)