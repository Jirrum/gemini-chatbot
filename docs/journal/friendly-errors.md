# Friendly errors

Until now, when something went wrong, Pixel crashed with a long red error. In this lesson, it prints a short, clear message instead, and keeps chatting when it can.

| Problem | What Pixel does |
| --- | --- |
| No key in `.env` | Stops at the start and explains how to add the key |
| Wrong key | Says the key wasn't accepted |
| No internet | Asks me to check my connection |
| Too many messages (error 429) | Asks me to wait a minute |
| Model not found (error 404) | Asks me to check the model name |
| Google's servers having trouble (error 500 or higher) | Asks me to try again in a moment |

## What I did

### The lesson folder

```bash
mkdir 06-friendly-errors
cp 05-commands/bot.py 05-commands/chat.py 06-friendly-errors/
```

`cp` can copy several files at once: list them all, with the folder they go into last. The `/` at the end shows it's a folder. `bot.py` stays the same as in [Commands](commands.md).

### The program

This is the whole of `06-friendly-errors/chat.py`:

```python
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
```

**New imports:**

- `import sys` loads `sys`, a part of Python that can stop the program with a message.
- `from google.genai import errors, types` now loads `errors` too: the error types the Gemini library uses.

**Checking the key before starting:**

- `os.environ.get("GEMINI_API_KEY")` gets the key, like before. The difference: when the key is missing, `.get` gives back `None` (nothing) instead of crashing with a `KeyError`.
- `if not api_key:` is true when the key is missing or empty.
- `sys.exit("...")` prints the message and stops the program. Without a key, nothing else can work, so there's no point in starting the chat.

**Turning an error into a sentence:**

- `def explain(error):` is a function that takes an error and gives back a plain sentence about it.
- `error.code` is the error's number: 404 means "not found", 429 means "too many requests", and 500 or higher means a problem on Google's side.
- `"API key" in str(error)` checks whether the error's text mentions the key. `str(error)` turns the error into text, and `in` checks whether one piece of text is inside another. Google returns a wrong key as error 400, a number it also uses for other problems, so the text is the reliable sign.
- The last `return` covers any other error, and shows its number to help find the cause.

**Catching errors when sending a message:**

- `try:` runs the code under it. If that code raises an error, Python jumps to the matching `except` instead of crashing.
- `except errors.APIError as error:` catches errors that came **back from Google**, like a wrong key or too many messages, and names the error `error`.
- `except Exception as error:` catches any other error. Here that's almost always no connection: the message never reached Google. `type(error).__name__` adds the error's name, like `ConnectError`, as a clue.
- Each `except` ends with `continue`, which goes back to `You:` so I can try again.

The order of the `except` lines matters, like the `if` lines in [Commands](commands.md). `Exception` matches every error, so it has to come last. If it came first, the friendly messages from `explain` would never show.

A message that fails isn't saved in the chat's history, so trying again doesn't send it twice.

## How I checked

### It still chats normally

```bash
python 06-friendly-errors/chat.py
```

![Pixel greeting me after I said hi, then saying Bye! after /exit](images/friendly-errors-normal-chat.png)

### No key

```bash
GEMINI_API_KEY= python 06-friendly-errors/chat.py
```

Writing `NAME=value` before a command sets that environment variable **for that one command only**. Here it's set to nothing, so the program acts as if there's no key. My `.env` file doesn't change: `load_dotenv` doesn't replace a variable that's already set.

The program stopped at once, without starting the chat:

```text
No API key found. Copy .env.example to .env and put your key in it.
```

### Wrong key

```bash
GEMINI_API_KEY=wrong python 06-friendly-errors/chat.py
```

The chat started, because the key is only checked by Google when a message is sent. When I said `hi`:

```text
You: hi
Pixel: Gemini didn't accept the API key. Check the key in your .env file.
```

The program kept running, so `/exit` still worked.

### No internet

I ran the program normally, turned off my Wi-Fi, and said `hi`:

```text
You: hi
Pixel: I couldn't reach Gemini. Check your internet connection. (ConnectError)
```

Then I turned the Wi-Fi back on and said `hi` again, and Pixel replied normally. The program never stopped.

### The errors I didn't test

Errors 429, 404 and 500 are hard to cause on purpose. 429 happens after sending many messages very fast, 404 after Google retires a model (like in [Hello, Gemini](hello-gemini.md)), and 500 when Google's servers have a problem. `explain` has a message ready for each one.

## The commands on this page

| Command | What it does |
| --- | --- |
| `mkdir 06-friendly-errors` | Creates the folder for this lesson |
| `cp 05-commands/bot.py 05-commands/chat.py 06-friendly-errors/` | Copies both files from lesson 5 into the new folder |
| `python 06-friendly-errors/chat.py` | Runs Pixel |
| `GEMINI_API_KEY= python 06-friendly-errors/chat.py` | Runs Pixel as if there's no key, to test that error |
| `GEMINI_API_KEY=wrong python 06-friendly-errors/chat.py` | Runs Pixel with a wrong key, to test that error |
