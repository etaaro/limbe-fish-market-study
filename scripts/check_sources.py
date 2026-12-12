# check_sources.py
# Quality control: lists every source with a missing link, date or grade,
# and any source ID used twice. Ends with an error code if it finds a problem,
# so the automatic check on GitHub fails too.
# Run it from anywhere:  python3 scripts/check_sources.py

import csv
import sys
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data" / "sources.csv"

problems = []
warnings = []
seen_ids = set()

with open(DATA, newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        sid = row["source_id"]

        if sid in seen_ids:
            problems.append(f"{sid}: ID used twice")
        seen_ids.add(sid)

        if not row["url"].startswith("http"):
            problems.append(f"{sid}: no web link")
        elif not row["url"].startswith("https://"):
            warnings.append(f"{sid}: link is http, not https (check if a secure version exists)")
        if row["access_date"].strip() == "":
            problems.append(f"{sid}: no access date")
        if row["quality_rating_A_to_D"].strip()[:1] not in ("A", "B", "C", "D"):
            problems.append(f"{sid}: grade missing or not A to D")

print(f"Checked {len(seen_ids)} sources")
for w in warnings:
    print("  warning: " + w)
if problems:
    print(f"{len(problems)} problem(s) found:")
    for p in problems:
        print("  " + p)
    sys.exit(1)
print("No problems found")
