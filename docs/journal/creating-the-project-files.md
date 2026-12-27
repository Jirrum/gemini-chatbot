# Creating the project files

With the tools installed, I made the project's folder and its first files. I did all of it with commands in Git Bash, not by right-clicking in File Explorer, because every later step of this project happens in the terminal too.

## What I did

### Finding where I am

```bash
pwd
```

`pwd` means **print working directory**. It shows the folder the terminal is in right now. Every command works on this folder, so I check it before creating anything:

```text
/c/Users/Jerome/OneDrive/Desktop/Jirrum_Github/gemini-chatbot
```

Git Bash writes paths with forward slashes, and the drive `C:` as `/c`.

### The README

```bash
touch README.md
```

`touch` creates an empty file. If the file already exists, it leaves the content alone. I created `README.md` first, because it's the first file anyone sees on GitHub. In it, I wrote what the project is and who it's for.

### The docs folders

```bash
mkdir -p docs/journal
```

`mkdir` means **make directory**, which is another word for a folder. This creates two folders: `docs`, and `journal` inside it.

`-p` creates every folder in the path at once. Without it, `mkdir docs/journal` fails with `No such file or directory`, because `docs` doesn't exist yet.

The pictures for the journal get their own folder inside it:

```bash
mkdir -p docs/journal/images
```

### The docs files

```bash
touch docs/techstack.md
touch docs/journal/installing-the-tools.md
```

`touch` also works on a path. `docs/techstack.md` creates the file inside the `docs` folder, without moving the terminal there first.

- `docs/techstack.md` lists every tool the project uses, and what each one is for.
- `docs/journal/` holds this journal: one page for each step.

## How I checked

```bash
ls
ls -R docs
```

- `ls` means **list**. It shows what's in the current folder.
- `-R` means **recursive**: it also shows what's inside each folder, and inside those folders, all the way down.

```text
README.md  docs

docs:
journal  techstack.md

docs/journal:
creating-the-project-files.md  images  installing-the-tools.md

docs/journal/images:
choose-git-bash.png  git-download-page.png  python-add-to-path.png  python-download-page.png  tool-versions.png  vscode-download-page.png
```

Each line ending in `:` is a folder, and the lines under it are what's inside. Everything I created is where I expect it.

## The commands on this page

| Command | Stands for | What it does |
| --- | --- | --- |
| `pwd` | print working directory | Shows which folder the terminal is in |
| `touch file` | | Creates an empty file |
| `mkdir -p path` | make directory | Creates a folder, and any missing folders in its path |
| `ls` | list | Shows what's in the current folder |
| `ls -R folder` | list, recursive | Shows a folder and everything inside it |
