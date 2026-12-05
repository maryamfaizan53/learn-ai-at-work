# Step 04: Rounds

Graded against `work/goal.md`. Stopping rule: every criterion at least 2, or three rounds.

**How the rounds were run.** This step was done in one Claude Code cloud session, not in two Claude Desktop threads. The writer and reviewer roles were done one after the other in the same session, with the reviewer pass re-reading the goal and the draft from the files and re-computing every figure from `figures.csv` rather than relying on what the writer pass said. That is weaker than a separate reviewer thread: the reviewer had seen the drafting. Treat these grades as an opinion, and see `fact-check.md` for what was actually confirmed.

## Round 1

| # | Criterion | Grade | The line that earns or loses it |
| --- | --- | --- | --- |
| 1 | Totals and age bands | 2 | Bands add up (12,722.96 + 5,304.66 + 1,414.76 = 19,442.38; 19,521.96 + 19,442.38 + 1,084.06 = 40,048.40) and disputed is separate. Loses the 3 on "Two thirds of the overdue amount": it's 65.4%, close but not exact, and the share column adds to 99.9% with no note. |
| 2 | Largest exposure | 3 | "Harbourline Hotels Group owes 10,211.79, a quarter (25.5%) of the total, against a credit limit of 25,000. Its oldest open invoice is 72 days overdue". Correct against `figures.csv` and `customers.csv`. |
| 3 | Credit policy on late accounts | 3 | Sections 2, 4, 5 and 6 quoted correctly, and "Whether to place the hold is the Finance Manager's decision" avoids claiming a hold was placed, which no file shows. |
| 4 | True to the sources | 2 | Every figure traces. But the "after week 44's matched payments" in the Sources line hides that eight payments are still unallocated; a bank reading "total owed" would assume nothing received is left out. |
| 5 | Fit for a bank | 3 | One page, three key numbers in the first table, no invoice-level detail except the one 72-day invoice. |

**Three changes that would most improve it**

1. Say that eight week-44 payments (5,583.37) are held unallocated and not deducted, with the source.
2. Replace "Two thirds" with the exact share, and note that rounded shares add to 99.9%.
3. Give Harbourline's use of its limit (41%) so the bank doesn't have to work it out.

## Round 2

The writer made only the three changes above.

| # | Criterion | Grade | The line that earns or loses it |
| --- | --- | --- | --- |
| 1 | Totals and age bands | 3 | "About two thirds (65%)" and the rounding note. |
| 2 | Largest exposure | 3 | "(41% of the limit used)" added; 10,211.79 ÷ 25,000 = 40.8%. |
| 3 | Credit policy on late accounts | 3 | Unchanged. |
| 4 | True to the sources | 3 | "Not yet deducted" paragraph, 5,583.37 re-added from the eight payments in step 01's summary, and the Sources line now names that file. |
| 5 | Fit for a bank | 2 | Still one page, but the unallocated paragraph adds a term ("unallocated") a banker may need explained. Left as is: the paragraph says what it means in the same sentence. |

Every criterion is at least 2, so the rounds stop here, after two rounds.
