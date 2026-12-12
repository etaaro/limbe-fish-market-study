# make_chart.py
# Draws figures/evidence_quality.png: number of sources per grade.
# Needs matplotlib once:  python3 -m pip install matplotlib
# Run it from anywhere:  python3 scripts/make_chart.py

import matplotlib.pyplot as plt

from count_grades import REPO, count_grades   # same counting rule as count_grades.py

OUT = REPO / "figures" / "evidence_quality.png"

counts = count_grades()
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
# metadata={"Software": None} keeps the image free of hidden text fields
plt.savefig(OUT, facecolor="white", metadata={"Software": None})
print(f"Saved {OUT.relative_to(REPO)}")
