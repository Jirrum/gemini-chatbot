# Hello, Gemini

My first program sends one message to Gemini and prints the reply. It's short, but it proves the hardest part of the project works: my key, the libraries and the connection to Google.

## What I did

### The lesson folder

```bash
mkdir 01-hello-gemini
touch 01-hello-gemini/chat.py
```

Each lesson gets its own folder, numbered so they stay in order. `chat.py` is the program. `.py` tells the computer and VS Code that it's Python.

### The program

I typed this into `01-hello-gemini/chat.py`:

```python
import os

from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

reply = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents="Hi! I'm Jirrum. Say hello to me in one sentence.",
)

print(reply.text)
```

**Loading the tools:**

- `import os` loads `os`, a part of Python that reads **environment variables**: settings a program can read, like my key.
- `from dotenv import load_dotenv` loads the function that reads `.env`, from `python-dotenv`.
- `from google import genai` loads Google's Gemini library, from `google-genai`.

**Getting the key:**

- `load_dotenv()` reads `.env` and turns each line into an environment variable. After it runs, `GEMINI_API_KEY` exists.
- `os.environ["GEMINI_API_KEY"]` gets the key by its name. If the name is missing, Python stops with a `KeyError` that names it.

**Talking to Gemini:**

- `genai.Client(api_key=...)` creates a **client**: the object that talks to Gemini for me, using my key.
- `client.models.generate_content(...)` sends one message and waits for the reply.
  - `model=` is which Gemini model answers.
  - `contents=` is my message. I put my name in it, so Gemini greets me by name.
- `print(reply.text)` shows the reply. `reply` holds more than the text, like how many words it used, so `.text` takes only the answer.

### Running it

The virtual environment has to be on, so `(.venv)` shows in the terminal. I ran the program from the `gemini-chatbot` folder, because that's where `.env` is:

```bash
python 01-hello-gemini/chat.py
```

### The first try: a 404 error

My first version used `model="gemini-2.5-flash"`. It failed with a long error:

![The terminal showing a long error that ends with 404 NOT_FOUND, saying gemini-2.5-flash is no longer available to new users](images/hello-gemini-404-error.png)

With a Python error, I read the **last line first**. The lines above it are the path the error took through the library's code. The last line said:

```text
google.genai.errors.ClientError: 404 NOT_FOUND. {'error': {'code': 404, 'message': 'This model models/gemini-2.5-flash is no longer available to new users. Please update your code to use models/gemini-3.5-flash-lite for the latest features and improvements. ...
```

- **404** means "not found": Google couldn't find a model with that name for my account.
- It wasn't a key problem. A wrong key gives a **401** or **403** error instead. Getting this far meant my key worked.

Google retires older models for new accounts, and the message named the one to use instead. I changed the model to `gemini-3.5-flash-lite`, and ran the program again.

Model names change often. If this one stops working, the error message or [Google AI Studio](https://aistudio.google.com) shows the current names.

## How I checked

The second run printed Gemini's reply:

```text
Hello Jirrum, it's great to meet you!
```

![The program in VS Code, and the terminal showing the reply: Hello Jirrum, it's great to meet you!](images/hello-gemini-reply.png)

Gemini writes a new reply each time, so running it again gives a slightly different greeting. Changing `Jirrum` in the message to another name makes Gemini greet that name instead.

## The commands on this page

| Command | What it does |
| --- | --- |
| `mkdir 01-hello-gemini` | Creates the folder for this lesson |
| `touch 01-hello-gemini/chat.py` | Creates the program file |
| `python 01-hello-gemini/chat.py` | Runs the program |
