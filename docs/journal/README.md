# Building the Gemini chatbot

This journal records every step of the project, in order: the commands I ran, what each one does, and how I checked that it worked. Start with step 1.

## Steps

1. [**Installing the tools**](installing-the-tools.md): VS Code, Git with Git Bash, and Python.
2. [**Creating the project files**](creating-the-project-files.md): the README and the docs folders, with `pwd`, `touch`, `mkdir` and `ls`.
3. [**Saving the project to GitHub**](saving-the-project-to-github.md): Git, the first commit, and the repository on GitHub.
4. [**Setting up the virtual environment**](setting-up-the-virtual-environment.md): the ignore file, the virtual environment, the two libraries, `requirements.txt`, and choosing the interpreter in VS Code.
5. [**Getting the API key**](getting-the-api-key.md): the key from Google AI Studio, the `.env` file and its example.
6. [**Hello, Gemini**](hello-gemini.md): the first program, which sends one message and prints the reply.
7. [**The chat loop**](chat-loop.md): a loop that keeps chatting until `/exit`, and why Gemini forgets earlier messages.
8. [**Memory**](memory.md): a chat that remembers the conversation while the program runs, with `cp`.
9. [**Personality**](personality.md): a name and a way of talking, with a system instruction, a multi-line string and f-strings.
10. [**Commands**](commands.md): `/help`, `/reset` and `/exit`, a first function, and the bot's personality in its own file.
11. [**Friendly errors**](friendly-errors.md): short, clear messages instead of crashes, with `try` and `except`.

The tools and their versions are listed in [the tech stack](../techstack.md).
