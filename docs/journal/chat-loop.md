# The chat loop

My first program sent one message and stopped. This one keeps going: I type, Gemini replies, and it asks me again, until I type `/exit`. Now it feels like a real chat.

## What I did

### The lesson folder

```bash
mkdir 02-chat-loop
touch 02-chat-loop/chat.py
```

Lesson 1 stays as it was, so I can compare the two programs.

### The program

I typed this into `02-chat-loop/chat.py`:

```python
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
```

The top half, up to `client = ...`, is the same as in [Hello, Gemini](hello-gemini.md). The new parts:

**Telling the user how to stop:**

- `print("Chat with Gemini. Type /exit to stop.")` runs once, before the loop, so the first thing I see is how to leave.

**The loop:**

- `while True:` repeats the indented lines under it forever. `True` never changes, so only a `break` can stop it.
- In Python, the **indentation** (the spaces at the start of a line) decides what's inside the loop. Every line inside `while True:` starts with 4 spaces, and the lines inside each `if` start with 8.

**Reading what I type:**

- `input("You: ")` shows `You: `, waits for me to type and press Enter, and gives back what I typed.
- `.strip()` removes spaces at the start and end, so ` /exit ` still counts as `/exit`.
- `message = ...` keeps the result, so the next lines can check it.

**Checking the message:**

- `if message == "":` is true when I press Enter without typing anything. `==` asks "is it equal to?", while a single `=` stores a value.
- `continue` skips the rest of this round and goes back to `You: `. Without it, the program would send an empty message to Gemini, which wastes a call on nothing.
- `if message == "/exit":` is true when I type `/exit`.
- `break` leaves the loop. There's no code after the loop, so the program ends.

**Sending the message:**

- `contents=message` sends what I typed, instead of a sentence written in the code.
- `print("Gemini:", reply.text)` shows the reply after the label `Gemini:`. `print` puts a space between the two.

### Running it

With `(.venv)` showing in the terminal, from the `gemini-chatbot` folder:

```bash
python 02-chat-loop/chat.py
```

## How I checked

I tried this conversation:

1. I typed `Hi, my name is Jirrum`, and Gemini greeted me by name.
2. I typed `What is my name?`
3. I typed `/exit`, and the program printed `Bye!` and ended.

![The terminal showing the chat: Gemini greets Jirrum by name, then one message later says it doesn't know the name, and /exit prints Bye!](images/chat-loop-forgets-name.png)

To my second message, Gemini answered: *"I don't know your name because you haven't told me yet! What would you like me to call you?"*

Pressing Enter without typing anything just shows `You:` again, without calling Gemini.

### Why Gemini forgot my name

My code isn't broken. Each round of the loop calls `generate_content` with only the newest message. Gemini never sees what I said before, so every message is the start of a new conversation for it.

The chat looks connected on my screen, but only because the messages sit one under the other in the terminal. To make Gemini remember, the program has to send the earlier messages too. That's the next lesson.

## The commands on this page

| Command | What it does |
| --- | --- |
| `mkdir 02-chat-loop` | Creates the folder for this lesson |
| `touch 02-chat-loop/chat.py` | Creates the program file |
| `python 02-chat-loop/chat.py` | Runs the chat. Type `/exit` to stop |
