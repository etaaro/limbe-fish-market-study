# count_grades.py
# Counts how many sources have each quality grade (A, B, C or D).
# Run it from anywhere:  python3 scripts/count_grades.py

import csv
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent   # the repo folder, wherever you run from
DATA = REPO / "data" / "sources.csv"


def count_grades():
    """Return {"A": n, "B": n, "C": n, "D": n} from the source register."""
    counts = {"A": 0, "B": 0, "C": 0, "D": 0}
    with open(DATA, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            grade = row["quality_rating_A_to_D"].strip()
            letter = grade[:1]         # "B+" becomes "B", "A (for official position)" becomes "A"
            if letter not in counts:   # empty cell or unknown grade: warn instead of crashing
                print(f"Skipped {row['source_id']}: grade is '{grade}'")
                continue
            counts[letter] += 1
    return counts


if __name__ == "__main__":
    counts = count_grades()
    total = sum(counts.values())
    print(f"{total} sources in the register")
    for letter, n in counts.items():
        share = n / total * 100 if total else 0
        print(f"  Grade {letter}: {n:3d}  ({share:.0f}%)")
