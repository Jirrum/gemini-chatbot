# Tech stack

| Tool             | Version            | What it is                                   | What I use it for                                                |
| ---------------- | ------------------ | -------------------------------------------- | ---------------------------------------------------------------- |
| Python           | 3.14.3             | A programming language                       | Writing the chatbot                                              |
| Gemini API       | (website)          | Google's AI model, reached over the internet | Writing the chatbot's replies (free tier)                        |
| Gemini model     | `gemini-3.5-flash-lite` | The model that writes the replies       | Chosen in each request with `model=`                             |
| Google AI Studio | (website)          | Google's website for Gemini                  | Getting my API key and checking the current model names          |
| `google-genai`   | 3.12.0             | Google's official Python library for Gemini  | Sending messages to Gemini and getting the replies               |
| `python-dotenv`  | 1.2.5              | A small Python library                       | Reading my API key from the `.env` file, so it's not in the code |
| venv             | comes with Python  | Python's built-in virtual environment tool   | Keeping this project's libraries apart from other projects       |
| pip              | 26.1.2             | Python's package installer                   | Installing the libraries                                         |
| Git              | 2.53.0             | A version control tool                       | Saving every version of my code                                  |
| GitHub           | (website)          | A website for Git repositories               | Sharing the finished code with my students                       |
| Git Bash         | comes with Git     | A terminal for Windows                       | Running every command                                            |
| VS Code          | 1.151.1            | A code editor                                | Writing the code and the docs                                    |

The versions are the ones on my computer, from the checks in [Installing the tools](journal/installing-the-tools.md) and [Setting up the virtual environment](journal/setting-up-the-virtual-environment.md). Websites don't have a version I install, so they show `(website)`.
