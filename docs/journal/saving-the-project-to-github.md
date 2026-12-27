# Saving the project to GitHub

With the first files in place, I saved them with Git and put a copy on GitHub. From now on, every step of the project is saved there, so my students can see each version.

My Git name and email were already set up on this computer. On a new computer, Git needs them once before the first commit, because every commit records who made it:

```bash
git config --global user.name "Jerome Edica"
git config --global user.email "my-github-email@example.com"
```

`--global` saves them for every project on the computer. I use the email of my GitHub account, so GitHub can link the commits to me.

## What I did

### Starting Git in the folder

```bash
git init -b main
```

- `git init` makes the folder a Git **repository**: a folder whose history Git keeps. Git stores that history in a hidden `.git` folder.
- `-b main` names the first **branch** `main`. A branch is a line of history. `main` is the name GitHub uses too.

### Choosing what to save

```bash
git add .
git status
```

- `git add .` puts the files into the **staging area**: the list of changes that go into the next save. The `.` means "everything in this folder".
- `git status` shows that list. I checked that it was only `README.md` and the files in `docs`, and nothing I didn't mean to share.

### Saving a snapshot

```bash
git commit -m "docs: add the README and the install guide"
```

A **commit** is a saved snapshot of the staged files. `-m` gives it a message saying what changed. I start each message with the kind of change, like `docs:` for documentation.

### Creating the repository on GitHub

On [github.com](https://github.com), I clicked **+** at the top right, then **New repository**:

- **Repository name:** `gemini-chatbot`
- **Choose visibility:** **Public**, so anyone can see it
- **Add README:** **Off**
- **Add .gitignore:** **No .gitignore**
- **Add license:** **No license**
- **Choose hash algorithm:** left on the default, **SHA-1**

![GitHub's Create a new repository page, with the name gemini-chatbot, Public, README off, no .gitignore and no license](images/github-new-repository.png)

I left the README, .gitignore and license off because my folder already has a README. If GitHub made its own first commit, its history and mine wouldn't match, and my first push would be rejected.

After **Create repository**, GitHub showed the address of the new, empty repository.

### Connecting and pushing

```bash
git remote add origin https://github.com/Jirrum/gemini-chatbot.git
git push -u origin main
```

- `git remote add origin ...` tells my local repository where its copy on GitHub lives. `origin` is the usual name for it.
- `git push` uploads my commits to GitHub.
- `-u origin main` links my `main` branch to the one on GitHub. After this, `git push` alone is enough.

GitHub's page for a new, empty repository also shows `git branch -M main` before these two commands. That command renames the current branch to `main`. I didn't need it, because `git init -b main` already named my branch `main`. Without `-b main`, Git on my computer names the first branch `master`, and then `git branch -M main` is the way to rename it.

On the first push, a browser window asked me to sign in to GitHub. That's Git Credential Manager, which comes with Git for Windows. It remembers the sign-in, so it doesn't ask again.

## How I checked

I refreshed the repository page on GitHub, and it showed my README and the `docs` folder.

Then I checked the local side:

```bash
git status
git log --oneline
git remote -v
```

```text
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
cf69d84 docs: add the README and the install guide
origin  https://github.com/Jirrum/gemini-chatbot.git (fetch)
origin  https://github.com/Jirrum/gemini-chatbot.git (push)
```

- `git status` says my branch is **up to date with origin/main**: GitHub has everything I have. **Working tree clean** means no changes are waiting to be saved.
- `git log --oneline` lists the commits, one per line. `cf69d84` is the start of the commit's ID.
- `git remote -v` shows the GitHub address, once for downloading (`fetch`) and once for uploading (`push`).

## The commands on this page

| Command | What it does |
| --- | --- |
| `git config --global user.name "..."` | Sets the name recorded in every commit |
| `git init -b main` | Makes the folder a repository, with a `main` branch |
| `git add .` | Stages every change in the folder |
| `git status` | Shows what's staged, changed or new |
| `git commit -m "..."` | Saves the staged changes as a snapshot |
| `git remote add origin URL` | Links the repository to its copy on GitHub |
| `git push -u origin main` | Uploads the commits, and remembers the link |
| `git log --oneline` | Lists the commits |
| `git remote -v` | Shows the linked GitHub address |
