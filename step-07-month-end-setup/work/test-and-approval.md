# Testing the month-end script, by results

I don't read the Python line by line. I check it by known inputs and known outputs, the way the step asks.

## Spot-checks against Step 02's figures

Step 02's `figures.csv` is a separate, already-checked aging snapshot (before this week's payments were applied). Three invoices line up exactly:

- INV-4141, Harbourline Hotels Group: 72 days overdue, 1414.76 open — matches the report's 45-day final-notice table.
- INV-4217, Seven Bridges Hostel: 19 days overdue, 341.14 open — same figure the report uses.
- INV-4220, Riverside Deli: 17 days overdue, 495.46 open — the exact invoice and amount PAY-9037 pays once confirmed (see below).

Step 02's total (40,048.40, all 187 invoices before this week's payments) is not meant to match this report's total, because this report applies this week's payments. The difference is accounted for by the payments matched this week.

## The corrections.csv test (instruction 6)

1. Ran the script with an empty corrections.csv. PAY-9037 (Riverside Deli, 495.46, reference "OCT STATEMENT") showed up unallocated, because the reference doesn't name an invoice.
2. Added one confirmed row: `PAY-9037,INV-4220,Rosa,2026-11-02,...`.
3. Re-ran the script and diffed the two reports. Only these changed, all by exactly 495.46:
   - Total open: down by 495.46.
   - The 1-30 day band: down by 495.46 (INV-4220 was 17 days overdue).
   - Unallocated payments: PAY-9037 removed, total down by 495.46.
   - Nothing else moved — the disputed total, the five largest balances, the hold-rule accounts, and the other unallocated payments were untouched.

This is what "checking by results" means here: I didn't need to read the matching code to trust it, because I could predict exactly what should change before re-running, and it did.

## What stays a person's job every month

- Rosa still approves the report before anyone outside the team sees it.
- The hold-rule line (Harbourline Hotels Group) is a proposal, not a decision — policy 4.3 still needs Rosa's sign-off.
- Any new unallocated payment gets chased by a person (policy 8.2), not guessed by the script.

Approved by: _____________________, Finance Manager, on [date to be filled in when committed]
