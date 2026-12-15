# Market study: the fish trade in Cameroon

**Status:** desk research in progress, started December 2026. Personal project.

## The question

How does fish move from the boat to the buyer on the Cameroonian coast, what rules apply, and who buys? The study looks at supply, demand, law and the cold chain.

## Why the method matters

Information on this market is scattered, often old, and sometimes contradictory. Official announcements are not the same as reality on the ground. So the study is built to show **how sure we are of each fact**, not just the fact itself.

## How it works

**1. Every source is recorded before it is used.**
Each source gets an ID, a date, what was actually read, and a quality grade:

| Grade | Meaning |
|---|---|
| A | Official or primary document (law, statistics office, EU decision) |
| B | Research or specialist trade press |
| C | General press, or data more than five years old |
| D | Blogs, encyclopedias, social media. Used as leads only, never cited for a number |

**2. Every fact is a labelled claim.**
Each claim says what kind of evidence it is: *Official*, *Source reported*, *Historical*, *Inference* (our own reasoning) or *Unknown* (we looked and found nothing). A national figure is never presented as a local one.

**3. Simple independence rule.**
Two articles repeating the same ministry statement count as one source, not two.

**4. Unknowns are written down.**
What we could not find is listed, with the next step to find it. Gaps are part of the result.

![Evidence quality chart](figures/evidence_quality.png)

## Example of a claim record

| Field | Example |
|---|---|
| Claim | The EU listed Cameroon as non cooperating in the fight against illegal fishing (Decision 2023/97, in force 24 Feb 2023). EU countries should refuse Cameroonian fishery products |
| Label | Official |
| Sources | EUR-Lex decision (grade A) and an EU funded trade summary (grade B+) |
| Confidence | High for the listing, medium that it is still in force |
| Next check | Read the current EU list on the Commission website |

What this means for trade: selling this fish into the EU is closed for now, so any market test has to look at local buyers.

## Data collection design

* **Desk research** in English and French: laws, statistics, EU texts, research papers, trade press.
* **Field questions** prepared in advance, one guide per group (sellers, buyers, officials), with ethics rules: consent first, no names kept, stop if anyone is put at risk.
* **Registers** in plain CSV files: sources, claims, unread leads, contradictions and open questions, so the work can be checked and updated.

## Data and scripts

```
data/sources.csv         public source register: 38 fish trade sources with title, publisher, link, dates, type and grade
figures/                 charts drawn from the data
scripts/count_grades.py  counts sources per grade
scripts/check_sources.py quality control: missing links, dates, grades, duplicate IDs
scripts/make_chart.py    redraws the evidence chart from the data
scripts/check_privacy.py blocks personal data and hidden metadata before anything is published
```

Run them from the repo folder:

```
python3 scripts/count_grades.py
python3 scripts/check_sources.py
python3 scripts/make_chart.py
```

The privacy and data checks also run automatically on every change. See [SECURITY.md](SECURITY.md).

## How this was built

Research assisted by AI (searching and first drafts). I set the questions and the evidence rules, check the sources, run the scripts and maintain the data.

## What I learned

* Reading a law summary is not reading the law. I note exactly what I read.
* Price inflation, import quotas and EU rules shape a local market as much as the fishers do.
* Saying "unknown" honestly is more useful than guessing.

---

🇫🇷 **Résumé :** étude documentaire de la filière poisson au Cameroun. Chaque information est enregistrée avec sa source, une note de qualité (A à D) et une étiquette de certitude. Les inconnues sont listées avec l'étape suivante pour les lever.
