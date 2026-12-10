# check_sources.py
# Quality control: lists every source with a missing link, date or grade,
# and any source ID used twice.
# Run it from the repo folder:  python3 scripts/check_sources.py

import csv

problems = []
seen_ids = set()

with open("data/sources.csv", newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        sid = row["source_id"]

        if sid in seen_ids:
            problems.append(f"{sid}: ID used twice")
        seen_ids.add(sid)

        if not row["url"].startswith("http"):
            problems.append(f"{sid}: no web link")
        if row["access_date"].strip() == "":
            problems.append(f"{sid}: no access date")
        if row["quality_rating_A_to_D"].strip()[:1] not in ("A", "B", "C", "D"):
            problems.append(f"{sid}: grade missing or not A to D")

print(f"Checked {len(seen_ids)} sources")
if problems:
    print(f"{len(problems)} problem(s) found:")
    for p in problems:
        print("  " + p)
else:
    print("No problems found")
