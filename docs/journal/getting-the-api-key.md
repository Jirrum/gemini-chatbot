# Getting the API key

To talk to Gemini, my program has to prove who it is with every request. It does that with an **API key**: a long, secret line of letters and numbers that belongs to my Google account. Anyone who has my key can use Gemini as me, so the key lives in one file only, and that file never reaches GitHub.

## What I did

### Creating the key

I opened Google's [Using Gemini API keys](https://ai.google.dev/gemini-api/docs/api-key) page and clicked **Get API key**:

![The Using Gemini API keys page, with the Get API key button](images/gemini-api-keys-page.png)

It took me to Google AI Studio, where I signed in with my Google account and chose to create a new key. I named it `gemini-chatbot`, after the project, and kept **Default Gemini Project**:

![The Create a new key window, with the name gemini-chatbot and Default Gemini Project chosen](images/ai-studio-create-key.png)

The name only helps me find the key later. If I make keys for other projects, each one has its own name, and I can delete one without breaking the others.

After **Create key**, AI Studio showed the key's details. I clicked **Copy key** to copy it:

![The API key details window, with the key, project name and project number blurred](images/ai-studio-key-details.png)

I blurred the key, the project name and the project number in this picture. The key is the secret. The project details aren't a password, but there's no reason to share them either.

### Putting the key in `.env`

```bash
touch .env
```

I opened `.env` in VS Code and wrote one line, with my key after the `=`:

```text
GEMINI_API_KEY=paste-your-key-here
```

- `GEMINI_API_KEY` is the name my code uses to ask for the key.
- The key goes straight after the `=`, with no spaces and no quotes.

`.env` is listed in `.gitignore`, from [Setting up the virtual environment](setting-up-the-virtual-environment.md), so Git never saves it.

### The example file

```bash
touch .env.example
```

`.env.example` has the same line with a placeholder instead of the real key:

```text
GEMINI_API_KEY=your-key-here
```

This file **is** saved to GitHub. It shows anyone who downloads the project which name their `.env` needs. They copy it to `.env` and put their own key in.

### Keeping the key safe

- The key goes only in `.env`. Not in the code, not in a screenshot, not in a chat or a message.
- If the key is ever shown somewhere public, I open the key's details in AI Studio, click **Delete key**, and create a new one. The old key stops working right away.

## How I checked

```bash
git status
```

`.env.example` is listed as a new file. `.env` isn't listed at all, even though it exists, because `.gitignore` hides it from Git. That's how I know the key can't be committed by accident.

## The commands on this page

| Command | What it does |
| --- | --- |
| `touch .env` | Creates the file that holds the real key |
| `touch .env.example` | Creates the example file that shows the key's name |
| `git status` | Shows that `.env` is hidden from Git and `.env.example` isn't |
