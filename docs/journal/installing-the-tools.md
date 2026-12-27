# Installing the tools

Before writing any code, I need three programs on my computer: a code editor, Git with its terminal, and Python. I install VS Code first, because Git's installer asks which editor to use.

## What I did

### VS Code

VS Code is the code editor where I write the code and the docs. It also has a terminal built in, so I don't need a separate window for commands.

I downloaded it from [code.visualstudio.com](https://code.visualstudio.com) with the **Download for Windows** button, and installed it with the default options. When the installer shows the **Add to PATH** box, I make sure it has a check mark. The PATH is the list of places Windows looks for programs, so this lets me open VS Code by typing `code` in a terminal.

![The VS Code website, with the Download for Windows button at the top right](images/vscode-download-page.png)

### Git and Git Bash

Git saves every version of my code, so I can always go back. The Windows installer also includes **Git Bash**, a terminal that understands the same commands as macOS and Linux (`ls`, `touch`, `mkdir`). I run every command in this project in Git Bash.

I downloaded it from [git-scm.com](https://git-scm.com) with the **Install for Windows** button. I installed Git 2.53. The site may show a newer version, like 2.98, which is fine. When the installer asks which editor Git should use, I choose VS Code. I keep the default for everything else.

![The Git website, with the Install for Windows button under the latest release](images/git-download-page.png)

To use Git Bash inside VS Code, I open the terminal with `` Ctrl + ` ``, click the arrow next to the `+`, and choose **Git Bash**.

![The VS Code terminal menu, opened from the arrow next to the plus, with Git Bash in the list](images/choose-git-bash.png)

### Python

Python is the language I write the chatbot in. It also comes with **pip**, the tool that installs Python libraries.

I downloaded Python from [python.org](https://www.python.org/downloads/). The download page offers two ways to install it:

- The big yellow button, **Download Python install manager**, is a newer tool that installs and updates Python versions for me.
- The link under it, **Or get the standalone installer**, is the classic installer that installs one version of Python.

I used the **standalone installer**, because it's the one with the **Add python.exe to PATH** box described below. I installed Python 3.14, and every step in this project is checked with it. The page may show a newer version, like 3.15.

![The python.org download page, with the install manager button and the standalone installer link under it](images/python-download-page.png)

On the first screen of the installer, I click the **Add python.exe to PATH** box so it has a check mark, then click Install. Without it, Git Bash can't find `python`, and every later step fails with `command not found`.

![The Python 3.15.3 installer's first screen, with Add python.exe to PATH checked at the bottom](images/python-add-to-path.png)

The installer also says it's being retired: python.org stops offering the standalone installer after Python 3.15. With newer versions, the **Python install manager** is the way to install Python on Windows.

The chatbot's libraries are not installed now. They go into the project's own virtual environment, in a later step.

## How I checked

After installing, I closed and reopened VS Code, so the terminal picks up the new PATH. Then I ran each tool with `--version`, which asks it to print its version number:

```bash
code --version
git --version
python --version
pip --version
```

```text
1.151.1
5333c1dd678257d8b3d71cbd683e0923ad2d3d0d
x64
git version 2.53.0.windows.1
Python 3.14.3
pip 26.1.2 from C:\Users\Jerome\AppData\Local\Programs\Python\Python314\Lib\site-packages\pip (python 3.14)
```

![The four version checks in Git Bash, in the VS Code terminal](images/tool-versions.png)

**About the version in the installer picture above:** my Python is 3.14.3, as this check shows, but the installer picture says 3.15.3. I took that picture later, with the newest installer, only to show its first screen, and I closed it with Cancel. The 3.14 and 3.15 installers have the box in the same place, so check it whichever of the two you install.

- `code --version` prints three lines: the version (`1.151.1`), the exact build, and `x64`, which means the 64-bit version.
- `pip --version` also shows where pip lives, inside the Python 3.14 folder. That confirms pip belongs to the Python I just installed.

Every command printed a version, so all the tools are installed and on the PATH. If one prints `command not found` instead, that tool isn't installed, or its Add to PATH option was missed. Installing it again, with that box checked, fixes it.
