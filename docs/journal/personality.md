# Personality

Until now, my bot answered like plain Gemini. In this lesson I gave it a name, Pixel, and a way of talking, with a **system instruction**: a message Gemini reads before the conversation starts. It never shows in the chat, but Gemini follows it in every reply.

## What I did

### The lesson folder

```bash
mkdir 04-personality
cp 03-memory/chat.py 04-personality/chat.py
```

I started from lesson 3's program, so Pixel keeps the memory.

### The program

This is the whole of `04-personality/chat.py` after my changes:

```python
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
```

**A new import:**

- `from google.genai import types` loads `types`, the part of the library that holds settings objects, like the config below.

**The bot's name and personality:**

- `BOT_NAME = "Pixel"` keeps the name in one place. Writing a name in CAPITALS is a Python habit for values that are set once and never change.
- `PERSONALITY = """..."""` is a **multi-line string**: text between three quotes can span several lines. Normal quotes `"..."` must stay on one line.
- Each line of `PERSONALITY` is one rule for Gemini: who it is, how to explain, how long to reply, and how to sound.

**Giving the personality to the chat:**

- `config=types.GenerateContentConfig(...)` adds extra settings to the chat.
- `system_instruction=PERSONALITY` gives Gemini the personality before the conversation starts. It's set once, when the chat is created, and applies to every reply.

**Showing the name:**

- `f"Chat with {BOT_NAME}. Type /exit to stop."` is an **f-string**. The `f` before the quotes lets me put a variable inside `{ }`, and Python replaces it with its value, so this prints `Chat with Pixel. Type /exit to stop.`
- `print(f"{BOT_NAME}:", reply.text)` puts `Pixel:` before each reply, instead of `Gemini:`.

### Writing the rules

The name and rules are mine to choose. To make a different bot, I change `BOT_NAME` and the name in `PERSONALITY` together, so they match, and rewrite the rules.

### Running it

With `(.venv)` showing in the terminal, from the `gemini-chatbot` folder:

```bash
python 04-personality/chat.py
```

## How I checked

I asked two questions, then typed `/exit`:

![The terminal showing Pixel introducing itself as a friendly study buddy, then explaining an API in three sentences with no emoji](images/personality-pixel-chat.png)

- `Who are you?`: *"I am Pixel, your friendly study buddy for learning how to code…"* It used its new name.
- `What is an API?`: it explained in simple words and ended with encouragement.

Each rule shows in the replies:

| Rule | What I saw |
| --- | --- |
| You are Pixel, a study buddy | It introduced itself as Pixel, my study buddy |
| Simple words for beginners | It explained an API with everyday words |
| Three sentences or fewer | Both replies had three sentences |
| Encouraging | "You are doing awesome by asking such a great question!" |
| Never use emoji | No emoji in either reply |

## The commands on this page

| Command | What it does |
| --- | --- |
| `mkdir 04-personality` | Creates the folder for this lesson |
| `cp 03-memory/chat.py 04-personality/chat.py` | Copies lesson 3's program into the new folder |
| `python 04-personality/chat.py` | Runs Pixel. Type `/exit` to stop |
