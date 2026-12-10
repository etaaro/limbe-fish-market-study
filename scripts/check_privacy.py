# check_privacy.py
# Stops personal data from your computer reaching this public repo.
# It checks every file git is about to publish for:
#   1. paths from your computer, like your user folder on a Mac or PC
#   2. email addresses and phone numbers
#   3. system junk files (.DS_Store, Thumbs.db, ._ files)
#   4. hidden metadata in images (EXIF, text fields) and documents (author)
#   5. file types that should never be public (.env, keys, Office files)
#   6. your own private words, kept OUTSIDE the repo in .git/info/private_words.txt
#
# Run it by hand:          python3 scripts/check_privacy.py
# It also runs before every commit (see .githooks/pre-commit)
# and on GitHub for every push and pull request.

import re
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent

PATH_PATTERN = re.compile(r"(/Users/[A-Za-z0-9._-]+|/home/[A-Za-z0-9._-]+|[A-Za-z]:\\Users\\)")
EMAIL_PATTERN = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
PHONE_PATTERN = re.compile(r"(\+\d{2,3}[ .]?\d[\d .]{7,}\d|\b0[1-9]([ .]?\d{2}){4}\b)")
SAFE_EMAIL_ENDINGS = ("users.noreply.github.com", "noreply@github.com",
                      "noreply@anthropic.com", "example.com")

JUNK_NAMES = {".DS_Store", "Thumbs.db", "desktop.ini"}
BLOCKED_ENDINGS = (".env", ".pem", ".key", ".p12", ".sqlite", ".db",
                   ".docx", ".xlsx", ".pptx", ".doc", ".xls", ".zip")
TEXT_ENDINGS = (".md", ".csv", ".py", ".txt", ".yml", ".yaml", ".json", ".html", ".gitignore")


def files_to_check():
    """Files staged for commit, or every tracked file with --all."""
    if "--all" in sys.argv:
        cmd = ["git", "ls-files"]
    else:
        cmd = ["git", "diff", "--cached", "--name-only", "--diff-filter=ACMR"]
    out = subprocess.run(cmd, cwd=REPO, capture_output=True, text=True).stdout
    return [line for line in out.splitlines() if line]


def private_words():
    """Words you never want public. The list lives in .git/, so it is never pushed."""
    path = REPO / ".git" / "info" / "private_words.txt"
    if not path.exists():
        return []
    lines = path.read_text(encoding="utf-8").splitlines()
    return [w.strip().lower() for w in lines if w.strip() and not w.startswith("#")]


def png_text_fields(data):
    """Names of hidden text chunks inside a PNG (tEXt, iTXt, zTXt, eXIf)."""
    found = []
    i = 8
    while i + 8 <= len(data):
        length = int.from_bytes(data[i:i + 4], "big")
        kind = data[i + 4:i + 8].decode("latin-1")
        if kind in ("tEXt", "iTXt", "zTXt"):
            key = data[i + 8:i + 8 + length].split(b"\x00")[0].decode("latin-1")
            if key != "Software":          # matplotlib's name tag is harmless
                found.append(f"{kind}:{key}")
        if kind == "eXIf":
            found.append("EXIF")
        i += 12 + length
    return found


def check_file(name, words):
    problems = []
    path = REPO / name
    lower = name.lower()

    if Path(name).name in JUNK_NAMES or Path(name).name.startswith("._"):
        return ["system junk file, do not publish"]
    if lower.endswith(BLOCKED_ENDINGS):
        return ["file type not allowed in a public repo"]
    if not path.exists():
        return []

    data = path.read_bytes()

    if lower.endswith(".png"):
        fields = png_text_fields(data)
        if fields:
            problems.append("image has hidden fields: " + ", ".join(fields))
    if lower.endswith((".jpg", ".jpeg", ".heic", ".tif", ".tiff")):
        if b"Exif" in data[:65536]:
            problems.append("photo has EXIF data (can include GPS, device, date)")
    if lower.endswith(".pdf"):
        for field in (b"/Author", b"/Creator", b"/Producer", b"/Title", b"<x:xmpmeta"):
            if field in data:
                problems.append("PDF has metadata " + field.decode().strip("/<"))

    if lower.endswith(TEXT_ENDINGS) or "." not in Path(name).name:
        text = data.decode("utf-8", errors="ignore")
        for n, line in enumerate(text.splitlines(), 1):
            if PATH_PATTERN.search(line):
                problems.append(f"line {n}: computer path")
            for email in EMAIL_PATTERN.findall(line):
                if not email.lower().endswith(SAFE_EMAIL_ENDINGS):
                    problems.append(f"line {n}: email address")
            if PHONE_PATTERN.search(line):
                problems.append(f"line {n}: looks like a phone number")
            low = line.lower()
            for w in words:
                if w in low:
                    problems.append(f"line {n}: private word")
    return problems


def check_author():
    """The email on your commits is public. Only GitHub's private address is allowed."""
    if "--all" in sys.argv:
        return []
    email = subprocess.run(["git", "config", "user.email"], cwd=REPO,
                           capture_output=True, text=True).stdout.strip()
    if email and not email.endswith(SAFE_EMAIL_ENDINGS):
        return ["git user.email is a real address. Set the GitHub noreply one (see SECURITY.md)"]
    return []


def main():
    words = private_words()
    report = {"(git settings)": check_author()}
    for name in files_to_check():
        report[name] = check_file(name, words)

    bad = {k: v for k, v in report.items() if v}
    if not bad:
        print("Privacy check passed")
        return 0
    print("Privacy check FAILED. Nothing was committed or published.")
    for name, problems in bad.items():
        for p in problems:
            print(f"  {name}: {p}")       # never prints the matched text itself
    return 1


if __name__ == "__main__":
    sys.exit(main())
