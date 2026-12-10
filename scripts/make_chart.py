# make_chart.py
# Draws evidence_quality.png: number of sources per grade.
# Needs matplotlib once:  python3 -m pip install matplotlib
# Run it from the repo folder:  python3 scripts/make_chart.py

import csv
import matplotlib.pyplot as plt

counts = {"A": 0, "B": 0, "C": 0, "D": 0}
with open("data/sources.csv", newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        counts[row["quality_rating_A_to_D"].strip()[0]] += 1

labels = ["A\nOfficial or primary", "B\nResearch or trade press",
          "C\nGeneral press or old data", "D\nLeads only"]
values = list(counts.values())
total = sum(values)

fig, ax = plt.subplots(figsize=(8, 4.4), dpi=150)
ax.bar(range(4), values, width=0.55, color="#257de0")
for i, v in enumerate(values):
    ax.text(i, v + 1, str(v), ha="center", color="#191919", fontsize=11)

ax.set_ylim(0, max(values) * 1.18)
ax.set_xticks(range(4))
ax.set_xticklabels(labels, color="#666666", fontsize=9.5)
ax.set_yticks([])
for side in ["top", "right", "left"]:
    ax.spines[side].set_visible(False)
ax.spines["bottom"].set_color("#cccccc")
ax.set_title(f"How strong is the evidence? {total} sources rated A to D",
             loc="left", color="#191919", fontsize=13)
fig.text(0.01, 0.01, "Data: data/sources.csv. D sources are leads, never cited for a figure.",
         color="#666666", fontsize=8)

plt.tight_layout(rect=(0, 0.04, 1, 1))
plt.savefig("evidence_quality.png", facecolor="white")
print("Saved evidence_quality.png")
