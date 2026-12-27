# Commands

In this lesson Pixel gets three commands, and its name and personality move into their own file.

| Command | What it does |
| --- | --- |
| `/help` | Lists the commands |
| `/reset` | Forgets the conversation and starts fresh |
| `/exit` | Stops the chat |

## What I did

### The lesson folder

```bash
mkdir 05-commands
cp 04-personality/chat.py 05-commands/chat.py
touch 05-commands/bot.py
```

This lesson has two files:

- `bot.py` holds **who the bot is**: its name and personality.
- `chat.py` holds **how the chat works**: the loop, the commands and talking to Gemini.

To make a different bot, I only edit `bot.py`.

### The bot file

I typed this into `05-commands/bot.py`:

```python
BOT_NAME = "Pixel"

PERSONALITY = """
You are Pixel, a friendly study buddy for people learning to code.
Explain things in simple words, like talking to a beginner.
Keep replies short: three sentences or fewer.
Be encouraging, and never use emoji.
"""
```

It's the same name and personality as in [Personality](personality.md), moved out of `chat.py`.

### The program

This is the whole of `05-commands/chat.py`:

```python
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
```

**Loading the bot file:**

- `from bot import BOT_NAME, PERSONALITY` loads the two values from `bot.py`. Python looks for `bot.py` in the same folder as the program it's running, so the two files must stay together.

**The help text:**

- `HELP = """..."""` is a multi-line string. The spaces inside it are kept, so the commands and their descriptions line up when printed.

**A function for new chats:**

- `def new_chat():` creates a **function**: a named block of code I can run whenever I need it. `def` means "define".
- `return ...` is what the function gives back: here, a new, empty chat with Pixel's personality.
- `chat = new_chat()` runs the function. The `()` after the name is what runs it.

Two places need a new chat: the start of the program and `/reset`. With a function, the chat setup is written once and used in both places. The two empty lines before and after `def` are a Python style habit, not a rule.

**The commands:**

- `/exit` prints `Pixel: Bye!` and leaves the loop with `break`.
- `/help` prints the help text.
- `/reset` replaces the chat with a new, empty one. The old chat, with its history, is thrown away, so Pixel forgets the conversation.
- `message.startswith("/")` is true for any other message that starts with `/`, like a typo such as `/hepl`. It prints a hint instead of sending it to Gemini.
- Each command ends with `continue`, which goes back to `You:` without sending the command to Gemini.

### The order of the checks

Python checks the `if` lines from top to bottom, and the first match wins:

```mermaid
flowchart TD
    A[/"You: type a message"/] --> B{"Empty?"}
    B -- yes --> B1["Back to You:"]
    B -- no --> C{"/exit?"}
    C -- yes --> C1["Print Bye! and end"]
    C -- no --> E{"/help?"}
    E -- yes --> E1["Print the commands,<br>then back to You:"]
    E -- no --> G{"/reset?"}
    G -- yes --> G1["Start a new, empty chat,<br>then back to You:"]
    G -- no --> I{"Starts with /?"}
    I -- yes --> I1["Print: Unknown command,<br>then back to You:"]
    I -- no --> K["Send to Gemini, print the reply,<br>then back to You:"]
```

Every box except `/exit` ends with "back to You:": that's the loop starting its next round.

The real commands are checked **before** `startswith("/")`. If that check came first, `/help`, `/reset` and `/exit` would all count as unknown commands, because they start with `/` too.

### Running it

With `(.venv)` showing in the terminal, from the `gemini-chatbot` folder:

```bash
python 05-commands/chat.py
```

A `__pycache__` folder appears inside `05-commands` after the first run. Python creates it when one file imports another, to load it faster next time. The `.gitignore` from [Setting up the virtual environment](setting-up-the-virtual-environment.md) already ignores it, so Git doesn't save it.

## How I checked

I tried every command, and used my name to test `/reset`:

1. `/help`
2. `Hi, my name is Jirrum`
3. `What is my name?`
4. `/reset`
5. `What is my name?`
6. `/oops`
7. `/exit`

![The terminal showing the help list, Pixel remembering the name, forgetting it after /reset, the unknown command message for /oops, and Bye! after /exit](images/commands-help-reset.png)

| I typed | What happened |
| --- | --- |
| `/help` | It printed the three commands, lined up |
| `What is my name?` (before `/reset`) | *"Your name is Jirrum! You just told me when you introduced yourself a moment ago."* |
| `/reset` | *"Fresh start! What's on your mind?"* |
| `What is my name?` (after `/reset`) | *"I do not know your name yet, since we just met!…"* |
| `/oops` | *"Unknown command: /oops. Type /help for commands."* It wasn't sent to Gemini |
| `/exit` | *"Pixel: Bye!"* and the program ended |

Pixel still followed its personality after `/reset`, because `new_chat()` gives every new chat the same system instruction.

## The commands on this page

| Command | What it does |
| --- | --- |
| `mkdir 05-commands` | Creates the folder for this lesson |
| `cp 04-personality/chat.py 05-commands/chat.py` | Copies lesson 4's program into the new folder |
| `touch 05-commands/bot.py` | Creates the file for the bot's name and personality |
| `python 05-commands/chat.py` | Runs Pixel. Type `/help` to see the chat commands |
