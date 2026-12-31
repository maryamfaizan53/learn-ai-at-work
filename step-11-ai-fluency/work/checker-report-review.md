# Claude's review: the reminder list

*Claude, 31 December 2026. The report was made by code and is unedited. These are leads to check yourself, not verdicts.*

**What the code found:** no exceptions. The list and step 5's corrected list both hold 12 invoices and 14,795.91.

**About the input:** the checker can't read the grouped list, so a small script copied each row's invoice, amount and stage into `reminder-list.csv`. The Markdown list is the real deliverable.

- [ ] Compare one row of the CSV with the list itself, for example Harbourline's INV-4141.
- [ ] INV-4220 is on this list. Riverside Deli's payment PAY-9037 pays it, but Rosa confirmed that only in step 9. Should Ben send that reminder?

**Why this is not enough alone:** both lists come from the same `figures.csv`. They would agree even if that file were wrong.
