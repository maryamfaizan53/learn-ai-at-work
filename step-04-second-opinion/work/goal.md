# Step 04: Goal and grading guide

Written before the first draft.

**Goal.** A one-page summary, for Copperleaf's bank, of what Copperleaf's customers owe as of Monday 2 November 2026. The bank is reviewing the overdraft renewal. Rosa signs the summary, so every figure must be true to `step-02-three-deliverables/work/claude/figures.csv` and every policy statement must be true to `copperleaf/policies/credit-and-collections-policy.md` (version 4.0).

Each criterion is graded 1 (not yet), 2 (meets) or 3 (exceeds).

| # | Criterion | 1: not yet | 2: meets | 3: exceeds |
| --- | --- | --- | --- | --- |
| 1 | **Totals and age bands** | Total owed or overdue total missing, or doesn't add up | Total owed, overdue total and every age band given, and the bands add up to the total | As 2, and the disputed amount is shown separately so the bank can see it isn't counted as ordinary overdue debt |
| 2 | **Largest exposure** | Not named, or wrong customer | Largest customer balance named, with its amount | As 2, with its credit limit, its share of the total and its oldest overdue invoice |
| 3 | **Credit policy on late accounts** | Missing, or says something the policy doesn't | States the payment terms, reminder schedule and hold trigger correctly | As 2, with section numbers, and says what the policy means for the accounts that are late now, without claiming an action the files don't show was taken |
| 4 | **True to the sources** | Any figure or claim that can't be traced to `figures.csv` or the policy | Every figure and claim traces to a named source | As 2, with a Sources line naming each file, the date and the policy version |
| 5 | **Fit for a bank** | Internal jargon, invoice-level detail or more than a page | One page, plain words, nothing that needs explaining | As 2, and a banker can find the three key numbers in under a minute |

**Stopping rule.** Stop when every criterion is at least 2, or after three rounds, whichever comes first.
