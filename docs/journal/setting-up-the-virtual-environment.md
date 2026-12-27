# Setting up the virtual environment

Before installing the chatbot's libraries, I made a place for them that belongs to this project only, and told Git which files must never be saved.

## What I did

### The ignore file

```bash
touch .gitignore
```

`.gitignore` lists the files and folders Git must never save. I wrote three lines in it:

```text
.env
.venv
__pycache__
```

- `.env` will hold my Gemini API key. If it reached GitHub, anyone could use my key.
- `.venv` is the virtual environment I create next. It's large, and every computer makes its own.
- `__pycache__` is a folder Python makes by itself to start faster.

I made this file **before** creating `.env`, so the key can't reach a commit, even by accident.

### Creating the virtual environment

```bash
python -m venv .venv
```

- `python -m venv` runs **venv**, a tool that comes with Python.
- `.venv` is the name of the folder it creates: a **virtual environment**, which is a private copy of Python for this project.

Libraries I install go into `.venv`, not into the Python for my whole computer. That way, two projects that need different versions of the same library can't clash.

### Turning it on

```bash
source .venv/Scripts/activate
```

- `source` runs a script inside the current terminal.
- On Windows, the script is in `.venv/Scripts/`. On macOS and Linux, it's in `.venv/bin/`.

Once it's on, the line in the terminal starts with `(.venv)`, and `python` and `pip` use the project's copy. I turn it on again each time I open a new terminal.

### Installing the libraries

```bash
pip install google-genai python-dotenv
```

`pip` installs Python libraries.

- `google-genai` is Google's official library for the Gemini API. It sends my messages to Gemini and gives me the replies.
- `python-dotenv` reads the `.env` file and gives my code the key, so the key is never written in the code itself.

### The VS Code pop-up: don't click Create

Right after the install, VS Code showed this message:

![The VS Code pop-up asking to create a virtual environment, with Create and Don't show again buttons](images/vscode-create-environment-popup.png)

It comes from the VS Code Python extension. It sees `pip install` in the terminal and guesses that the libraries went into the Python for the whole computer. Here the guess is wrong: the libraries went into `.venv`, because I turned it on first.

**I didn't click Create.** It would make a virtual environment automatically, which I had just made by hand, and a second one would make it unclear which one my code uses. I closed the message with **Don't show again**. Clicking the X closes it too, but it may come back later.

### The list of libraries

```bash
pip freeze > requirements.txt
```

- `pip freeze` lists every library in the virtual environment, with its exact version.
- `>` writes that list into a file called `requirements.txt` instead of the screen.

The file had 27 libraries, not 2. That's because `google-genai` needs other libraries to work, called **dependencies**, like `httpx2` to send requests and `pydantic` to check the replies. Those have dependencies of their own. Pip installed all of them by itself.

I edited the file in VS Code so it lists only the two libraries I chose:

1. I opened `requirements.txt` from the sidebar.
2. I selected all the text with `Ctrl + A` and deleted it.
3. I typed the two lines:

   ```text
   google-genai==3.12.0
   python-dotenv==1.2.5
   ```

4. I saved the file with `Ctrl + S`. The dot on the file's tab turns back into an X when it's saved.

`==` pins the exact version I tested with. Anyone who downloads the project installs the same two with `pip install -r requirements.txt`, and pip adds the dependencies by itself, as it did for me.

The file is called `requirements.txt` because that's the name Python developers and their tools look for. It's plain text, not Markdown, because pip reads it, not people.

### Telling VS Code to use the virtual environment

When I wrote my first program, VS Code put a wavy line under `dotenv` and showed this warning:

![The Pylance warning: Import "dotenv" could not be resolved](images/vscode-missing-import.png)

**Pylance** is the part of VS Code that checks Python code as I type. It was looking at the Python for my whole computer, which doesn't have `python-dotenv`, instead of the copy in `.venv`, which does. The program still ran, because the terminal uses `.venv`. Only the editor was confused.

I didn't click **Quick Fix** or **Fix**. They can offer to install the library into the Python for the whole computer, which hides the warning but puts the library in the wrong place.

Instead, I pressed `Ctrl + Shift + P` and chose **Python: Select Interpreter**. An **interpreter** is the Python program that runs the code.

![The VS Code command box, with Python: Select Interpreter at the top](images/vscode-select-interpreter-command.png)

The list only showed the Python for my whole computer, marked **Global**. `.venv` wasn't in it:

![The Select Interpreter list, with only the global Python 3.14](images/vscode-select-interpreter-list.png)

So I chose **Enter interpreter path...**, then **Find...**:

![The interpreter path box, with the Find option under it](images/vscode-enter-interpreter-path.png)

In the window that opened, I went to `gemini-chatbot\.venv\Scripts`, chose `python`, and clicked **Select Interpreter**:

![The file window in the .venv Scripts folder, with python selected](images/vscode-find-venv-python.png)

A few seconds later, the wavy line under `dotenv` was gone. VS Code remembers this choice for the project, so I only do it once.

## How I checked

```bash
which python
```

`which` shows the file a command runs. With the virtual environment on, `python` is the copy inside `.venv`:

```text
/c/Users/Jerome/OneDrive/Desktop/Jirrum_Github/gemini-chatbot/.venv/Scripts/python
```

```bash
git status
```

```text
On branch main
Your branch is up to date with 'origin/main'.

Untracked files:
  (use "git add <file>..." to include in what will be committed)
	.gitignore

nothing added to commit but untracked files present (use "git add" to track)
```

Only `.gitignore` is new. The `.venv` folder isn't listed, even though it holds thousands of files, because `.gitignore` tells Git to skip it.

```bash
pip install -r requirements.txt
```

`-r` means "read the list from this file". Everything was already installed, so pip printed this for both lines, then the same for each dependency:

```text
Requirement already satisfied: google-genai==3.12.0 in c:\users\jerome\onedrive\desktop\jirrum_github\gemini-chatbot\.venv\lib\site-packages (from -r requirements.txt (line 1)) (3.12.0)
Requirement already satisfied: python-dotenv==1.2.5 in c:\users\jerome\onedrive\desktop\jirrum_github\gemini-chatbot\.venv\lib\site-packages (from -r requirements.txt (line 2)) (1.2.5)
```

The path in each line ends in `.venv\lib\site-packages`, which confirms the libraries are inside the virtual environment.

## The commands on this page

| Command | What it does |
| --- | --- |
| `touch .gitignore` | Creates the list of files Git must never save |
| `python -m venv .venv` | Creates a virtual environment in a `.venv` folder |
| `source .venv/Scripts/activate` | Turns the virtual environment on (Windows, Git Bash) |
| `pip install google-genai python-dotenv` | Installs the two libraries into the virtual environment |
| `which python` | Shows which Python the terminal uses |
| `pip freeze > requirements.txt` | Saves the list of installed libraries to a file |
| `pip install -r requirements.txt` | Installs every library listed in the file |
