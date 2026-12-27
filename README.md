![Chat with Pixel, developed by Jirrum](docs/images/chat-with-pixel-banner.png)

# Gemini Chatbot By Jirrum

Build your first chatbot on your own computer, powered by Google's Gemini, with the free tier of the Gemini API. Along the way, you'll learn what an API (Application Programming Interface) is and how to use one, and how to give your chatbot its own personality so it replies the way you want.

This course is for anyone new to Python and APIs. No experience needed, only curiosity.

## What you'll build

Pixel, a friendly study buddy that chats with you in the terminal:

![Pixel in the terminal: listing the commands, remembering my name, forgetting it after /reset, catching an unknown command, and saying Bye! after /exit](docs/journal/images/commands-help-reset.png)

By the end, Pixel:

- chats with you until you type `/exit`
- remembers the conversation
- has its own name and way of talking, which you can change
- understands the commands `/help`, `/reset` and `/exit`
- shows a short, clear message when something goes wrong, instead of crashing

## What you need

- A computer with Windows. The commands also work on macOS and Linux, but the pictures show Windows.
- An internet connection
- A Google account, for the free API key

You don't need to install anything before you start: the first step of the journal shows how.

## How to start

Open the [journal](docs/journal/README.md) and start with step 1. Each step shows the commands to type, what each one does, and how to check that it worked.

Steps 1 to 5 set up your computer and the project. Steps 6 to 11 are the lessons.

## The lessons

Each lesson has its own folder, with the finished code at the end of that lesson.

| # | Folder | What you add | Journal page |
| --- | --- | --- | --- |
| 1 | [`01-hello-gemini`](01-hello-gemini) | Send one message to Gemini and print the reply | [Hello, Gemini](docs/journal/hello-gemini.md) |
| 2 | [`02-chat-loop`](02-chat-loop) | Keep chatting until `/exit` | [The chat loop](docs/journal/chat-loop.md) |
| 3 | [`03-memory`](03-memory) | Remember the conversation | [Memory](docs/journal/memory.md) |
| 4 | [`04-personality`](04-personality) | Give the bot a name and a way of talking | [Personality](docs/journal/personality.md) |
| 5 | [`05-commands`](05-commands) | Add `/help`, `/reset` and `/exit` | [Commands](docs/journal/commands.md) |
| 6 | [`06-friendly-errors`](06-friendly-errors) | Show clear messages instead of crashing | [Friendly errors](docs/journal/friendly-errors.md) |

## Run the finished chatbot

If you only want to try Pixel, without following the lessons, run these in Git Bash after [installing the tools](docs/journal/installing-the-tools.md) and [getting an API key](docs/journal/getting-the-api-key.md):

```bash
git clone https://github.com/Jirrum/gemini-chatbot.git
cd gemini-chatbot
python -m venv .venv
source .venv/Scripts/activate
pip install -r requirements.txt
cp .env.example .env
```

Open `.env`, replace `your-key-here` with your key, and save. Then run:

```bash
python 06-friendly-errors/chat.py
```

On macOS and Linux, activate with `source .venv/bin/activate` instead.

## The tools

Python, the Gemini API with Google's `google-genai` library, Git and VS Code. The full list, with versions, is in [the tech stack](docs/techstack.md).
