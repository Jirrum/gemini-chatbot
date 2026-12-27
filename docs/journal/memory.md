# Memory

In [the chat loop](chat-loop.md), Gemini forgot my name one message after I told it. In this lesson, it remembers the whole conversation for as long as the program runs.

## Why Gemini forgot

`generate_content` sends only the message I give it. Gemini keeps nothing between calls, so to remember, the program has to send the **earlier messages too**, every time.

I could keep that list of messages myself, but `google-genai` has a tool for it: a **chat**. It stores every message I send and every reply, and sends all of them along with each new message.

## What I did

### The lesson folder

```bash
mkdir 03-memory
cp 02-chat-loop/chat.py 03-memory/chat.py
```

`cp` **copies** a file: first the file to copy, then where the copy goes. Most of lesson 2's code stays the same, so I copied it and changed two parts.

### The two changes

**Change 1:** under the `client = ...` line, I added a line that starts the chat:

```python
chat = client.chats.create(model="gemini-3.5-flash-lite")
```

**Change 2:** inside the loop, I replaced these four lines:

```python
    reply = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=message,
    )
```

with this one:

```python
    reply = chat.send_message(message)
```

### The program

This is the whole of `03-memory/chat.py` after the changes:

```python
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
```

- `client.chats.create(model=...)` starts a conversation that remembers. The model is chosen here, once, instead of with every message.
- `chat.send_message(message)` adds my message to the conversation and sends **all of it** to Gemini. Gemini's reply is added to the conversation too.

`chat = ...` goes **before** the loop, not inside it. Inside the loop, a new, empty chat would start every round, and Gemini would forget again.

### How the memory works while it runs

The chat keeps a **history**: a list of every message and reply, in order. This is what happens from start to end:

```mermaid
flowchart TD
    A["Start the program"] --> B["Create the chat<br>(the history is empty)"]
    B --> C[/"You: type a message"/]
    C --> D{"Is it empty?"}
    D -- yes --> C
    D -- no --> E{"Is it /exit?"}
    E -- yes --> F["Print Bye! and end<br>(the history is deleted)"]
    E -- no --> G["Add my message to the history"]
    G --> H["Send the whole history to Gemini"]
    H --> I["Add Gemini's reply to the history"]
    I --> J["Print the reply"]
    J --> C
```

The history grows by two with each round: my message and Gemini's reply. In my test, this is what was sent each time:

| Round | I typed | What the chat sent to Gemini |
| --- | --- | --- |
| 1 | `Hi, my name is Jirrum` | 1. Me: Hi, my name is Jirrum |
| 2 | `What is my name?` | 1. Me: Hi, my name is Jirrum<br>2. Gemini: Hi Jirrum! It's nice to meet you…<br>3. Me: What is my name? |

In round 2, Gemini could read my name in message 1, so it answered "Your name is Jirrum!". In lesson 2, round 2 sent only "What is my name?", so my name wasn't there to find.

### Running it

With `(.venv)` showing in the terminal, from the `gemini-chatbot` folder:

```bash
python 03-memory/chat.py
```

## How I checked

### It remembers during a chat

I tried the same conversation as in the last lesson:

1. I typed `Hi, my name is Jirrum`, and Gemini greeted me by name.
2. I typed `What is my name?`
3. I typed `/exit`.

![The terminal showing Gemini answering "Your name is Jirrum!" one message after being told](images/memory-remembers-name.png)

This time Gemini answered: *"Your name is Jirrum!"*

### It forgets when the program ends

Then I ran the program again and asked `What is my name?` straight away.

![A new run of the program, where Gemini says it doesn't know the name because it hasn't been told yet](images/memory-new-run-forgets.png)

Gemini answered: *"I don't know your name because you haven't told me yet! What would you like me to call you?"*

That's expected. The chat is kept in the computer's memory while the program runs. When the program ends, the conversation is gone, and the next run starts with an empty chat. To keep a conversation for next time, the program would have to save it to a file.

### What it costs

Every message sends the whole conversation, so a long chat sends more text with each message than a short one. The free tier has limits on how much I can send, so a very long chat reaches them sooner. For learning, that's fine.

## The commands on this page

| Command | What it does |
| --- | --- |
| `mkdir 03-memory` | Creates the folder for this lesson |
| `cp 02-chat-loop/chat.py 03-memory/chat.py` | Copies lesson 2's program into the new folder |
| `python 03-memory/chat.py` | Runs the chat with memory. Type `/exit` to stop |
