# Morning check: statement pack

- **Right customers:** 9 customers with an overdue invoice are in the index, plus Brickyard Bistro (disputed, no reminder). Counted directly from `figures.csv`.
- **Amounts:** Harbourline's balance (10,211.79) re-added by hand from its 5 invoice rows — matches.
- **Stage:** INV-4141 at 72 days overdue correctly lands at the 60-day hold-proposal stage, not higher — the schedule stops at 60 (policy 5.1 has no stage past 60 besides the hold itself).
- **Disputed invoice:** INV-4199 (Brickyard Bistro) is marked "in dispute" and has no reminder — correct per policy 6.2.
- **Who signs:** the hold proposal names the Finance Manager as approver. **Corrected here:** the pack's own statement file (`C001-harbourline-hotels-group.md`) says the Owner must be told, because policy 4.3's 10,000 threshold is checked against the customer's *credit limit* (25,000, above the threshold), not the balance (10,211.79) — this morning check originally said the opposite, checking the balance instead of the limit, and has been fixed to match.
- **Unallocated payments (policy 8.1):** three customers (Riverside Deli, Westgate College Catering, Station Square Kiosks) have payments from `payments-week-44.csv` that don't cleanly match an invoice. Two of their reminders are put on hold rather than sent on a possibly-already-paid invoice; the third is a flagged overpayment. See `index.md`, "Needs a person," for all three.
- **No personal details:** every letter addresses "the accounts team," no contact names used.
- **Needs a person used, not guessed:** the hold is explicitly marked as a proposal awaiting approval, not treated as already decided.
- **Nothing sent:** every file says "DRAFT, NOT SENT" or has no reminder at all.
