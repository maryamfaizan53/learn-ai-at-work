# Goal and grading guide — bank summary

**Goal:** a one-page summary of what Copperleaf's customers owe, for its bank, as of Monday 2 November 2026, that Rosa can sign without hedging.

## Grading guide

Each criterion is graded 1 (not yet), 2 (meets) or 3 (exceeds).

1. **Totals.** Gives the total owed and the overdue total, broken down by age band.
   - 1: missing the overdue total, or the band breakdown, or either figure doesn't match `figures.csv`.
   - 2: both totals present and correct, with all five age bands shown (even if one is 0).
   - 3: meets 2, and also states what fraction of the total is overdue (a number a bank reads directly, not left for it to calculate).

2. **Largest exposure.** Names the customer with the single largest balance, and says it in a way a bank can judge (balance vs. credit limit).
   - 1: no largest exposure named, or the wrong customer.
   - 2: the right customer and its balance.
   - 3: meets 2, and states the balance against its credit limit so the bank sees whether it's a concentration risk.

3. **What the policy does about late accounts.** Describes Copperleaf's actual hold and reminder rules, not a generic statement.
   - 1: no mention of what happens to a late account, or a claim the policy doesn't actually make.
   - 2: states the policy's hold trigger (60+ days overdue, or balance 10%+ over limit) and that reminders escalate before that.
   - 3: meets 2, and names a real account currently past the hold trigger, if any, as a concrete example.

4. **True to the sources.** Every figure traces to `figures.csv` and every policy claim traces to a real section of the credit and collections policy.
   - 1: any figure or claim can't be traced, or is wrong.
   - 2: everything traces correctly.
   - 3: meets 2, and a "Sources" line at the end names the exact files and (for the policy) its version number.

5. **Needs nothing explained.** A banker with no Copperleaf background can read it without asking what a term means.
   - 1: uses internal jargon (e.g. "KSoR", invoice numbers as if self-explanatory) without a plain-language gloss.
   - 2: every term a banker wouldn't already know is explained in the same sentence or a short aside.
   - 3: meets 2, and the whole thing reads naturally in one page with no bullet-only shorthand — a document, not a data dump.

**Stop rule:** stop improving once every criterion is at least 2, or after three rounds, whichever comes first.
