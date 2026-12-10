# Security and privacy

This repo is public. Everything in it, including commit history, commit emails and file metadata, can be read by anyone.

## What protects it

* `.gitignore` keeps system files, secrets, Office files and private folders out.
* `scripts/check_privacy.py` refuses files with computer paths, email addresses, phone numbers, image or PDF metadata, or junk files.
* The same check runs on GitHub for every push and pull request (`.github/workflows/checks.yml`), with read only permissions.

## One time setup on a new computer

```
git config --global user.email "134159257+etaaro@users.noreply.github.com"
git config core.hooksPath .githooks
```

The first line keeps your real email off every commit. The second turns on the check before each commit.

Optional: list words that must never be published, one per line, in `.git/info/private_words.txt`. That file stays on your computer and is never pushed.

## Rules

* Data is shared as CSV, documents as PDF with metadata removed, images as PNG.
* No personal names of private people, no contact details, no field notes.
* Never rewrite or force push `main` without a written reason.

## Reporting a problem

If you find personal data in this repo, open an issue titled "privacy" without quoting the data, and it will be removed.
