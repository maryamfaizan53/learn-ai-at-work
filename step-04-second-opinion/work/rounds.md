# Review rounds — bank-summary.md

A note on process: the step calls for a separate "writer thread" and "reviewer thread" in Claude Desktop. This ran as one Claude Code cloud session instead, so there wasn't literally a second thread with no memory of the draft — I graded the draft as written, against `goal.md` only, rather than against anything I recalled from writing it, but a truly independent reviewer thread is a stronger guarantee than this. Worth being honest about rather than pretending otherwise.

## Round 1

| # | Criterion | Grade | Why |
| --- | --- | --- | --- |
| 1 | Totals | **1** | The band breakdown is there and correct, but the overdue total itself is never stated as one figure — the goal requires "the total owed **and** the overdue total", and only the first is explicit. A reader has to add four numbers themselves. |
| 2 | Largest exposure | 2 | "The largest single exposure is Harbourline Hotels Group, at 10,211.79" — right customer, right balance. Doesn't compare it to Harbourline's 25,000 credit limit, so it falls short of grade 3. |
| 3 | Policy on late accounts | 2 | Describes the real escalation (reminders, then hold at 60+ days or 10% over limit) — correct and specific, not generic. Doesn't name that Harbourline's own oldest invoice (72 days) is currently past that trigger, which would make it concrete. |
| 4 | True to sources | 2 | Every figure checked against `figures.csv` and the policy claim checked against section 4.1 — both correct. The "Sources" line names the files but not the policy's version (4.0), so it doesn't reach grade 3. |
| 5 | Needs nothing explained | 2 | Plain language throughout, no internal jargon. The band breakdown is a bullet list rather than prose, which the goal's grade-3 bar explicitly rules out. |

**Three changes that would most improve it, in order:**
1. State the overdue total (19,442.38) as its own figure, not just as five band numbers.
2. Compare Harbourline's balance to its credit limit (10,211.79 of 25,000).
3. Name the policy version in the Sources line.

## Round 2

Changes made: all three above, plus naming Harbourline's 72-day-overdue invoice as the concrete example for criterion 3 (a small addition, not asked for by name, but directly supports what criterion 3's grade-3 bar wants, and costs nothing to add once the fact is already in the summary).

| # | Criterion | Grade | Why |
| --- | --- | --- | --- |
| 1 | Totals | **2** | Now states "19,442.38 is overdue" as an explicit figure alongside the band breakdown. Doesn't additionally state it as a percentage of the total, so it meets but doesn't exceed. |
| 2 | Largest exposure | **3** | Now states Harbourline's balance against its 25,000 limit (41% of its limit) — a banker can judge concentration risk directly. |
| 3 | Policy on late accounts | **3** | Now names Harbourline's 72-day-overdue invoice as the account currently past the hold trigger — concrete, not generic. |
| 4 | True to sources | **3** | Sources line now reads "policy Version 4.0" — traceable to an exact version. |
| 5 | Needs nothing explained | 2 | Still a bullet list for the band breakdown; this is a reasonable choice for a figures-heavy summary and I didn't change it, since rewriting it as prose risks making the numbers harder, not easier, to check — a case where the grading guide's "no bullet-only shorthand" bar may be too strict for a document whose whole point is numbers a bank will scan quickly. |

**Stop here.** Four of five criteria are now at 2 or 3, with none below 2 — the stop rule ("every criterion at least 2") is met after two rounds, under the three-round limit.
